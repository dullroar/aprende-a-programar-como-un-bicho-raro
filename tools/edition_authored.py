#!/usr/bin/env python3
"""edition_authored: files that the Spanish edition writes itself (plan v4-es-2, step k03).

Run me when: you list a file in translation/edition-authored.yaml, the English file of a listed file changes, or a
tool must know "is this file written by the edition, not built from a PO file?".

Most files are the English file plus a PO file. A front-door file (the root README.md) must differ in structure from
the English one. It is listed in translation/edition-authored.yaml. The tools do not compare a listed file with the
English file or with its PO file. They still lint it as Spanish text. This tool tells the maintainer when the English
file changes, by a SHA-256 hash.

Usage:
  python3 -I tools/edition_authored.py --check          exit 0 only if every entry is valid and its hash is current
  python3 -I tools/edition_authored.py --accept FILE    write the present hash of the English file of FILE
  python3 -I tools/edition_authored.py --list           one line for each entry

Library: is_authored(rel, root) answers the question for every tool. `rel` is the path of the file or its English key.
"""
import hashlib
import os
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

LIST_FILE = os.path.join("translation", "edition-authored.yaml")
FIELDS = ("file", "english", "english_sha256", "decision", "reason")
EMPTY_OK = ("english", "english_sha256")       # a file with no English file has neither


class AuthoredError(ValueError):
    """The list of edition-authored files is not valid."""


_cache = {}


def list_path(root=ROOT):
    return os.path.join(root, LIST_FILE)


def shape(data):
    """The entries of loaded YAML data, checked for their shape. Raises AuthoredError."""
    if data is None:
        data = []
    if not isinstance(data, list):
        raise AuthoredError("edition-authored: the top level must be a list")
    seen = set()
    for n, e in enumerate(data, 1):
        if not isinstance(e, dict):
            raise AuthoredError("entry %d: not a mapping" % n)
        where = "entry %d (%s)" % (n, e.get("file"))
        extra = set(e) - set(FIELDS)
        if extra:
            raise AuthoredError("%s: unknown field(s) %s" % (where, ", ".join(sorted(extra))))
        for k in FIELDS:
            v = e.get(k)
            if k in EMPTY_OK:
                if v is None:
                    e[k] = v = ""
                if not isinstance(v, str):
                    raise AuthoredError("%s: field `%s` must be a string" % (where, k))
            elif not isinstance(v, str) or not v.strip():
                raise AuthoredError("%s: field `%s` is missing or empty" % (where, k))
        if bool(e["english"]) != bool(e["english_sha256"]):
            raise AuthoredError("%s: `english` and `english_sha256` are both set or both empty" % where)
        if e["file"] in seen:
            raise AuthoredError("%s: duplicate file" % where)
        seen.add(e["file"])
    return data


def load(root=ROOT):
    """The entries (a list of dicts). A missing file is an empty list."""
    p = list_path(root)
    if not os.path.isfile(p):
        return []
    mtime = os.stat(p).st_mtime_ns
    hit = _cache.get(p)
    if hit and hit[0] == mtime:
        return hit[1]
    with open(p, encoding="utf-8") as fh:
        entries = shape(yaml.safe_load(fh))
    _cache[p] = (mtime, entries)
    return entries


def keys(root=ROOT):
    """Every path that names a listed file: the file path and the English key."""
    out = set()
    for e in load(root):
        out.add(e["file"])
        if e["english"]:
            out.add(e["english"])
    return out


def is_authored(rel, root=ROOT):
    """True when `rel` (the path of the file or its English key) is a file that the edition writes itself.
    The one function every tool uses for this question."""
    try:
        return rel in keys(root)
    except (AuthoredError, OSError, yaml.YAMLError):
        return False


def authored_set(root=ROOT):
    return sorted(e["file"] for e in load(root))


def english_hash(cfg, rel):
    """SHA-256 of `rel` at the pinned English commit, or None when the clone or the file is missing."""
    clone, sha = cfg.get("english_clone_path"), cfg.get("english_commit")
    if not clone or not sha or not os.path.isdir(clone):
        return None
    r = subprocess.run(["git", "-C", clone, "show", "%s:%s" % (sha, rel)], capture_output=True)
    return hashlib.sha256(r.stdout).hexdigest() if r.returncode == 0 else None


def read_config(root=ROOT):
    sys.path.insert(0, HERE)
    import inventory
    return inventory.read_config(root)


def problems(root=ROOT, cfg=None, hash_of=None):
    """Problem strings for the list. `hash_of(rel)` gives the hash of an English file (default: the pinned clone)."""
    try:
        entries = load(root)
    except (AuthoredError, yaml.YAMLError) as e:
        return ["edition-authored: %s" % e]
    out = []
    if hash_of is None:
        cfg = cfg if cfg is not None else read_config(root)

        def hash_of(rel):
            return english_hash(cfg, rel)
    for e in entries:
        f = e["file"]
        if not os.path.isfile(os.path.join(root, f)):
            out.append("%s: listed in %s but the file does not exist" % (f, LIST_FILE))
        if not e["english"]:
            continue
        now = hash_of(e["english"])
        if now is None:
            out.append("%s: the English file %s does not exist in the pinned English clone" % (f, e["english"]))
        elif now != e["english_sha256"]:
            out.append("%s: the English file %s changed since the last comparison. Compare the two files, update the "
                       "Spanish file, then run: python3 -I tools/edition_authored.py --accept %s" % (f, e["english"], f))
    return out


def accept(file, root=ROOT, cfg=None, hash_of=None):
    """Write the present hash of the English file of `file` into the list. Returns the new hash."""
    entries = load(root)
    hit = [e for e in entries if e["file"] == file]
    if not hit:
        raise AuthoredError("%s is not listed in %s" % (file, LIST_FILE))
    e = hit[0]
    if not e["english"]:
        raise AuthoredError("%s has no English file; nothing to accept" % file)
    if hash_of is None:
        cfg = cfg if cfg is not None else read_config(root)
        now = english_hash(cfg, e["english"])
    else:
        now = hash_of(e["english"])
    if now is None:
        raise AuthoredError("the English file %s does not exist in the pinned English clone" % e["english"])
    path = list_path(root)
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    # Edit only the hash line of this entry, so the comments and the layout stay.
    start = next((i for i, ln in enumerate(lines) if ln.startswith("- file:") and ln.split(":", 1)[1].strip().strip("\"'") == file), None)
    if start is None:
        raise AuthoredError("cannot find the entry of %s in %s" % (file, LIST_FILE))
    for i in range(start + 1, len(lines)):
        if lines[i].startswith("- "):
            break
        if lines[i].strip().startswith("english_sha256:"):
            indent = lines[i][:len(lines[i]) - len(lines[i].lstrip())]
            lines[i] = '%senglish_sha256: "%s"' % (indent, now)
            break
    else:
        raise AuthoredError("no english_sha256 line in the entry of %s" % file)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write("\n".join(lines))
    _cache.pop(path, None)
    return now


def main(argv):
    args = argv[1:]
    try:
        if args == ["--list"]:
            for e in load():
                print("%s  english=%s  %s  %s" % (e["file"], e["english"] or "-", e["decision"], e["reason"]))
            return 0
        if args == ["--check"]:
            found = problems()
            for p in found:
                print("FAIL " + p)
            print("edition-authored: %s" % ("FAIL (%d)" % len(found) if found else "OK (%d file(s))" % len(load())))
            return 1 if found else 0
        if len(args) == 2 and args[0] == "--accept":
            print("accepted %s: english_sha256 is now %s" % (args[1], accept(args[1])))
            return 0
    except (AuthoredError, yaml.YAMLError) as e:
        print("FAIL %s" % e)
        return 1
    print(__doc__.split("Usage:")[1].split("Library:")[0].rstrip())
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
