#!/usr/bin/env python3
"""tools/lock_code.py: protect the frozen files of the Spanish edition.

The frozen set is every file of the pinned English tree that tools/inventory.py classifies
as `frozen` (non-Markdown code, data, fixtures, scripts, solutions, the English LICENSE).
The manifest `translation/locked-code.sha256` lists `<sha256>  <path>` for each of them,
computed from the English clone at the pinned commit (never from this working tree, so a
damaged import cannot be locked in by mistake).

Usage:
  python3 tools/lock_code.py --write           (re)write the manifest from the English clone
  python3 tools/lock_code.py --verify          working tree vs manifest, and manifest vs the
                                               English clone (when reachable); exit 1 on drift
  python3 tools/lock_code.py --write-localized rewrite translation/localized-code.sha256 (the second
                                               lock) from the working tree, for localizing families only
  python3 tools/lock_code.py --check-staged    pre-commit check: reject staged changes that
                                               alter, delete or rename a frozen file; a file of a family
                                               marked `localizing` in translation/localization-scope.yaml
                                               may change only with an identifier-map or code PO entry
                                               and only to the hash recorded in localized-code.sha256
  python3 tools/lock_code.py --install-hook    install .git/hooks/pre-commit that runs
                                               --check-staged (refuses to overwrite a foreign hook)

A locked file that the edition patches on purpose is listed in translation/edition-code-patches.yaml.
Such a file passes in every mode if and only if the pinned English file with the declared patch
applied (strictly, in memory) equals the file byte for byte. See memory/edition-code-patches.md.

Exit codes: 0 ok, 1 drift or violation, 2 usage or environment error.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import enpath  # noqa: E402
import inventory as inv  # noqa: E402

MANIFEST = "translation/locked-code.sha256"
LOCALIZED = "translation/localized-code.sha256"
SCOPE = "translation/localization-scope.yaml"
PATCHES = "translation/edition-code-patches.yaml"
INVENTORY = "translation/part2/code-inventory.jsonl"
IDMAP = "translation/identifier-map.jsonl"
PO_CODE = "translation/po/code"
HOOK_MARKER = "# managed-by: tools/lock_code.py"
HOOK_BODY = f"""#!/bin/sh
{HOOK_MARKER}
# Rejects commits that change frozen files (translation/locked-code.sha256). Do not bypass.
root="$(git rev-parse --show-toplevel)" || exit 1
exec python3 "$root/tools/lock_code.py" --check-staged
"""


class LockError(Exception):
    pass


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def is_frozen(path: str) -> bool:
    return inv.classify(path) == ["frozen"]


# ---------------------------------------------------------------- manifest I/O

def format_manifest(entries: dict[str, str]) -> str:
    return "".join(f"{h}  {p}\n" for p, h in sorted(entries.items()))


def parse_manifest(text: str) -> dict[str, str]:
    entries: dict[str, str] = {}
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        h, sep, p = line.partition("  ")
        if not sep or len(h) != 64 or any(c not in "0123456789abcdef" for c in h) or not p:
            raise LockError(f"manifest line {n} is malformed: {line!r}")
        if p in entries:
            raise LockError(f"manifest line {n} repeats {p}")
        entries[p] = h
    return entries


def load_manifest(root: str) -> dict[str, str]:
    path = os.path.join(root, MANIFEST)
    if not os.path.exists(path):
        raise LockError(f"{MANIFEST} is missing; run --write")
    with open(path, encoding="utf-8") as fh:
        entries = parse_manifest(fh.read())
    if not entries:
        raise LockError(f"{MANIFEST} is empty")
    return entries


# ---------------------------------------------------------------- scope and localized lock

def _read(root: str, rel: str) -> str | None:
    full = os.path.join(root, rel)
    if not os.path.isfile(full):
        return None
    with open(full, encoding="utf-8") as fh:
        return fh.read()


def localizing_paths(root: str) -> set[str]:
    """English keys of protected files whose family is `localizing` (and not `never`) in the scope file.
    Missing scope file or inventory means nothing is localizing (fail closed)."""
    scope_text, inv_text = _read(root, SCOPE), _read(root, INVENTORY)
    if scope_text is None or inv_text is None:
        return set()
    fams = set()
    row = re.compile(r'^\s+"([^"]+)":\s*\{(.*)\}\s*$')
    for line in scope_text.splitlines():
        m = row.match(line)
        if m and re.search(r"status:\s*localizing\b", m.group(2)) and "never: true" not in m.group(2):
            fams.add(m.group(1))
    out = set()
    for line in inv_text.splitlines():
        if line.strip():
            rec = json.loads(line)
            if rec.get("family") in fams and "path" in rec:
                out.add(rec["path"])
    return out


def load_localized(root: str, text: str | None = None) -> dict[str, str]:
    """The second lock: localized-code.sha256 (empty when absent or empty)."""
    if text is None:
        text = _read(root, LOCALIZED)
    return parse_manifest(text) if text else {}


def localized_problems(root: str, entries: dict[str, str], localized: dict[str, str]) -> list[str]:
    ok = localizing_paths(root)
    out = []
    for path in sorted(localized):
        if path not in entries:
            out.append(f"LOCALIZED-UNKNOWN  {path} (not a locked file)")
        elif path not in ok:
            out.append(f"LOCALIZED-UNSCOPED  {path} (family is not localizing)")
    return out


def _effective_entries_and_patch_problems(root: str, entries: dict[str, str]) -> tuple[dict[str, str], list[str]]:
    ok = localizing_paths(root)
    eff = dict(entries)
    for path, h in load_localized(root).items():
        if path in ok and path in eff:
            eff[path] = h
    patched, problems = patched_expectations(root, entries, localizing=ok)
    eff.update(patched)
    return eff, problems


def effective_entries(root: str, entries: dict[str, str]) -> dict[str, str]:
    """English hashes, overridden by the localized source of record for localizing families (I13, I27, I32)."""
    return _effective_entries_and_patch_problems(root, entries)[0]


# ---------------------------------------------------------------- declared edition patches

def parse_patch_registry(text: str) -> list[dict]:
    """Read translation/edition-code-patches.yaml: a list of flat mappings (`- file: x`, then `  key: value`)."""
    out: list[dict] = []
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^(- |  )([A-Za-z_0-9]+):\s*(.*)$", line)
        if not m:
            raise LockError(f"{PATCHES} line {n} is malformed: {raw!r}")
        if m.group(1) == "- ":
            out.append({})
        elif not out:
            raise LockError(f"{PATCHES} line {n}: a key before the first entry")
        val = m.group(3).strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
            val = val[1:-1]
        out[-1][m.group(2)] = val
    for e in out:
        for k in ("file", "patch", "decision", "reason", "english_sha256", "patched_sha256"):
            if not e.get(k):
                raise LockError(f"{PATCHES}: an entry lacks `{k}` ({e.get('file', '?')})")
        for k in ("english_sha256", "patched_sha256"):
            if not re.fullmatch(r"[0-9a-f]{64}", e[k]):
                raise LockError(f"{PATCHES}: `{k}` is not a sha256 hex digest ({e['file']})")
    return out


def patch_sections(patch: str) -> dict[str, list[tuple[int, int, list[str]]]]:
    """Split a git-style unified diff into {path: [(old_start, old_len, body_lines)]}."""
    sections: dict[str, list] = {}
    cur = None
    lines = patch.split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("+++ "):
            path = ln[4:].split("\t")[0]
            cur = sections.setdefault(path[2:] if path.startswith("b/") else path, [])
        elif ln.startswith("@@"):
            m = re.match(r"^@@ -(\d+)(?:,(\d+))? \+\d+(?:,\d+)? @@", ln)
            if not m or cur is None:
                raise LockError(f"malformed hunk header: {ln!r}")
            old_len = int(m.group(2)) if m.group(2) is not None else 1
            body = []
            i += 1
            while i < len(lines) and lines[i][:1] in (" ", "+", "-", "\\"):
                body.append(lines[i])
                i += 1
            cur.append((int(m.group(1)), old_len, body))
            continue
        i += 1
    return sections


def apply_patch_strict(data: bytes, patch: str, path: str) -> bytes:
    """Apply the hunks of `path` from a unified diff to `data`. Each hunk must match exactly where it says. No fuzz."""
    hunks = patch_sections(patch).get(path)
    if not hunks:
        raise LockError(f"the patch has no hunk for {path}")
    src = data.decode("utf-8").splitlines(keepends=True)
    out: list[str] = []
    pos = 0
    for start, old_len, body in hunks:
        at = start - 1 if old_len else start
        if at < pos or at > len(src):
            raise LockError(f"hunk at line {start} is out of order or out of range")
        out.extend(src[pos:at])
        pos = at
        last = ""
        for ln in body:
            tag, text = ln[:1], ln[1:]
            if tag == "\\":                       # "\ No newline at end of file": about the line before
                if last == "+":
                    out[-1] = out[-1][:-1]
                elif last in (" ", "-") and src[pos - 1].endswith("\n"):
                    raise LockError(f"hunk at line {start}: the file has a final newline here (refresh the patch)")
                continue
            if tag in (" ", "-"):
                if pos >= len(src) or src[pos].rstrip("\n") != text:
                    raise LockError(f"hunk at line {start} does not match {path}")
                if tag == " ":
                    out.append(src[pos])
                pos += 1
            else:
                out.append(text + "\n")
            last = tag
    out.extend(src[pos:])
    return "".join(out).encode("utf-8")


def clone_reachable(cfg: dict) -> bool:
    clone, sha = cfg.get("english_clone_path"), cfg.get("english_commit")
    return bool(clone and sha and os.path.isdir(clone))


def english_blob(cfg: dict, path: str) -> bytes:
    clone, sha = cfg.get("english_clone_path"), cfg.get("english_commit")
    if not clone_reachable(cfg):
        raise LockError(f"English clone not reachable (needed for the patch of {path})")
    # A pre-commit hook runs with GIT_DIR and GIT_INDEX_FILE set; they would point git at this repository.
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    r = subprocess.run(["git", "-C", clone, "show", f"{sha}:{path}"], capture_output=True, env=env)
    if r.returncode != 0:
        raise LockError(f"{path} is not in the English tree at the pin")
    return r.stdout


def patched_expectations(root: str, entries: dict[str, str], *, localizing: set[str] | None = None) -> tuple[dict[str, str], list[str]]:
    """The one answer to: is this file patched by the edition, and is the patch exact?

    Returns ({English path: sha256 of the English file with the declared patch applied}, problems).
    A listed file whose patch does not apply gets a problem and no expectation, so it also fails as CHANGED."""
    text = _read(root, PATCHES)
    if not text:
        return {}, []
    exp: dict[str, str] = {}
    problems: list[str] = []
    cfg = inv.read_config(root)
    if localizing is None:
        localizing = localizing_paths(root)
    manifest = load_manifest(root)
    for e in parse_patch_registry(text):
        path = e["file"]
        ptext = _read(root, e["patch"])
        if path not in entries:
            problems.append(f"PATCH-UNKNOWN  {path} (not a locked file)")
        elif path in localizing:
            problems.append(f"PATCH-LOCALIZED  {path} (a family in localization cannot also be patched)")
        elif ptext is None:
            problems.append(f"PATCH-MISSING  {path} ({e['patch']} not found)")
        elif manifest.get(path) != e["english_sha256"]:      # `entries` may already hold patched hashes
            problems.append(f"PATCH-HASH  {path} (english_sha256 is not the manifest hash; refresh the entry)")
        elif not clone_reachable(cfg):
            # No English clone (for example a CI runner): trust the recorded hash of the patched file.
            # The file must equal it byte for byte. A clone run proves that the hash is right.
            exp[path] = e["patched_sha256"]
        else:
            try:
                english = english_blob(cfg, path)
                if sha256_bytes(english) != e["english_sha256"]:
                    raise LockError("english_sha256 is not the hash of the English file at the pin")
                got = sha256_bytes(apply_patch_strict(english, ptext, path))
                if got != e["patched_sha256"]:
                    raise LockError("patched_sha256 is not the hash of the English file with the patch")
                exp[path] = got
            except (LockError, UnicodeDecodeError) as err:
                problems.append(f"PATCH-FAILS  {path} ({err}; refresh the patch)")
    return exp, problems


def has_loc_entry(root: str, path: str) -> bool:
    """A map record for the path, or a non-empty code-comment PO file for it."""
    text = _read(root, IDMAP) or ""
    for line in text.splitlines():
        if line.strip():
            try:
                if json.loads(line).get("path") == path:
                    return True
            except ValueError:
                pass
    po = _read(root, os.path.join(PO_CODE, path + ".po"))
    return bool(po and "msgid" in po)


# ---------------------------------------------------------------- English clone

def english_hashes(cfg: dict) -> dict[str, str]:
    """sha256 of every frozen file at the pinned commit, read through git objects."""
    clone, sha = cfg.get("english_clone_path"), cfg.get("english_commit")
    if not clone or not sha:
        raise LockError("CONFIG.yaml lacks english_clone_path or english_commit")
    if not os.path.isdir(clone):
        raise LockError(f"English clone not found at {clone}")
    r = subprocess.run(["git", "-C", clone, "ls-tree", "-r", "-z", sha], capture_output=True)
    if r.returncode != 0:
        raise LockError(f"git ls-tree failed for {sha}: {r.stderr.decode(errors='replace')}")
    wanted: list[tuple[str, str]] = []
    for rec in r.stdout.decode("utf-8").split("\0"):
        if not rec:
            continue
        meta, _, path = rec.partition("\t")
        mode, otype, oid = meta.split()
        if otype != "blob":
            continue
        if mode == "120000":
            raise LockError(f"symlink in English tree: {path}; not supported by the lock")
        if is_frozen(path):
            wanted.append((path, oid))
    out: dict[str, str] = {}
    if not wanted:
        return out
    proc = subprocess.run(["git", "-C", clone, "cat-file", "--batch"],
                          input="".join(f"{oid}\n" for _, oid in wanted).encode(),
                          capture_output=True)
    if proc.returncode != 0:
        raise LockError(f"git cat-file failed: {proc.stderr.decode(errors='replace')}")
    buf, pos = proc.stdout, 0
    for path, oid in wanted:
        nl = buf.index(b"\n", pos)
        head = buf[pos:nl].split()
        if len(head) != 3 or head[0].decode() != oid or head[1] != b"blob":
            raise LockError(f"unexpected cat-file header for {path}: {buf[pos:nl]!r}")
        size = int(head[2])
        data = buf[nl + 1:nl + 1 + size]
        out[path] = sha256_bytes(data)
        pos = nl + 1 + size + 1
    return out


# ---------------------------------------------------------------- commands

def cmd_write(root: str) -> int:
    entries = english_hashes(inv.read_config(root))
    if not entries:
        raise LockError("no frozen files found in the English tree")
    with open(os.path.join(root, MANIFEST), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(format_manifest(entries))
    print(f"wrote {MANIFEST}: {len(entries)} frozen files")
    return 0


def crlf_checkout_paths(root: str, paths: list[str]) -> set[str]:
    """English keys of the paths git checks out as CRLF by attribute (`text eol=crlf`) while the index holds LF.

    For these the working-tree bytes differ from the committed blob only by the checkout
    conversion; git itself treats them as unchanged, so the lock compares them after
    CRLF -> LF. Any other difference still fails. `paths` are English keys; git is asked
    about their working names.
    """
    if not paths or not os.path.exists(os.path.join(root, ".git")):
        return set()
    layer = enpath.load(root)
    work = {layer.work(p): p for p in paths}
    raw = git_bytes(root, "ls-files", "--eol", "-z", "--", *work).decode("utf-8", "replace")
    out = set()
    for rec in raw.split("\0"):
        info, _, path = rec.partition("\t")
        if info.startswith("i/lf") and "w/crlf" in info and "eol=crlf" in info:
            out.add(work.get(path, layer.english(path)))
    return out


def tree_problems(root: str, entries: dict[str, str]) -> list[str]:
    """Working tree against the manifest. Manifest keys are ENGLISH paths; the content is read where the file lives
    (its Spanish name once the rename is applied)."""
    problems, suspects = [], {}
    entries, patch_problems = _effective_entries_and_patch_problems(root, entries)
    layer = enpath.load(root)
    for path, want in sorted(entries.items()):
        full = layer.full(path)
        if not os.path.isfile(full):
            problems.append(f"MISSING  {path}")
            continue
        with open(full, "rb") as fh:
            data = fh.read()
        if sha256_bytes(data) != want:
            suspects[path] = data
    crlf = crlf_checkout_paths(root, sorted(suspects))
    for path, data in sorted(suspects.items()):
        if path in crlf and sha256_bytes(data.replace(b"\r\n", b"\n")) == entries[path]:
            continue
        problems.append(f"CHANGED  {path}")
    problems += patch_problems
    return sorted(problems, key=lambda x: x.split("  ", 1)[1])


def clone_problems(cfg: dict, entries: dict[str, str]) -> list[str]:
    english = english_hashes(cfg)
    problems = []
    for path in sorted(set(english) | set(entries)):
        if path not in entries:
            problems.append(f"NOT-LOCKED  {path} (frozen in English, absent from manifest)")
        elif path not in english:
            problems.append(f"NOT-IN-ENGLISH  {path} (in manifest, not frozen at pinned SHA)")
        elif english[path] != entries[path]:
            problems.append(f"MANIFEST-DIFFERS  {path} (manifest hash is not the English hash)")
    return problems


def cmd_verify(root: str) -> int:
    cfg = inv.read_config(root)
    entries = load_manifest(root)
    problems = tree_problems(root, entries)
    problems += localized_problems(root, entries, load_localized(root))
    try:
        problems += clone_problems(cfg, entries)
        clone_note = "and English clone agree"
    except LockError as e:
        problems.append(f"CLONE-UNREACHABLE  {e}")
        clone_note = ""
    for p in problems:
        print(p)
    if problems:
        print(f"lock_code --verify: FAIL ({len(problems)} problems)")
        return 1
    print(f"lock_code --verify: ok, {len(entries)} frozen files match the manifest {clone_note}")
    return 0


def git_bytes(root: str, *args: str) -> bytes:
    r = subprocess.run(["git", "-C", root, *args], capture_output=True)
    if r.returncode != 0:
        raise LockError(f"git {' '.join(args)} failed: {r.stderr.decode(errors='replace')}")
    return r.stdout


def cmd_write_localized(root: str) -> int:
    entries = load_manifest(root)
    layer = enpath.load(root)
    out = {}
    for path in sorted(localizing_paths(root) & set(entries)):
        full = layer.full(path)
        if not os.path.isfile(full):
            raise LockError(f"localizing file is missing: {path}")
        with open(full, "rb") as fh:
            h = sha256_bytes(fh.read())
        if h != entries[path]:
            out[path] = h
    with open(os.path.join(root, LOCALIZED), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(format_manifest(out))
    print(f"wrote {LOCALIZED}: {len(out)} localized files")
    return 0


def staged_violations(root: str, entries: dict[str, str]) -> list[str]:
    """Frozen paths that the index would commit in a changed or deleted state.

    A changed file is tolerated only if its family is localizing, it has a map or code-PO entry,
    and its new hash is the one recorded in the (staged) localized-code.sha256."""
    try:
        staged_loc = git_bytes(root, "show", f":{LOCALIZED}").decode("utf-8")
    except LockError:
        staged_loc = _read(root, LOCALIZED)
    try:
        localized = load_localized(root, staged_loc)
    except LockError:
        localized = {}
    ok = localizing_paths(root)
    patched, patch_bad = patched_expectations(root, entries)
    raw = git_bytes(root, "diff", "--cached", "--name-status", "-z", "--no-renames")
    parts = [p for p in raw.decode("utf-8").split("\0") if p]
    bad = []
    layer = enpath.load(root)
    for status, path in zip(parts[0::2], parts[1::2]):
        key = layer.english(path)            # git names the working path; the manifest names the English one
        if key not in entries:
            continue
        if status.startswith("D"):
            if layer.work(key) != path:
                continue                     # the old name of a file that is committed at its mapped name
            bad.append(f"DELETED  {key}")
            continue
        got = sha256_bytes(git_bytes(root, "show", f":{path}"))
        if got == entries[key] or got == patched.get(key):
            continue
        if key not in ok:
            bad.append(f"CHANGED  {key}")        # family not localizing: plain frozen violation
        elif not has_loc_entry(root, key):
            bad.append(f"CHANGED  {key} (UNMAPPED: no identifier-map or code PO entry)")
        elif localized.get(key) != got:
            bad.append(f"CHANGED  {key} (UNRECORDED: hash is not the one in {LOCALIZED})")
    bad += localized_problems(root, entries, localized)
    bad += patch_bad
    return bad


def cmd_check_staged(root: str) -> int:
    entries = load_manifest(root)
    bad = staged_violations(root, entries)
    for b in bad:
        print(b, file=sys.stderr)
    if bad:
        print("lock_code: commit rejected, frozen files must stay byte-identical to the English "
              "source (hard rule 1). Mark the task blocked instead.", file=sys.stderr)
        return 1
    return 0


def cmd_install_hook(root: str) -> int:
    hooks = git_bytes(root, "rev-parse", "--git-path", "hooks").decode().strip()
    hooks = hooks if os.path.isabs(hooks) else os.path.join(root, hooks)
    os.makedirs(hooks, exist_ok=True)
    path = os.path.join(hooks, "pre-commit")
    if os.path.exists(path):
        with open(path, encoding="utf-8", errors="replace") as fh:
            if HOOK_MARKER not in fh.read():
                raise LockError(f"{path} exists and is not managed by lock_code.py; not overwritten")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(HOOK_BODY)
    os.chmod(path, 0o755)
    print(f"installed {path}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--verify", action="store_true")
    g.add_argument("--check-staged", action="store_true")
    g.add_argument("--write-localized", action="store_true")
    g.add_argument("--install-hook", action="store_true")
    ap.add_argument("--root", default=None, help="repo root (default: parent of tools/)")
    a = ap.parse_args(argv)
    root = a.root or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    try:
        if a.write:
            return cmd_write(root)
        if a.verify:
            return cmd_verify(root)
        if a.write_localized:
            return cmd_write_localized(root)
        if a.check_staged:
            return cmd_check_staged(root)
        return cmd_install_hook(root)
    except LockError as e:
        print(f"lock_code: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
