#!/usr/bin/env python3
"""edition_blocks: text that only the Spanish edition has (plan v4-es-2, step k02).

Run me when: you add, change or check a block in translation/edition-blocks.yaml, or a tool must build or compare
"the PO applied to the English text" for a file that may carry such a block.

A PO entry is the translation of one English segment. A paragraph with no English segment (the credit to the English
source, the note on the license) cannot be a PO entry, and it must never sit inside a msgstr. It is declared in
translation/edition-blocks.yaml instead. One list, each entry checked:

  id        short unique name
  file      the English path that keys the PO file (for example lessons/front-matter.md)
  after     the segment id (msgctxt) the block follows, or `start`, or `end`
  replaces  (instead of `after`) the segment id of an English segment that the edition does not print: the block
            takes the place of that segment. The PO entry of the segment stays, with an empty msgstr. Use it for text
            that the English source prints for its own readers and that the edition replaces on purpose (the paragraph
            that points to the other edition: decision D1 of plan bow-es).
  text      one Markdown block, no empty line inside (a paragraph, a group of list items or of table rows)
  decision  the decision line or step that allows the block
  reason    one sentence in English
  order     optional integer; needed when two entries of one file have the same `after`

Where the block goes (tools/apply.py inserts it, with the code of this file; one code path for "apply" and for "verify"):

  segment id   one empty line, then the block, right after the segment. The line after the segment must be empty.
  start        before the first body block that is not empty (after the front matter), then one empty line.
  end          one empty line, then the block, after the last block that is not empty.
  replaces     the lines of the segment are not printed; the lines of the block stand in their place (no empty line added).

Checks that compare a finished file with the English text call strip_blocks() first. It removes exactly the lines that
apply inserted, and it puts back the English lines of each replaced segment. No other line is skipped.

Usage:
  python3 -I tools/edition_blocks.py --check    exit 0 only if every entry is valid and has its anchor
  python3 -I tools/edition_blocks.py --list     one line for each entry
"""
import os
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

BLOCKS_FILE = os.path.join("translation", "edition-blocks.yaml")
PO_DIR = os.path.join("translation", "po")
START, END = "start", "end"
FIELDS = ("id", "file", "text", "decision", "reason")
PLACE = ("after", "replaces")       # exactly one of the two
OPTIONAL = ("order",)
MARK = "\x00EDITION-BLOCK-%d\x00"


class EditionBlockError(ValueError):
    """The list of edition blocks is not valid."""


_cache = {}


def load(root=ROOT, path=None):
    """The entries of the list (a list of dicts), checked for their shape. A missing file is an empty list."""
    p = path or os.path.join(root, BLOCKS_FILE)
    if not os.path.isfile(p):
        return []
    mtime = os.stat(p).st_mtime_ns
    hit = _cache.get(p)
    if hit and hit[0] == mtime:
        return hit[1]
    with open(p, encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    entries = shape_problems(data)[1]
    _cache[p] = (mtime, entries)
    return entries


def shape_problems(data):
    """(problems, entries) for loaded YAML data. `load` raises on the first problem."""
    problems = []
    if data is None:
        data = []
    if not isinstance(data, list):
        raise EditionBlockError("edition blocks: the top level must be a list")
    seen = set()
    for n, e in enumerate(data, 1):
        where = "entry %d" % n
        if not isinstance(e, dict):
            raise EditionBlockError("%s: not a mapping" % where)
        where = "entry %d (%s)" % (n, e.get("id"))
        for k in FIELDS:
            if not isinstance(e.get(k), str) or not e[k].strip():
                raise EditionBlockError("%s: field `%s` is missing or empty" % (where, k))
        got = [k for k in PLACE if k in e]
        if len(got) != 1 or not isinstance(e[got[0]], str) or not e[got[0]].strip():
            raise EditionBlockError("%s: exactly one of `after` and `replaces` must be given, as a non-empty string" % where)
        if "replaces" in e and e["replaces"] in (START, END):
            raise EditionBlockError("%s: `replaces` names a segment id, not `start` or `end`" % where)
        extra = set(e) - set(FIELDS) - set(PLACE) - set(OPTIONAL)
        if extra:
            raise EditionBlockError("%s: unknown field(s) %s" % (where, ", ".join(sorted(extra))))
        if "order" in e and (not isinstance(e["order"], int) or isinstance(e["order"], bool)):
            raise EditionBlockError("%s: `order` must be an integer" % where)
        if e["id"] in seen:
            raise EditionBlockError("%s: duplicate id" % where)
        seen.add(e["id"])
        if any(not ln.strip() for ln in e["text"].strip("\n").split("\n")):
            raise EditionBlockError("%s: `text` is one block and has no empty line" % where)
    return problems, data


def text_lines(entry):
    return entry["text"].strip("\n").split("\n")


def for_file(entries, rel):
    return [e for e in entries if e["file"] == rel]


def ordered(entries):
    """The entries in insertion order: the list order, or `order` when it is given."""
    return [e for _, e in sorted(enumerate(entries), key=lambda p: (p[1].get("order", 0), p[0]))]


def plan(rel, entries):
    """(extra, fills, replace) for one file. `extra` is the `extra` argument of Segmentation.reassemble: a place -> marker
    lines. `replace` maps the id of each replaced segment to its marker (the `replace` argument of reassemble).
    `fills` maps each marker to the lines of its block. Call `fill` on the finished text. Empty when the file has none."""
    extra, fills, replace = {}, {}, {}
    for i, e in enumerate(ordered(for_file(entries, rel))):
        mark = MARK % i
        fills[mark] = text_lines(e)
        if "replaces" in e:
            replace[e["replaces"]] = mark
            continue
        add = [mark, ""] if e["after"] == START else ["", mark]
        extra.setdefault(e["after"], []).extend(add)
    return extra, fills, replace


def replaced_ids(rel, entries=None, root=ROOT):
    """The segment ids of file `rel` that a block replaces: such a segment needs no msgstr and is never translated."""
    entries = load(root) if entries is None else entries
    return {e["replaces"] for e in for_file(entries, rel) if "replaces" in e}


def fill(text, fills, eol="\n"):
    """Replace each marker line of `text` with the lines of its block."""
    for mark, lines in fills.items():
        if mark not in text:
            raise EditionBlockError("edition block marker lost (a step after reassemble changed the line)")
        text = text.replace(mark, eol.join(lines))
    return text


def english_lines(rel, sid, english=None, root=ROOT):
    """The lines of the English segment `sid` of file `rel` (`english` is the English text; default: the pinned clone)."""
    import enpath
    import segment
    english = enpath.english_source(rel, root) if english is None else english
    if english is None:
        raise EditionBlockError("no English text for %s: cannot put back the replaced segment %s" % (rel, sid))
    for b in segment.Segmentation(english, rel).blocks:
        if b.translate and b.id == sid:
            return list(b.lines)
    raise EditionBlockError("no segment %s in the English text of %s" % (sid, rel))


def strip_blocks(text, rel, entries=None, root=ROOT, english=None):
    """`text` of the finished file `rel` without the lines that apply inserted for its declared blocks. A block that
    replaces a segment is swapped back for the English lines of that segment (`english` is the English text; default:
    the pinned clone), so the text compares with the English file again."""
    entries = load(root) if entries is None else entries
    mine = ordered(for_file(entries, rel))
    if not mine:
        return text
    eol = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(eol)
    for e in reversed(mine):
        block = text_lines(e)
        n = len(block)
        for i in range(len(lines) - n + 1):
            if lines[i:i + n] != block:
                continue
            if "replaces" in e:
                lines[i:i + n] = english_lines(rel, e["replaces"], english, root)
                break
            if e["after"] == START:
                if i + n < len(lines) and lines[i + n] == "":
                    del lines[i:i + n + 1]
                    break
            elif i > 0 and lines[i - 1] == "":
                del lines[i - 1:i + n]
                break
    return eol.join(lines)


def po_ids(rel, root=ROOT):
    """The set of msgctxt of the PO file of `rel`, or None when there is no PO file."""
    import polib
    p = os.path.join(root, PO_DIR, rel + ".po")
    if not os.path.isfile(p):
        return None
    return {e.msgctxt for e in polib.pofile(p, wrapwidth=0, encoding="utf-8") if e.msgctxt}


def problems_for(rel, entries=None, ids=None, root=ROOT):
    """Problems of the entries of one file: a missing PO file, an orphan anchor, two blocks with one place and no order."""
    entries = load(root) if entries is None else entries
    mine = for_file(entries, rel)
    if not mine:
        return []
    out = []
    if ids is None:
        ids = po_ids(rel, root)
    if ids is None:
        return ["edition block %s: no PO file for %s" % (e["id"], rel) for e in mine]
    places = {}
    for e in mine:
        where = e.get("after") or e["replaces"]
        if where not in (START, END) and where not in ids:
            out.append("edition block %s: orphan anchor %s (no such segment in the PO file of %s)" % (e["id"], where, rel))
        places.setdefault(where if "after" in e else ("replaces", where), []).append(e)
        if "replaces" in e and any("replaces" in o and o is not e and o["replaces"] == e["replaces"] for o in mine):
            out.append("edition block %s: segment %s is replaced by more than one block" % (e["id"], e["replaces"]))
        if "replaces" in e and any("after" in o and o["after"] == e["replaces"] for o in mine):
            out.append("edition block %s: a block follows the replaced segment %s" % (e["id"], e["replaces"]))
    for after, group in places.items():
        if len(group) > 1 and any("order" not in e for e in group):
            out.append("edition blocks %s: the same place (%s) and no `order`" % (", ".join(e["id"] for e in group), after))
        elif len({e.get("order") for e in group}) != len(group):
            out.append("edition blocks %s: the same place (%s) and the same `order`" % (", ".join(e["id"] for e in group), after))
    return out


def check(root=ROOT, path=None):
    """All problems of the list, as strings. Empty means valid."""
    try:
        entries = load(root, path)
    except (EditionBlockError, yaml.YAMLError, OSError) as e:
        return ["edition blocks: %s" % e]
    out = []
    for rel in sorted({e["file"] for e in entries}):
        out += problems_for(rel, entries, None, root)
    return out


def main(argv):
    args = argv[1:]
    if len(args) != 1 or args[0] not in ("--check", "--list"):
        print(__doc__.split("Usage:")[1].rstrip())
        return 2
    if args[0] == "--list":
        try:
            entries = load()
        except (EditionBlockError, yaml.YAMLError) as e:
            print("FAIL %s" % e)
            return 1
        for e in entries:
            print("%s\t%s\t%s\t%s" % (e["id"], e["file"], e.get("after") or "replaces " + e["replaces"], e["decision"]))
        print("%d edition block(s)" % len(entries))
        return 0
    bad = check()
    for p in bad:
        print("FAIL %s" % p)
    print("edition blocks %s: %d problem(s)" % ("FAILED" if bad else "OK", len(bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
