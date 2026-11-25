#!/usr/bin/env python3
"""batch_submitter: the one program that holds a key and spends money (plan v4-es-1b, step s01).

It runs by itself. Jim approves a budget once (`plans/v4-es-1b/records/f02-operator-budget.md`), runs
`install-service` once, and does nothing more. The service submits tickets, polls the vendors, collects the results,
sends failed requests again (up to three rounds) and writes the results and the costs. It never asks and it never
raises a cap. Standard library only. It uses the helpers of `tools/batch.py` and `tools/batch_openai.py`.

Work folder (`--work`, default $RALPH_WORK/aprende-a-programar-como-un-bicho-raro/v4-es-1b/batch, outside the repo):
  outbox/     a ticket `NAME.ticket.json` and its request file `NAME.requests.jsonl` (written by a build step)
  submitted/  tickets that were sent (with the batch ID)
  inbox/      `NAME.results.jsonl` rows {custom_id, model, text, usage, problem}; `NAME.failed.jsonl`
  ledger/     one file for each collected ticket
  costs.jsonl the cost records (shared with tools/batch.py)
  status, NEEDS-JIM.md, submitter.log, STOP (create it to stop `serve`)

A ticket: {"ticket", "wave" (W0..W6 or C), "provider" ("anthropic" or "openai"), "model", "requests" (file name),
"sha256" (of the request file), "estimate_usd" (at the uncached price), "retry" (0 for a first ticket)}.

Commands:
  run --once | serve      one pass | pass, sleep 300 s, repeat (needs BATCH_SUBMITTER_UNATTENDED=1)
  install-service         write and start a systemd user unit (or a cron fallback). Run it once, from the operator checkout.
  status                  one line for each ticket; no key needed
  check --wave W          exit 0 when every request of the wave has a result or a failed line; no key needed
  budget --wave W --record FILE   exit 1 if `estimate-usd:` in FILE does not fit the caps
  failed-share --wave W (--write FILE | --max X --record FILE)

Keys come from the keyring (`secret-tool lookup service batch-submitter name <vendor>`), else from the environment.
A key is never printed, logged or written.

Prices: translation/batch-prices.yaml, entries `- model: ID` followed by indented `key: value` lines (batch_input,
batch_output, cache_read, provider; USD per million tokens). A price that is not a number holds the ticket.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import batch as B  # noqa: E402
import batch_openai as O  # noqa: E402

PRICES = os.path.join(ROOT, "translation", "batch-prices.yaml")
BUDGET = os.path.join(ROOT, "plans", "v4-es-1b", "records", "f02-operator-budget.md")
VENDOR_KEY = {"anthropic": "ANTHROPIC_API_KEY", "openai": "OPENAI_API_KEY"}
SLEEP = 300
MAX_RETRY = 3
WAVES = ("W0", "W1", "W2", "W3", "W4", "W5", "W6", "C")
TICKET_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,80}$")


class Held(Exception):
    """A ticket that must wait. The text says why. It never holds a key."""


# ------------------------------------------------------------------------------------------ files

def default_work(env):
    base = env.get("RALPH_WORK") or os.path.expanduser("~/repo-work")
    return os.path.join(base, "aprende-a-programar-como-un-bicho-raro", "v4-es-1b", "batch")


def ensure(work):
    for d in ("outbox", "submitted", "inbox", "ledger"):
        os.makedirs(os.path.join(work, d), exist_ok=True)


def jread(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def jwrite(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, sort_keys=True, indent=1)
        f.write("\n")
    os.replace(tmp, path)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


class Log:
    def __init__(self, work, env, keys=()):
        self.path = os.path.join(work, "submitter.log")
        self.secrets = [k for k in keys if k]
        self.env = env

    def __call__(self, msg):
        for s in self.secrets + [self.env.get(k) for k in VENDOR_KEY.values()]:
            if s:
                msg = msg.replace(s, "***")
        with open(self.path, "a", encoding="utf-8") as f:
            f.write("%s %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%S"), msg))


# ------------------------------------------------------------------------------------------ settings

def read_kv(path):
    """`key: value` lines of a record file (the first value wins)."""
    out = {}
    try:
        with open(path, encoding="utf-8") as f:
            for ln in f:
                m = re.match(r"^\s*[-*]?\s*`?([A-Za-z0-9_-]+):`?\s*(.*?)\s*$", ln)
                if m and m.group(1) not in out:
                    out[m.group(1)] = m.group(2)
    except OSError:
        pass
    return out


def num(text):
    try:
        return float(str(text).split()[0].replace(",", ""))
    except (ValueError, IndexError):
        return None


def load_prices(path=PRICES):
    entries, cur = {}, None
    try:
        lines = open(path, encoding="utf-8").read().splitlines()
    except OSError:
        return entries
    for ln in lines:
        m = re.match(r"^\s*-\s*model:\s*(\S+)\s*$", ln)
        if m:
            cur = entries.setdefault(m.group(1), {})
            continue
        m = re.match(r"^\s+([a-z_0-9]+):\s*(.*?)\s*(#.*)?$", ln)
        if m and cur is not None:
            cur[m.group(1)] = m.group(2).strip("\"'")
    return entries


def price_of(prices, model):
    p = prices.get(model)
    if not p or p.get("excluded"):
        raise Held("no usable price row for %s" % model)
    pin, pout = num(p.get("batch_input")), num(p.get("batch_output"))
    if pin is None or pout is None:
        raise Held("the price of %s is not set in translation/batch-prices.yaml" % model)
    cached = num(p.get("cache_read"))
    return pin, pout, cached


def caps_of(budget_path):
    kv = read_kv(budget_path)
    return {k: num(v) for k, v in kv.items() if k.startswith("cap-")}


# ------------------------------------------------------------------------------------------ keys

def keyring_key(vendor, env):
    """The key of a vendor: from the keyring, else from the environment. The key is never shown."""
    e = dict(env)
    e.setdefault("DBUS_SESSION_BUS_ADDRESS", "unix:path=/run/user/%d/bus" % os.getuid())
    try:
        r = subprocess.run(["secret-tool", "lookup", "service", "batch-submitter", "name", vendor],
                           capture_output=True, text=True, timeout=20, env=e)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return env.get(VENDOR_KEY[vendor], "")


# ------------------------------------------------------------------------------------------ tickets and costs

def tickets_in(work, folder):
    d = os.path.join(work, folder)
    names = sorted((n for n in os.listdir(d) if n.endswith(".ticket.json")),
                   key=lambda n: os.path.getmtime(os.path.join(d, n)))
    return [(n, jread(os.path.join(d, n))) for n in names]


def all_tickets(work):
    rows = []
    for folder in ("outbox", "submitted", "ledger"):
        for n, t in tickets_in(work, folder):
            rows.append((folder, n, t))
    return rows


def spend(records, wave=None, provider=None):
    """USD: the real cost of a collected batch, else the cap of a submitted one. Filters use the submit record."""
    sub, real = {}, {}
    for r in records:
        if r.get("kind") == "submit":
            sub[r["batch_id"]] = r
        elif r.get("kind") == "collect":
            real[r["batch_id"]] = float(r["usd"])
    total = 0.0
    for bid, s in sub.items():
        if wave and s.get("wave") != wave:
            continue
        if provider and s.get("provider", "anthropic") != provider:
            continue
        total += real.get(bid, float(s["cap_usd"]))
    if not wave and not provider:      # collect records of batches that have no submit record still count
        total += sum(v for bid, v in real.items() if bid not in sub)
    return total


def check_budget(estimate, wave, provider, records, caps):
    cw, cv = caps.get("cap-%s-usd" % wave), caps.get("cap-%s-total-usd" % provider)
    if cw is None or cv is None:
        raise Held("the budget record has no cap-%s-usd or cap-%s-total-usd" % (wave, provider))
    if spend(records, wave) + estimate > cw:
        raise Held("over the %s cap of %.2f USD" % (wave, cw))
    if spend(records, provider=provider) + estimate > cv:
        raise Held("over the %s total cap of %.2f USD" % (provider, cv))
    if provider == "anthropic" and spend(records, provider="anthropic") + estimate > B.PROGRAM_CAP_USD:
        raise Held("over the program cap of %.0f USD" % B.PROGRAM_CAP_USD)


# ------------------------------------------------------------------------------------------ vendors

def submit_ticket(ticket, req_path, key, http):
    """Send the batch. Return the batch ID."""
    env = {VENDOR_KEY[ticket["provider"]]: key}
    if ticket["provider"] == "openai":
        with open(req_path, "rb") as f:
            body, ctype = O.multipart({"purpose": "batch"}, os.path.basename(req_path), f.read())
        fid = O.call(http, env, "POST", "/v1/files", body, ctype).get("id")
        b = O.call(http, env, "POST", "/v1/batches", json.dumps(
            {"input_file_id": fid, "endpoint": O.ENDPOINT, "completion_window": "24h"}).encode())
    else:
        reqs = B.read_jsonl(req_path)
        b = B.call(http, env, "POST", B.API + "/v1/messages/batches",
                   json.dumps({"requests": reqs}, ensure_ascii=False).encode("utf-8"))
    bid = b.get("id")
    if not isinstance(bid, str) or not bid:
        raise B.BatchError("the API answer has no batch ID")
    return bid


def poll_ticket(ticket, key, http):
    """('running' | 'ended' | 'dead', info). `dead`: failed, expired or cancelled with no output."""
    env = {VENDOR_KEY[ticket["provider"]]: key}
    if ticket["provider"] == "openai":
        b = O.call(http, env, "GET", "/v1/batches/" + ticket["batch_id"])
        st = b.get("status")
        if st == "completed":
            return "ended", b
        if st in ("failed", "expired", "cancelled"):
            return ("ended" if b.get("output_file_id") or b.get("error_file_id") else "dead"), b
        return "running", b
    b = B.call(http, env, "GET", "%s/v1/messages/batches/%s" % (B.API, ticket["batch_id"]))
    return ("ended" if b.get("processing_status") == "ended" else "running"), b


def fetch_rows(ticket, info, key, http):
    """Normalized rows [{custom_id, model, text, usage, problem}] from the finished batch."""
    env = {VENDOR_KEY[ticket["provider"]]: key}
    rows = []
    if ticket["provider"] == "openai":
        for fid in (info.get("output_file_id"), info.get("error_file_id")):
            if not fid:
                continue
            raw = O.call(http, env, "GET", "/v1/files/%s/content" % fid, raw=True).decode("utf-8")
            for ln in raw.splitlines():
                if ln.strip():
                    row, problem = O.row_of(json.loads(ln))
                    row["problem"] = problem
                    rows.append(row)
        return rows
    url = info.get("results_url")
    if not url:
        return rows
    status, raw = http("GET", url, B.api_headers(env), None)
    if status != 200:
        raise B.BatchError("the API answered status %s for the results" % status)
    for ln in raw.decode("utf-8").splitlines():
        if not ln.strip():
            continue
        r = json.loads(ln)
        res = r.get("result") or {}
        msg = res.get("message") or {}
        text = B.message_text(res) if res.get("type") == "succeeded" else ""
        problem = ""
        if res.get("type") != "succeeded":
            problem = res.get("type", "failed")
        elif msg.get("stop_reason") == "max_tokens":
            problem = "cut" if text.strip() else "empty (cut)"
        elif not text.strip():
            problem = "empty"
        rows.append({"request_id": msg.get("id"), "custom_id": r.get("custom_id"), "model": msg.get("model"),
                     "text": text, "usage": msg.get("usage") or {}, "problem": problem})
    return rows


def cost_of(rows, ticket, prices):
    pin, pout, cached_price = price_of(prices, ticket["model"])
    tin = tout = cached = 0
    for r in rows:
        u = r.get("usage") or {}
        tin += int(u.get("prompt_tokens") or 0) + int(u.get("input_tokens") or 0) \
            + int(u.get("cache_creation_input_tokens") or 0) + int(u.get("cache_read_input_tokens") or 0)
        tout += int(u.get("completion_tokens") or 0) + int(u.get("output_tokens") or 0)
        cached += int((u.get("prompt_tokens_details") or {}).get("cached_tokens") or 0) \
            + int(u.get("cache_read_input_tokens") or 0)
    cp = pin if cached_price is None else cached_price
    return ((tin - cached) * pin + cached * cp + tout * pout) / 1e6, tin, tout


# ------------------------------------------------------------------------------------------ one pass

def hold(work, name, ticket, reason, log):
    """Remember why a ticket waits. The reason goes to `status` and to NEEDS-JIM.md."""
    ticket["held"] = reason
    jwrite(os.path.join(work, "outbox", name), ticket)
    log("HOLD %s: %s" % (name, reason))


def process_outbox(work, env, http, keyfn, budget_path, prices_path, log):
    caps = caps_of(budget_path)
    prices = load_prices(prices_path)
    cost_file = os.path.join(work, "costs.jsonl")
    for name, t in tickets_in(work, "outbox"):
        try:
            if not TICKET_RE.match(str(t.get("ticket", ""))) or t.get("provider") not in VENDOR_KEY \
                    or t.get("wave") not in WAVES:
                raise Held("bad ticket fields")
            req = os.path.join(work, "outbox", os.path.basename(str(t.get("requests", ""))))
            if not os.path.isfile(req):
                raise Held("the request file is missing")
            if sha256_file(req) != t.get("sha256"):
                raise Held("the request file changed after the ticket was written")
            price_of(prices, t["model"])
            check_budget(float(t["estimate_usd"]), t["wave"], t["provider"], B.load_costs(cost_file), caps)
            key = keyfn(t["provider"])
            if not key:
                raise Held("no key for %s in the keyring or the environment" % t["provider"])
            bid = submit_ticket(t, req, key, http)
        except Held as h:
            hold(work, name, t, str(h), log)
            continue
        except (B.BatchError, OSError, ValueError) as e:
            hold(work, name, t, "submit failed: %s" % str(e)[:120], log)
            continue
        t.pop("held", None)
        t["batch_id"] = bid
        t["submitted_at"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        with open(cost_file, "a", encoding="utf-8") as f:
            f.write(B.dumps({"kind": "submit", "provider": t["provider"], "wave": t["wave"], "batch_id": bid,
                             "cap_usd": float(t["estimate_usd"]), "requests": len(B.read_jsonl(req)),
                             "ticket": t["ticket"]}) + "\n")
        os.replace(req, os.path.join(work, "submitted", os.path.basename(req)))
        jwrite(os.path.join(work, "submitted", name), t)
        os.remove(os.path.join(work, "outbox", name))
        log("SUBMITTED %s as %s" % (t["ticket"], bid))


def process_submitted(work, env, http, keyfn, prices_path, log):
    prices = load_prices(prices_path)
    cost_file = os.path.join(work, "costs.jsonl")
    for name, t in tickets_in(work, "submitted"):
        try:
            key = keyfn(t["provider"])
            state, info = poll_ticket(t, key, http)
            if state == "running":
                continue
            rows = fetch_rows(t, info, key, http) if state == "ended" else []
        except (B.BatchError, OSError, ValueError) as e:
            log("POLL %s: %s" % (t.get("ticket"), str(e)[:120]))
            continue
        req = os.path.join(work, "submitted", os.path.basename(t["requests"]))
        sent = B.read_jsonl(req)
        sent_ids = [r["custom_id"] for r in sent]
        good = {r["custom_id"]: r for r in rows if r.get("custom_id") and not r.get("problem")}
        bad_ids = [c for c in sent_ids if c not in good]
        try:
            usd, tin, tout = cost_of(rows, t, prices)
        except Held:
            usd, tin, tout = float(t["estimate_usd"]), 0, 0      # no price: count the cap (an upper bound)
        with open(os.path.join(work, "inbox", t["ticket"] + ".results.jsonl"), "w", encoding="utf-8") as f:
            f.write("".join(B.dumps(r) + "\n" for r in rows))
        with open(cost_file, "a", encoding="utf-8") as f:
            f.write(B.dumps({"kind": "collect", "provider": t["provider"], "batch_id": t["batch_id"],
                             "usd": round(usd, 6), "input_tokens": tin, "output_tokens": tout}) + "\n")
        t["collected_at"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        t["ok"], t["bad"] = len(good), len(bad_ids)
        if bad_ids and int(t.get("retry", 0)) < MAX_RETRY:
            n = int(t.get("retry", 0)) + 1
            base = re.sub(r"\.retry[0-9]+$", "", t["ticket"])
            new = "%s.retry%d" % (base, n)
            bad_set = set(bad_ids)
            lines = [B.dumps(r) for r in sent if r["custom_id"] in bad_set]
            rp = os.path.join(work, "outbox", new + ".requests.jsonl")
            with open(rp, "w", encoding="utf-8") as f:
                f.write("".join(ln + "\n" for ln in lines))
            nt = {"ticket": new, "wave": t["wave"], "provider": t["provider"], "model": t["model"],
                  "requests": os.path.basename(rp), "sha256": sha256_file(rp), "retry": n,
                  "estimate_usd": round(float(t["estimate_usd"]) * len(lines) / max(1, len(sent)), 6)}
            jwrite(os.path.join(work, "outbox", new + ".ticket.json"), nt)
            log("RETRY %s: %d of %d requests sent again as %s" % (t["ticket"], len(lines), len(sent), new))
        elif bad_ids:
            with open(os.path.join(work, "inbox", t["ticket"] + ".failed.jsonl"), "w", encoding="utf-8") as f:
                f.write("".join(B.dumps({"custom_id": c, "ticket": t["ticket"]}) + "\n" for c in bad_ids))
            log("FAILED %s: %d requests are recorded as failed" % (t["ticket"], len(bad_ids)))
        jwrite(os.path.join(work, "ledger", name), t)
        os.remove(os.path.join(work, "submitted", name))
        log("COLLECTED %s: %d ok, %d bad, %.4f USD" % (t["ticket"], len(good), len(bad_ids), usd))


def write_status(work):
    lines, needs = [], []
    for folder, name, t in all_tickets(work):
        line = "%s %s wave=%s %s %s" % (t["ticket"], {"outbox": "waiting", "submitted": "submitted",
                                                      "ledger": "collected"}[folder], t["wave"], t["provider"],
                                        t.get("batch_id", ""))
        if t.get("held"):
            line += " HELD: " + t["held"]
            needs.append("- `%s` (%s): %s" % (t["ticket"], t["wave"], t["held"]))
        lines.append(line.strip())
    with open(os.path.join(work, "status"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + ("\n" if lines else ""))
    path = os.path.join(work, "NEEDS-JIM.md")
    if needs:
        with open(path, "w", encoding="utf-8") as f:
            f.write("# Held tickets\n\nThe submitter holds these tickets. Raise a cap in "
                    "`plans/v4-es-1b/records/f02-operator-budget.md` or set a price. The submitter picks it up by itself.\n\n"
                    + "\n".join(needs) + "\n")
    elif os.path.exists(path):
        os.remove(path)
    return lines


class Lock:
    def __init__(self, work):
        self.path = os.path.join(work, "submitter.lock")

    def __enter__(self):
        try:
            fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            try:
                pid = int(open(self.path).read().strip() or 0)
                os.kill(pid, 0)
                raise B.BatchError("another run holds the lock")
            except (ValueError, ProcessLookupError):
                os.remove(self.path)
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
        return self

    def __exit__(self, *a):
        try:
            os.remove(self.path)
        except OSError:
            pass


def run_once(work, env, http, keyfn=None, budget_path=BUDGET, prices_path=PRICES):
    ensure(work)
    keyfn = keyfn or (lambda v: keyring_key(v, env))
    log = Log(work, env)
    with Lock(work):
        process_submitted(work, env, http, keyfn, prices_path, log)
        process_outbox(work, env, http, keyfn, budget_path, prices_path, log)
        return write_status(work)


# ------------------------------------------------------------------------------------------ read-only commands

def wave_ids(work, wave):
    """(ids of the first tickets of the wave, set of ok ids, set of failed ids, all collected?)"""
    want, ok, failed, done = set(), set(), set(), True
    for folder, name, t in all_tickets(work):
        if t["wave"] != wave:
            continue
        if folder != "ledger":
            done = False
        if int(t.get("retry", 0)) == 0:
            for sub in ("outbox", "submitted"):
                p = os.path.join(work, sub, os.path.basename(t["requests"]))
                if os.path.isfile(p):
                    want |= {r["custom_id"] for r in B.read_jsonl(p)}
                    break
            else:
                rp = os.path.join(work, "inbox", t["ticket"] + ".results.jsonl")
                if os.path.isfile(rp):
                    want |= {r["custom_id"] for r in B.read_jsonl(rp)}
        rp = os.path.join(work, "inbox", t["ticket"] + ".results.jsonl")
        if os.path.isfile(rp):
            ok |= {r["custom_id"] for r in B.read_jsonl(rp) if not r.get("problem")}
        fp = os.path.join(work, "inbox", t["ticket"] + ".failed.jsonl")
        if os.path.isfile(fp):
            failed |= {r["custom_id"] for r in B.read_jsonl(fp)}
    return want, ok, failed, done


def cmd_check(a, out):
    want, ok, failed, done = wave_ids(a.work, a.wave)
    missing = want - ok - failed
    out("wave %s: %d requests, %d ok, %d failed, %d missing, all tickets collected: %s"
        % (a.wave, len(want), len(want & ok), len(want & failed - ok), len(missing), done))
    return 0 if done and want and not missing else 1


def share(work, wave):
    want, ok, failed, _ = wave_ids(work, wave)
    return (len((want & failed) - ok) / len(want)) if want else 0.0


def cmd_failed_share(a, out):
    s = share(a.work, a.wave)
    if a.write:
        with open(a.write, "a", encoding="utf-8") as f:
            f.write("failed-share: %.4f\n" % s)
        out("failed-share: %.4f" % s)
        return 0
    if s > a.max and "failed-accepted" not in read_kv(a.record):
        out("failed-share %.4f is over %.4f" % (s, a.max))
        return 1
    out("failed-share: %.4f" % s)
    return 0


def cmd_budget(a, out):
    kv = read_kv(a.record)
    est = num(kv.get("estimate-usd"))
    if est is None:
        out("the record has no estimate-usd")
        return 1
    caps = caps_of(a.budget)
    prov = kv.get("provider", "anthropic")
    try:
        check_budget(est, a.wave, prov, B.load_costs(os.path.join(a.work, "costs.jsonl")), caps)
    except Held as h:
        out("over budget: %s" % h)
        return 1
    out("within budget")
    return 0


# ------------------------------------------------------------------------------------------ the service

UNIT = """[Unit]
Description=Batch submitter (plan v4-es-1b)

[Service]
Type=simple
Environment=BATCH_SUBMITTER_UNATTENDED=1
ExecStart={python} -I {script} --work {work} serve
Restart=always
RestartSec=30

[Install]
WantedBy=default.target
"""


def cmd_install(a, out, runner=subprocess.run):
    ensure(a.work)
    script = os.path.abspath(__file__)
    python = "/usr/bin/python3" if os.path.exists("/usr/bin/python3") else sys.executable   # not a venv of another project
    unit_dir = os.path.expanduser("~/.config/systemd/user")
    ok = False
    try:
        os.makedirs(unit_dir, exist_ok=True)
        with open(os.path.join(unit_dir, "batch-submitter.service"), "w", encoding="utf-8") as f:
            f.write(UNIT.format(python=python, script=script, work=a.work))
        steps = (["systemctl", "--user", "daemon-reload"], ["systemctl", "--user", "enable", "--now", "batch-submitter.service"])
        ok = all(runner(s, capture_output=True, timeout=60).returncode == 0 for s in steps)
    except (OSError, subprocess.SubprocessError):
        ok = False
    if ok:
        out("installed: systemd user service batch-submitter.service (it restarts by itself)")
        out("to keep it running when you are logged out: loginctl enable-linger $USER")
        return 0
    cron = ("@reboot BATCH_SUBMITTER_UNATTENDED=1 %s -I %s --work %s run --once\n"
            "*/10 * * * * BATCH_SUBMITTER_UNATTENDED=1 %s -I %s --work %s run --once\n"
            % ((python, script, a.work) * 2))
    out("systemd user units do not work here. Add these lines with `crontab -e`:")
    out(cron.rstrip())
    return 0


def cmd_serve(a, env, http, out):
    while True:
        if os.path.exists(os.path.join(a.work, "STOP")):
            out("STOP file found; stopping")
            return 0
        try:
            run_once(a.work, env, http, budget_path=a.budget, prices_path=a.prices)
        except Exception as e:  # noqa: BLE001  the service never dies from one bad pass
            ensure(a.work)
            Log(a.work, env)("ERROR %s: %s" % (type(e).__name__, str(e)[:160]))
        if a.once:
            return 0
        time.sleep(SLEEP)


# ------------------------------------------------------------------------------------------ CLI

def parser():
    p = argparse.ArgumentParser(prog="batch_submitter.py", description=__doc__.split("\n")[0])
    p.add_argument("--work")
    p.add_argument("--budget", default=BUDGET)
    p.add_argument("--prices", default=PRICES)
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--once", action="store_true")
    sub.add_parser("serve")
    sub.add_parser("install-service")
    sub.add_parser("status")
    c = sub.add_parser("check")
    c.add_argument("--wave", required=True, choices=WAVES)
    b = sub.add_parser("budget")
    b.add_argument("--wave", required=True, choices=WAVES)
    b.add_argument("--record", required=True)
    f = sub.add_parser("failed-share")
    f.add_argument("--wave", required=True, choices=WAVES)
    f.add_argument("--write")
    f.add_argument("--max", type=float)
    f.add_argument("--record")
    return p


def main(argv=None, http=None, env=None, out=print):
    env = os.environ if env is None else env
    a = parser().parse_args(argv)
    a.work = a.work or default_work(env)
    http = http or B.default_http
    try:
        if a.cmd in ("run", "serve"):
            if env.get("BATCH_SUBMITTER_UNATTENDED") != "1":
                raise B.BatchError("set BATCH_SUBMITTER_UNATTENDED=1 (the service does); an agent step must not run this")
            a.once = a.cmd == "run" and a.once
            if a.cmd == "run" and not a.once:
                raise B.BatchError("use `run --once` or `serve`")
            return cmd_serve(a, env, http, out)
        if a.cmd == "install-service":
            return cmd_install(a, out)
        if a.cmd == "status":
            ensure(a.work)
            for ln in write_status(a.work):
                out(ln)
            return 0
        if a.cmd == "check":
            return cmd_check(a, out)
        if a.cmd == "budget":
            return cmd_budget(a, out)
        if not a.write and (a.max is None or not a.record):
            raise B.BatchError("give --write FILE, or --max X and --record FILE")
        return cmd_failed_share(a, out)
    except B.BatchError as e:
        print("FAIL %s" % e, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
