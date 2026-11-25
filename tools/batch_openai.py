#!/usr/bin/env python3
"""batch_openai: Jury review requests through the OpenAI Batch API (standard library only, no SDK).

Same files and same contract as `tools/batch.py` (Anthropic). It imports the helpers of `tools/batch.py`.
API facts (read from the OpenAI Batch API guide, https://platform.openai.com/docs/guides/batch, and the API
reference, https://platform.openai.com/docs/api-reference/batch):
  * a request line is {"custom_id", "method": "POST", "url": "/v1/chat/completions", "body": {...}};
  * upload the file with POST /v1/files (purpose "batch"), then POST /v1/batches with
    {"input_file_id", "endpoint", "completion_window": "24h"};
  * GET /v1/batches/ID shows `status`, `output_file_id` and `error_file_id`; GET /v1/files/ID/content gives a file;
  * an output line is {"id", "custom_id", "response": {"status_code", "request_id", "body": {...}}, "error"}.

Lessons of the first run (2026-11-24, 56 requests, model gpt-6.1-terra):
  * 17 replies were empty: the 6000-token output limit was used up by hidden reasoning. This tool sets a high
    `max_completion_tokens` and a low `reasoning_effort`, and `collect` reports every empty or cut reply.
  * the replies named the wrong model in the header (`juror_model`). The request now tells the model the exact
    model name to write, and `collect` writes the model that the API reports.
  * about 300 findings were dropped because the quoted text was not an exact piece of one unit. The request now
    says how to quote.

Commands:
  build   --kind review --input ROWS.jsonl --out REQUESTS.jsonl --model MODEL [--prompt-file F] [--packets-dir D]
          [--max-completion-tokens N] [--reasoning-effort low|medium|high|none]
          ROWS.jsonl holds {"packet": "P-critical-04", "lens": "L1"} per line. L7 (Spanish only) is not supported.
  submit  --requests REQUESTS.jsonl --max-usd N --cost-file COSTS.jsonl [--dry-run]
          Needs OPENAI_API_KEY in the environment and --max-usd. Same program cap as batch.py. Prints the batch ID.
  status  --batch-id ID
  collect --batch-id ID (--results OUTPUT.jsonl | fetch) --out ROWS.jsonl --cost-file COSTS.jsonl
          --price-in USD --price-out USD [--price-cached-in USD] [--inbox-dir DIR --date YYYY-MM-DD]
          Rows: {"request_id", "custom_id", "model", "text", "usage"}. Prices are USD per million tokens. With
          --inbox-dir it also writes one review/inbox file for each non-empty reply (openai-<packet>-<lens>-<date>.md).
          Prints the custom IDs of the empty, cut and failed requests, to send again.

The key is read only from the environment. It is never written to a file or shown.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import batch as B  # noqa: E402  (the helpers are shared, not copied)

API = "https://api.openai.com"
KEY_ENV = "OPENAI_API_KEY"
ENDPOINT = "/v1/chat/completions"
DEFAULT_MAX_COMPLETION_TOKENS = 32000
DEFAULT_PROMPT = os.path.join(B.ROOT, "ralph-kit-es", "ADVERSARIAL-REVIEW-PROMPT.md")
DEFAULT_PACKETS = os.path.join(B.ROOT, "review", "packets")
ID_RE = re.compile(r"^(P-[a-z]+-[0-9]{2})_(L[0-9]{1,2})_[0-9a-f]{12}$")
PACKET_RE = re.compile(r"^P-[a-z]+-[0-9]{2}$")
LENS_RE = re.compile(r"^L([0-9]{1,2})$")
QUOTING = (
    "How to quote: every `english_excerpt` and `spanish_excerpt` must be copied character for character from the "
    "text of ONE unit of the packet. Use one contiguous piece from one line, at most 200 characters. Keep the spaces "
    "and the indentation as they are. Do not use `...`, do not join two lines and do not repair or translate the text. "
    "A finding with a quote that is not an exact piece of the unit is discarded by the machine that reads your answer."
)
OUTPUT = (
    "Answer with the header block and the `jsonl` block of Part 1 and Part 2 first, then the summary of Part 3. "
    "Write the whole answer; do not stop after your reasoning."
)


class Writer(B.Writer):
    """The writer of batch.py, with the OpenAI key as the secret to keep out of files."""

    def __init__(self, env, dry_run):
        super().__init__(env, dry_run)
        self.key = (env or {}).get(KEY_ENV) or ""


# ------------------------------------------------------------------------------------------ http

def headers(env, content_type="application/json"):
    key = env.get(KEY_ENV)
    if not key:
        raise B.BatchError("%s is not set" % KEY_ENV)
    return {"Authorization": "Bearer " + key, "Content-Type": content_type}


def call(http, env, method, path, body=None, content_type="application/json", raw=False):
    status, data = http(method, API + path, headers(env, content_type), body)
    if status != 200:
        kind = ""
        try:
            kind = str(json.loads(data).get("error", {}).get("code") or "")[:60]
        except (ValueError, AttributeError):
            pass
        raise B.BatchError("the API answered status %s %s" % (status, kind))
    if raw:
        return data
    try:
        return json.loads(data)
    except ValueError:
        raise B.BatchError("the API answer is not JSON") from None


def multipart(fields, filename, content):
    boundary = "----jury" + hashlib.sha256(content).hexdigest()[:24]
    parts = []
    for k, v in fields.items():
        parts.append(('--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n%s\r\n' % (boundary, k, v)).encode())
    parts.append(('--%s\r\nContent-Disposition: form-data; name="file"; filename="%s"\r\n'
                  'Content-Type: application/jsonl\r\n\r\n' % (boundary, filename)).encode() + content + b"\r\n")
    parts.append(("--%s--\r\n" % boundary).encode())
    return b"".join(parts), "multipart/form-data; boundary=" + boundary


# ------------------------------------------------------------------------------------------ build

def split_prompt(text):
    """(system prompt, {lens id: lens text}). The 'For Jim' section is not part of the prompt."""
    i = text.find("# Your job")
    j = text.find("# Lens modules")
    if i < 0 or j < 0 or j < i:
        raise B.BatchError("the prompt file has no '# Your job' or '# Lens modules' heading")
    lenses = {}
    for m in re.finditer(r"^\*\*(L[0-9]{1,2})\. .*$", text[j:], re.M):
        lenses[m.group(1)] = m.group(0)
    return text[i:j].rstrip() + "\n", lenses


def user_block(packet_text, lens, lens_text, model):
    return ("%s\n\n---\n\nYour lens: %s\n\n%s\n\nIn the header, write \"juror_model\": \"%s\" exactly.\n\n%s\n\n%s\n"
            % (packet_text.rstrip(), lens, lens_text, model, QUOTING, OUTPUT))


def build_request(system, packet, packet_text, lens, lens_text, model, max_tokens, effort):
    user = user_block(packet_text, lens, lens_text, model)
    digest = hashlib.sha256((system + user).encode("utf-8")).hexdigest()[:12]
    body = {"model": model, "max_completion_tokens": max_tokens,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    if effort and effort != "none":
        body["reasoning_effort"] = effort
    return {"custom_id": "%s_%s_%s" % (packet, lens, digest), "method": "POST", "url": ENDPOINT, "body": body}


def cmd_build(a, w, out):
    if a.kind != "review":
        raise B.BatchError("only --kind review is supported")
    system, lenses = split_prompt(B.read_text(a.prompt_file))
    lines, seen = [], set()
    for row in B.read_jsonl(a.input):
        packet, lens = str(row.get("packet", "")), str(row.get("lens", ""))
        if not PACKET_RE.match(packet) or not LENS_RE.match(lens):
            raise B.BatchError("bad packet or lens ID: %r %r" % (packet, lens))
        if lens == "L7":
            raise B.BatchError("L7 needs a Spanish-only packet; this tool does not build it")
        if lens not in lenses:
            raise B.BatchError("the prompt file has no lens %s" % lens)
        if (packet, lens) in seen:
            raise B.BatchError("duplicate row %s %s" % (packet, lens))
        seen.add((packet, lens))
        packet_text = B.read_text(os.path.join(a.packets_dir, packet + ".md"))
        lines.append(B.dumps(build_request(system, packet, packet_text, lens, lenses[lens], a.model,
                                           a.max_completion_tokens, a.reasoning_effort)))
    w.write(a.out, lines)
    out("built %d requests%s" % (len(lines), "; dry run, nothing written" if w.dry else ""))
    return 0


# ------------------------------------------------------------------------------------------ submit, status

def cmd_submit(a, w, out, env, http):
    if a.max_usd is None or not (a.max_usd > 0):
        raise B.BatchError("--max-usd is required and must be positive; refusing to submit")
    cost_file = B.check_cost_file(a.cost_file)
    reqs = B.read_jsonl(a.requests)
    if not reqs:
        raise B.BatchError("the request file is empty")
    for r in reqs:
        if not ID_RE.match(str(r.get("custom_id", ""))) or r.get("url") != ENDPOINT or r.get("method") != "POST":
            raise B.BatchError("bad request line: %r" % str(r.get("custom_id", ""))[:40])
    total = B.running_total(B.load_costs(cost_file))
    if total + a.max_usd > B.PROGRAM_CAP_USD:
        raise B.BatchError("the running total %.2f USD plus %.2f USD would pass the program cap of %.0f USD"
                           % (total, a.max_usd, B.PROGRAM_CAP_USD))
    if w.dry:
        out("dry run: %d requests, cap %.2f USD, total after %.2f USD" % (len(reqs), a.max_usd, total + a.max_usd))
        return 0
    with open(a.requests, "rb") as f:
        body, ctype = multipart({"purpose": "batch"}, os.path.basename(a.requests), f.read())
    fid = call(http, env, "POST", "/v1/files", body, ctype).get("id")
    batch = call(http, env, "POST", "/v1/batches", json.dumps(
        {"input_file_id": fid, "endpoint": ENDPOINT, "completion_window": "24h"}).encode())
    bid = batch.get("id")
    if not bid:
        raise B.BatchError("the API answer has no batch ID")
    w.append(cost_file, [B.dumps({"kind": "submit", "provider": "openai", "batch_id": bid, "cap_usd": a.max_usd,
                                  "requests": len(reqs), "total_before_usd": total,
                                  "total_after_usd": total + a.max_usd})])
    out(bid)
    return 0


def cmd_status(a, w, out, env, http):
    b = call(http, env, "GET", "/v1/batches/" + a.batch_id)
    c = b.get("request_counts") or {}
    out("%s: %s (completed %s, failed %s, total %s)" % (a.batch_id, b.get("status"), c.get("completed"),
                                                         c.get("failed"), c.get("total")))
    return 0


# ------------------------------------------------------------------------------------------ collect

def row_of(line):
    """One collected row from one output line, plus a problem label ('' when the reply is usable)."""
    resp = line.get("response") or {}
    body = resp.get("body") or {}
    choice = (body.get("choices") or [{}])[0]
    text = (choice.get("message") or {}).get("content") or ""
    usage = body.get("usage") or {}
    row = {"request_id": resp.get("request_id") or line.get("id"), "custom_id": line.get("custom_id"),
           "model": body.get("model"), "text": text, "usage": usage}
    problem = ""
    if line.get("error") or resp.get("status_code") not in (200, None):
        problem = "failed"
    elif choice.get("finish_reason") == "length":
        problem = "cut" if text.strip() else "empty (cut)"
    elif not text.strip():
        problem = "empty"
    return row, problem


def usd_of(rows, price_in, price_out, price_cached):
    tin = tout = cached = 0
    for r in rows:
        u = r["usage"] or {}
        tin += int(u.get("prompt_tokens") or u.get("input_tokens") or 0)
        tout += int(u.get("completion_tokens") or u.get("output_tokens") or 0)
        d = u.get("prompt_tokens_details") or u.get("input_tokens_details") or {}
        cached += int(d.get("cached_tokens") or 0)
    if price_cached is None:
        price_cached = price_in            # unknown discount: count every input token at the full price (upper bound)
    usd = ((tin - cached) * price_in + cached * price_cached + tout * price_out) / 1e6
    return usd, tin, tout, cached


def write_inbox(rows, inbox, date, w):
    n = 0
    for r in rows:
        m = ID_RE.match(str(r["custom_id"]))
        if not m or not r["text"].strip():
            continue
        text = r["text"] if r["text"].endswith("\n") else r["text"] + "\n"
        w.write(os.path.join(inbox, "openai-%s-%s-%s.md" % (m.group(1), m.group(2), date)), [text.rstrip("\n")])
        n += 1
    return n


def cmd_collect(a, w, out, env, http):
    cost_file = B.check_cost_file(a.cost_file)
    if a.results:
        output, errors = B.read_text(a.results), ""
    else:
        b = call(http, env, "GET", "/v1/batches/" + a.batch_id)
        if b.get("status") != "completed":
            raise B.BatchError("the batch is %s, not completed" % b.get("status"))
        output = call(http, env, "GET", "/v1/files/%s/content" % b["output_file_id"], raw=True).decode("utf-8") \
            if b.get("output_file_id") else ""
        errors = call(http, env, "GET", "/v1/files/%s/content" % b["error_file_id"], raw=True).decode("utf-8") \
            if b.get("error_file_id") else ""
    rows, bad = [], []
    for text in (output, errors):
        for ln in text.splitlines():
            if not ln.strip():
                continue
            try:
                line = json.loads(ln)
            except ValueError:
                raise B.BatchError("an output line is not JSON") from None
            row, problem = row_of(line)
            rows.append(row)
            if problem:
                bad.append((row["custom_id"], problem))
    w.write(a.out, [B.dumps(r) for r in rows])
    usd, tin, tout, cached = usd_of(rows, a.price_in, a.price_out, a.price_cached_in)
    w.append(cost_file, [B.dumps({"kind": "collect", "provider": "openai", "batch_id": a.batch_id,
                                  "usd": round(usd, 6), "input_tokens": tin, "output_tokens": tout,
                                  "cached_tokens": cached})])
    out("rows: %d; cost: %.4f USD (%d input, %d of them cached, %d output tokens)%s"
        % (len(rows), usd, tin, cached, tout, "; dry run, nothing written" if w.dry else ""))
    if a.inbox_dir:
        out("inbox files: %d" % write_inbox(rows, a.inbox_dir, a.date, w))
    for cid, problem in bad:
        out("SEND AGAIN %s: %s" % (cid, problem))
    models = sorted({str(r["model"]) for r in rows if r["model"]})
    out("models reported by the API: %s" % ", ".join(models))
    return 0


# ------------------------------------------------------------------------------------------ CLI

def parser():
    p = argparse.ArgumentParser(prog="batch_openai.py", description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, dry, **flags):
        s = sub.add_parser(name)
        if dry:
            s.add_argument("--dry-run", action="store_true")
        for flag, kw in flags.items():
            s.add_argument("--" + flag.replace("_", "-"), **kw)

    req = {"required": True}
    add("build", True, kind=req, input=req, out=req, model=req,
        prompt_file={"default": DEFAULT_PROMPT}, packets_dir={"default": DEFAULT_PACKETS},
        max_completion_tokens={"type": int, "default": DEFAULT_MAX_COMPLETION_TOKENS},
        reasoning_effort={"default": "low", "choices": ["none", "low", "medium", "high"]})
    add("submit", True, requests=req, max_usd={"type": float}, cost_file={})
    add("status", False, batch_id=req)
    add("collect", True, batch_id=req, out=req, cost_file=req, results={},
        price_in={"type": float, "required": True}, price_out={"type": float, "required": True},
        price_cached_in={"type": float}, inbox_dir={}, date={"default": "undated"})
    return p


def main(argv=None, http=None, env=None, out=print):
    env = os.environ if env is None else env
    a = parser().parse_args(argv)
    w = Writer(env, getattr(a, "dry_run", False))
    http = http or B.default_http
    try:
        if a.cmd == "build":
            return cmd_build(a, w, out)
        if a.cmd == "submit":
            return cmd_submit(a, w, out, env, http)
        if a.cmd == "status":
            return cmd_status(a, w, out, env, http)
        return cmd_collect(a, w, out, env, http)
    except B.BatchError as e:
        print("FAIL %s" % e, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
