#!/usr/bin/env python3
"""apply: write PO targets back into a Markdown file (plan 5.2, 7.1 R2, 8; invariant I1/T0).

One PO file per Markdown file: translation/po/<path>.po. Each entry is one translatable segment:

  msgctxt  segment id (s-<sha12>-<pos>)          msgid   the English MASKED text
  msgstr   the Spanish MASKED text (placeholders such as ⟦CODE_0001⟧ stay as they are)
  #:       <path>:<first line>                   #, fuzzy   marks a draft: NOT applied until the flag is cleared

PO files hold text only; provenance lives in the JSONL ledger. Applying a PO file to the English source:

  * replaces only the lines of segments that have a non-empty, non-fuzzy msgstr (R2); every other line,
    prefix, suffix, fence, comment, table separator and generated block is copied unchanged;
  * expands the phase macros {{phase.N.letter}}, {{phase.N.name}} and {{acronym.word}} in the TRANSLATED
    text from the locale catalog, before placeholders are restored, so English-side {{...}} macros that
    were masked are never touched;
  * checks invariant I2 (placeholders) on every target and fails closed: a wrong target raises ApplyError
    and no output is written.

An identity PO (msgstr == msgid) and an empty PO (no msgstr) both reproduce the English file byte for byte.
A PO entry whose segment id is not in the English file is an orphan (stale after the English changed): it
is an error in strict mode (the default) so a moved or edited paragraph cannot be silently dropped.

Usage:
  python3 -I tools/apply.py --identity [FILE.md ...]   T0 through the PO layer on every hand-written file
  python3 -I tools/apply.py --init FILE.md [--identity] [--po PO]    create a PO (empty msgstr, or identity)
  python3 -I tools/apply.py FILE.md [--po PO] [--out OUT|-|--write] [--lang es] [--lenient]
                                       apply a PO file (no --out/--write = dry run with counts only)
  python3 -I tools/apply.py --relink [--write] [FILE.md ...]
                                       re-aim the link fragments of every hand-written file (or the named ones) after
                                       `anchors.py --generate`: the file is its PO applied (or the English text) through
                                       anchors.layout_text; prints the files that change, writes them with --write
"""
import os
import re
import sys

import polib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "lessons", "book", "locale"))
import anchors  # noqa: E402
import categories  # noqa: E402
import catalog  # noqa: E402
import edition_authored  # noqa: E402
import edition_blocks  # noqa: E402
import enpath  # noqa: E402
import fence_comments  # noqa: E402
import segment  # noqa: E402
import wikipedia_map  # noqa: E402

PO_DIR = os.path.join(ROOT, "translation", "po")
DEFAULT_LANG = "es"


class ApplyError(ValueError):
    """The PO file cannot be applied to this source. Nothing is written."""


def po_path_for(rel_path, po_dir=PO_DIR):
    return os.path.join(po_dir, rel_path + ".po")


def new_po(seg, rel_path, identity=False):
    """A PO file for `seg`: one entry per translatable segment (msgstr empty, or equal to msgid)."""
    po = polib.POFile(wrapwidth=0)
    po.metadata = {
        "Project-Id-Version": "aprende-a-programar-como-un-bicho-raro",
        "Language": "es-419",
        "MIME-Version": "1.0",
        "Content-Type": "text/plain; charset=UTF-8",
        "Content-Transfer-Encoding": "8bit",
    }
    for b in seg.segments():
        po.append(polib.POEntry(msgctxt=b.id, msgid=b.masked, msgstr=b.masked if identity else "",
                                occurrences=[(rel_path, str(b.start + 1))]))
    return po


def load_po(path):
    po = polib.pofile(path, wrapwidth=0, encoding="utf-8")
    seen = set()
    for e in po:
        if not e.msgctxt:
            raise ApplyError("%s: entry without msgctxt (segment id): %r" % (path, e.msgid[:40]))
        if e.msgctxt in seen:
            raise ApplyError("%s: duplicate segment id %s" % (path, e.msgctxt))
        seen.add(e.msgctxt)
    return po


def targets_from_po(po, seg, cat=None, strict=True):
    """Map segment id -> translated masked text (macros expanded). Returns (targets, stats).

    Empty msgstr and fuzzy entries are not applied (the English stays). A msgid that differs from the
    English masked text means the entry belongs to an older English text: error in strict mode.
    """
    by_id = {b.id: b for b in seg.segments()}
    targets = {}
    stats = {"segments": len(by_id), "applied": 0, "empty": 0, "fuzzy": 0, "orphan": 0, "stale": 0}
    errors = []
    for e in po:
        b = by_id.get(e.msgctxt)
        if b is None:
            stats["orphan"] += 1
            errors.append("orphan entry %s (no such segment in the English file)" % e.msgctxt)
            continue
        if e.msgid != b.masked:
            stats["stale"] += 1
            errors.append("entry %s: msgid is not the current English text" % e.msgctxt)
            continue
        if "fuzzy" in e.flags:
            stats["fuzzy"] += 1
            continue
        if not e.msgstr.strip():
            stats["empty"] += 1
            continue
        text = e.msgstr
        if cat is not None and "{{" in text:
            try:
                text = cat.expand(text)
            except catalog.CatalogError as ex:
                raise ApplyError("entry %s: %s" % (e.msgctxt, ex)) from None
        targets[e.msgctxt] = text
        stats["applied"] += 1
    if strict and errors:
        raise ApplyError("; ".join(errors))
    return targets, stats


# A msgstr may mark a text that a frozen family prints in English (the pattern and the subject of regex-pcre2) with
# KEEP_OPEN ... KEEP_CLOSE. The category passes below never change a marked text. The marks are removed from the output.
KEEP_OPEN, KEEP_CLOSE = "⁅", "⁆"
_KEEP_RE = re.compile("%s(.*?)%s" % (KEEP_OPEN, KEEP_CLOSE), re.S)
# The marks are allowed only in the PO files of this list (step k05, item 6). Key: the English source path of the file.
# Value: the frozen-family reason (the family prints the marked text in English). Add a row only with a reason.
KEEP_MARK_FILES = {
    "lessons/study-guides/languages/regex-engines-and-sed.md":
        "regex-pcre2 is a frozen family: the pattern and the subject that it prints keep the English category words",
}


def keep_mark_problems(rel_path, texts):
    """Problems for the keep marks in `texts` (msgstr values) of the file `rel_path`: empty when the file may use them."""
    if not any(KEEP_OPEN in t or KEEP_CLOSE in t for t in texts):
        return []
    if not str(KEEP_MARK_FILES.get(rel_path, "")).strip():
        return ["%s: keep marks %s %s are not allowed here (list the file with a frozen-family reason in KEEP_MARK_FILES)"
                % (rel_path, KEEP_OPEN, KEEP_CLOSE)]
    opens = sum(t.count(KEEP_OPEN) for t in texts)
    closes = sum(t.count(KEEP_CLOSE) for t in texts)
    if opens != closes:
        return ["%s: %d keep mark(s) open and %d close" % (rel_path, opens, closes)]
    return []


def _protect_kept(text):
    kept = []

    def hide(m):
        kept.append(m.group(1))
        return "%d" % (len(kept) - 1)
    return _KEEP_RE.sub(hide, text), kept


def _restore_kept(text, kept):
    return re.sub("(\\d+)", lambda m: kept[int(m.group(1))], text)


def apply_text(text, po, rel_path="", cat=None, strict=True, blocks=None):
    """Return (new_text, stats): `text` with the PO targets applied, then the edition blocks declared for the file
    (tools/edition_blocks.py; `blocks` is a list of entries, default the list in translation/edition-blocks.yaml)."""
    try:
        seg = segment.Segmentation(text, rel_path)
    except segment.SegmentError as e:
        raise ApplyError("segmenter refused %s: %s" % (rel_path, e)) from None
    targets, stats = targets_from_po(po, seg, cat, strict)
    marks = keep_mark_problems(rel_path, targets.values())
    if marks:
        raise ApplyError("; ".join(marks))
    extra, fills, replace = edition_blocks.plan(rel_path, edition_blocks.load(ROOT) if blocks is None else blocks)
    try:
        out = seg.reassemble(targets, extra, replace)
    except ValueError as e:
        raise ApplyError("%s: %s" % (rel_path, e)) from None
    out, kept = _protect_kept(out)
    if rel_path in category_files() and any(e.msgstr and e.msgstr != e.msgid and "fuzzy" not in e.flags for e in po):
        out = localize_category_rows(out)
    if rel_path in category_prose_files() and any(e.msgstr and e.msgstr != e.msgid and "fuzzy" not in e.flags for e in po):
        out = localize_category_words(out)
    if any(e.msgstr and e.msgstr != e.msgid and "fuzzy" not in e.flags for e in po):
        out = localize_row_labels(out)
        out = localize_fence_comments(out)
    out = _restore_kept(out, kept)
    if any(e.msgstr and e.msgstr != e.msgid and "fuzzy" not in e.flags for e in po):       # not an identity or empty PO
        out = wikipedia_map.rewrite_urls(out, wikipedia_map.cached_map(ROOT))     # a link to a page that has a Spanish page (step c14)
    if fills:          # after the category passes: the text of a block is the edition's own and is never rewritten
        try:
            out = edition_blocks.fill(out, fills, seg.eol)
        except edition_blocks.EditionBlockError as e:
            raise ApplyError("%s: %s" % (rel_path, e)) from None
    return out, stats


CATEGORY_PROSE_FILES = os.path.join("translation", "part2", "category-localized-prose.txt")
# (?=tc_tab): the m4 entry's glued-word example `Meetingstc_tab` names the word followed by a macro
# (?<=Debugging Learning)(?=\)): the last word of the four-word list `$(word n,Meetings Coding Debugging Learning)` (make-gnu)
# (?<=Meetings) ... (?=Meetings): the tape `MeetingsCodingDebuggingLearningMeetings` of regex-pcre2grep glues the words
_AFTER_EN = "".join("|(?<=%s)" % w for w in categories.EN)
_WORD_RE = re.compile(r"(?:(?<![\w(])|(?<=xxx)%s)(%s)(?:(?=tc_tab)|(?![\w)])|(?<=Debugging Learning)(?=\))|(?<=Learning, Meetings)(?=\))|(?=%s))"
                      % (_AFTER_EN, "|".join(categories.EN), "|".join(categories.EN)))
# a regex alternation of the four words, `(Meetings|Coding|Debugging|Learning)`, bare or with the Markdown-escaped pipe `\|`
_ALT_RE = re.compile(r"\((%s)\)" % r"\\?\|".join(categories.EN))
# the README excerpt of a regex that reads a category with [A-Za-z] shows the accent-safe class the code now holds
_WIDE = "[A-Za-zÁÉÍÓÚáéíóúñ]"


def category_prose_files():
    """English keys of Markdown files whose family was localized and whose prose or inline spans name the categories."""
    try:
        with open(os.path.join(ROOT, CATEGORY_PROSE_FILES), encoding="utf-8") as fh:
            return {ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")}
    except OSError:
        return set()


# an English gloss after the Spanish word of the same category, `**Depuración** (Debugging)`: the program prints the Spanish
# word now, so the gloss has no use. A gloss of another word stays.
_GLOSS_RE = re.compile(r"((?:\*\*)?(?:%s)(?:\*\*)?) \((%s)\)" % ("|".join(categories.ES), "|".join(categories.EN)))


# a word that opens a parenthesis and ends it or is followed by a comma; `(Coding, Learning)` (two English words) stays
_PAREN_RE = re.compile(r"(?<=\()(%s)(?=\)|,(?! (?:%s)))" % ("|".join(categories.EN), "|".join(categories.EN)))


def _drop_gloss(m):
    word = m.group(1).strip("*")
    return m.group(1) if categories.EN_TO_ES[m.group(2)] == word else m.group(0)


LABEL_RE = re.compile(r"^(\|\s*\*\*)(%s)(\*\*\s*\|)" % "|".join(categories.EN))


def localize_row_labels(text):
    """Outside fences, the first cell of a table row that holds only a category word in bold, `| **Debugging** | ...`, is the
    name of a concept (the activity), not a program output. It gets the Spanish word in every file, frozen family or not."""
    out, fence = [], None
    for line in text.split("\n"):
        s = line.lstrip()
        if fence is None and (s.startswith("```") or s.startswith("~~~")) and len(line) - len(s) <= 3:
            fence = s[:3]
        elif fence is not None and s.startswith(fence):
            fence = None
        elif fence is None:
            line = LABEL_RE.sub(lambda m: m.group(1) + categories.EN_TO_ES[m.group(2)] + m.group(3), line)
        out.append(line)
    return "\n".join(out)


# the word that closes a parenthesis after "otra vez" or "vuelve a ser": `(otra vez Meetings)` (tar guide, the fifth slot),
# `(la quinta tarjeta vuelve a ser Meetings)` (find-posix README)
_AGAIN_RE = re.compile(r"(?:(?<=otra vez )|(?<=vuelve a ser ))(%s)(?=\))" % "|".join(categories.EN))


def localize_category_words(text):
    """Outside fenced blocks, a whole English category word (in prose, a table cell or an inline code span) gets the mapped
    Spanish word. A word directly inside parentheses is a gloss of a Spanish term, e.g. 'Depuración (Debugging)', and stays,
    as do link targets."""
    out, fence, mermaid = [], None, False
    for line in text.split("\n"):
        s = line.lstrip()
        if fence is None and (s.startswith("```") or s.startswith("~~~")) and len(line) - len(s) <= 3:
            fence = s[:3]
            mermaid = s[3:].strip().lower().startswith("mermaid")
        elif fence is not None and s.startswith(fence):
            fence = None
            mermaid = False
        elif fence is not None and mermaid and (s.startswith("accDescr:") or s.startswith('state "')):
            # Mermaid display text only (an accDescr sentence or a state label); node IDs and syntax never match a whole word.
            line = _WORD_RE.sub(lambda m: categories.EN_TO_ES[m.group(1)], line)
        elif fence is not None and mermaid and '"' in line:
            # a node or edge label: only the text inside double quotes changes; IDs and syntax stay
            line = re.sub(r'"[^"]*"', lambda q: _WORD_RE.sub(lambda m: categories.EN_TO_ES[m.group(1)], q.group(0)), line)
        elif fence is None:
            # a bold-only word (| **Debugging** | ...) is a row label of a concept table: the Spanish edition names it in Spanish
            parts = re.split(r"(\]\([^)]*\)|https?://\S+)", line)
            for i in range(0, len(parts), 2):
                parts[i] = _GLOSS_RE.sub(_drop_gloss, parts[i])
                parts[i] = _ALT_RE.sub(lambda m: re.sub("|".join(categories.EN), lambda w: categories.EN_TO_ES[w.group(0)], m.group(0)), parts[i])
                parts[i] = _WORD_RE.sub(lambda m: categories.EN_TO_ES[m.group(1)], parts[i]).replace("[A-Za-z]", _WIDE)
                # a word in parentheses in running text, `(Meetings)` or `(Meetings, Coding)`; a code span keeps its own text
                spans = re.split(r"(`[^`]*`)", parts[i])
                for j in range(0, len(spans), 2):
                    spans[j] = _PAREN_RE.sub(lambda m: categories.EN_TO_ES[m.group(1)], spans[j])
                    spans[j] = _AGAIN_RE.sub(lambda m: categories.EN_TO_ES[m.group(1)], spans[j])
                parts[i] = "".join(spans)
            line = "".join(parts)
        out.append(line)
    return "\n".join(out)


CATEGORY_FILES = os.path.join("translation", "part2", "category-localized-md.txt")
# a row: optional indent, the word, then a TAB or two or more spaces and a number (a space-padded sample row of an answer key)
ROW_RE = re.compile(r"^(\s*)(%s)(?=\t| {2,}\d)( *)" % "|".join(categories.EN))


def _row_sub(m):
    """Spanish word for the English one. The spacing stays as it was: check I13 compares fence blocks except for the words."""
    return m.group(1) + categories.EN_TO_ES[m.group(2)] + m.group(3)

# the four words in order, space-separated, inside a quoted string (a copied split("Meetings Coding Debugging Learning", ...))
LIST_RE = re.compile(r'(?<=")%s(?=")|(?<=\{)%s(?=\})' % (" ".join(categories.EN), " ".join(categories.EN)))


# a hand-trace summary line in a fence: `Meetings 15 15 / Coding 19 34 / ...` (word, hours, total; slash-separated)
TRACE_RE = re.compile(r"(?:(?<=^)|(?<= / )|(?<=\()|(?<=: ))(%s)(?= \d+ \d+(?: / |$|[,).]))" % "|".join(categories.EN))

# an ed-weird buffer line in a fence: `Meetings 15|(15 x)`, `Coding 9`, and the same line as the right-hand column of a
# two-column listing (the word is the first one or follows two or more spaces; a number comes next; a mark, a blank or the end closes it)
LEDGER_RE = re.compile(r"(?:(?<=^)|(?<=  ))(%s)(?= \d+(?:[|!]|\s{2,}|$| x+(?:\s|$)))" % "|".join(categories.EN))

# the category of a JSON record in a fence: `{"category":"Meetings","hours":15}`
JSON_RE = re.compile(r'(?<="category":")(%s)(?=")' % "|".join(categories.EN))

# the four words in order, each double-quoted, space-separated (a copied Lisp list literal)
QUOTED_LIST_RE = re.compile(" ".join('"%s"' % w for w in categories.EN))


# sed tape in a fence (regex-sed): `cats:Coding,Debugging,` list items, ` c:Coding `, `ret:row Coding<TAB>`, `'Coding',14` in SQL
_EN_ALT = "|".join(categories.EN)
SED_TAPE_RE = re.compile(r"(?:(?<=cats:)|(?<=,)|(?<= c:)|(?<=ret:row )|(?<=,'))(%s)(?=,|\s|\t|',\d|$)" % _EN_ALT)
# a fenced line that is a sed s/// command (the accent-safe class goes into its regex, as in the code)
SED_CMD_RE = re.compile(r"^s/")
# a copied archive record in a fence (tar-gnu): `category=Meetings, hours=13`; the word after `category=` follows the code
KEYVAL_RE = re.compile(r"(?<=category=)(%s)(?=,|\s|$)" % _EN_ALT)


def category_files():
    """Markdown files whose family prints the Spanish card categories (decision 11): one path per line."""
    try:
        with open(os.path.join(ROOT, CATEGORY_FILES), encoding="utf-8") as fh:
            return {ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")}
    except OSError:
        return set()


def localize_category_rows(text):
    """Inside fenced blocks only, a line that starts with an English category word and a TAB (a copied output row) gets the
    mapped Spanish word. Nothing else in a fence changes."""
    out, fence = [], None
    for line in text.split("\n"):
        s = line.lstrip()
        if fence is None and (s.startswith("```") or s.startswith("~~~")) and len(line) - len(s) <= 3:
            fence = s[:3]
        elif fence is not None and s.startswith(fence):
            fence = None
        elif fence is not None:
            line = ROW_RE.sub(_row_sub, line)
            line = LIST_RE.sub(lambda m: " ".join(categories.ES), line)
            line = QUOTED_LIST_RE.sub(lambda m: " ".join('"%s"' % w for w in categories.ES), line)
            line = TRACE_RE.sub(lambda m: categories.EN_TO_ES[m.group(1)], line)
            line = LEDGER_RE.sub(lambda m: categories.EN_TO_ES[m.group(1)], line)
            line = JSON_RE.sub(lambda m: categories.EN_TO_ES[m.group(1)], line)
            line = SED_TAPE_RE.sub(lambda m: categories.EN_TO_ES[m.group(1)], line)
            line = KEYVAL_RE.sub(lambda m: categories.EN_TO_ES[m.group(1)], line)
            if SED_CMD_RE.match(line):
                line = line.replace("[A-Za-z]", _WIDE)
        out.append(line)
    return "\n".join(out)


def localize_fence_comments(text):
    """Inside fenced blocks only, a comment that the book wrote and that is on translation/fence-comments.json gets its
    Spanish text (step c17). Nothing else in a fence changes."""
    if not fence_comments.load():
        return text
    out, fence = [], None
    for line in text.split("\n"):
        s = line.lstrip()
        if fence is None and (s.startswith("```") or s.startswith("~~~")) and len(line) - len(s) <= 3:
            fence = s[:3]
        elif fence is not None and s.startswith(fence):
            fence = None
        elif fence is not None:
            line = fence_comments.to_spanish(line)
        elif "`" in line:
            # step v02: a listed text inside an inline code span (a placeholder of a command, `<tu-carpeta>`); prose stays
            line = re.sub(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)",
                          lambda m: m.group(1) + fence_comments.to_spanish(m.group(2)) + m.group(1), line)
        out.append(line)
    return "\n".join(out)


def identity_check(text, rel_path=""):
    """T0 through the PO layer, for an identity PO and an empty PO. Returns problem strings."""
    problems = []
    try:
        seg = segment.Segmentation(text, rel_path)
    except segment.SegmentError as e:
        return ["segmenter refused: %s" % e]
    # A finished working file already carries its declared edition blocks, and the anchors of a block are ids of the
    # English segments. Such a file is not the English text: do not add the blocks a second time (step c22).
    finished = edition_blocks.strip_blocks(text, rel_path) != text
    for identity in (True, False):
        label = "identity" if identity else "empty"
        po = new_po(seg, rel_path, identity)
        # round trip the PO through its serialized form, as a file on disk would be
        po = polib.pofile(po.__unicode__(), wrapwidth=0)
        try:
            out, _ = apply_text(text, po, rel_path, **({"blocks": []} if finished else {}))
        except ApplyError as e:
            problems.append("%s PO: %s" % (label, e))
            continue
        if finished:
            if out != text:
                problems.append("%s PO changed the file" % label)
        elif edition_blocks.strip_blocks(out, rel_path) != text:    # a declared edition block (k02) is added text, not a change
            problems.append("%s PO changed the file" % label)
    return problems


def source_text(rel, path):
    """The text a PO is built on and applied to: the pinned English text of the file with English key `rel` (segment ids are
    hashes of it; the working file of an untranslated page has its references remapped, so its ids would differ). A file
    that has no pinned English text (a scratch file in a test) is read as it is."""
    en = enpath.english_source(rel, ROOT)
    return en if en is not None else segment.read_raw(path)


def write_text(path, text):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def rel(path):
    """The English key of a file (PO files, ledger and anchors name files by their English path)."""
    return enpath.locate(path, ROOT)[0]


def identity_files(files, root=ROOT, layer=None):
    """T0 through the PO layer on each file, read at its working path. Returns (failures, lines): `files` are English
    keys or paths in either form; each failure is a line naming the English key."""
    layer = layer or enpath.load(root)
    bad = []
    for arg in files:
        p, full = enpath.locate(arg, root, layer)
        if edition_authored.is_authored(p, root):
            continue                                   # the edition writes this file itself (k03): no PO layer
        probs = identity_check(segment.read_raw(full), p)
        if probs:
            bad.append("FAIL %s: %s" % (p, "; ".join(probs)))
    return bad


def expected_text(rel, path, cat=None, root=ROOT):
    """What the working file with English key `rel` must contain: its PO applied to the English text (the English text when
    there is no PO), through anchors.layout_text. The same text verify.py compares the file with."""
    text = source_text(rel, path)
    po_path = po_path_for(rel)
    if os.path.isfile(po_path):
        text, _ = apply_text(text, load_po(po_path), rel, cat or catalog.load(DEFAULT_LANG), strict=False)
    return anchors.layout_text(text, rel, None, root)


def relink(files, write=False, root=ROOT):
    """Bring the link fragments of `files` (English keys or paths; every authored file by default) in line with
    translation/anchors.json. Returns the English keys of the files that differ from their expected text."""
    layer = enpath.load(root)
    cat = catalog.load(DEFAULT_LANG)
    changed = []
    for arg in files or segment.authored_files(root):
        rel_key, full = enpath.locate(arg, root, layer)
        if not rel_key.endswith(".md") or not os.path.isfile(full):
            continue
        if edition_authored.is_authored(rel_key, root):
            print("skipped %s: the edition writes this file itself (translation/edition-authored.yaml)" % rel_key)
            continue
        want = expected_text(rel_key, full, cat, root)
        if segment.read_raw(full) != want:
            changed.append(rel_key)
            if write:
                write_text(full, want)
    return changed


def main(argv):
    args = argv[1:]
    if "--relink" in args:
        rest = [a for a in args if a not in ("--relink", "--write")]
        try:
            changed = relink(rest, write="--write" in args)
        except (ApplyError, catalog.CatalogError, OSError) as e:
            print("FAIL %s" % e)
            return 1
        for rel_key in changed:
            print("%s %s" % ("relinked" if "--write" in args else "would change", rel_key))
        print("relink: %d file(s) %s" % (len(changed), "written" if "--write" in args else "differ"))
        return 0
    if not args:
        print(__doc__.split("Usage:")[1].rstrip())
        return 2

    def opt(name):
        if name in args:
            i = args.index(name)
            val = args[i + 1] if i + 1 < len(args) else None
            if val is None:
                raise SystemExit("%s needs a value" % name)
            del args[i:i + 2]
            return val
        return None

    flag_identity = "--identity" in args
    flag_init = "--init" in args
    flag_lenient = "--lenient" in args
    flag_write = "--write" in args
    args = [a for a in args if a not in ("--identity", "--init", "--lenient", "--write")]
    po_arg, out_arg, lang = opt("--po"), opt("--out"), opt("--lang") or DEFAULT_LANG

    if flag_identity and not flag_init:
        files = args or segment.authored_files()
        failing = identity_files(files)
        for line in failing:
            print(line)
        bad = len(failing)
        print("apply identity %s: %d file(s), %d failing" % ("FAILED" if bad else "OK", len(files), bad))
        return 1 if bad else 0

    if len(args) != 1:
        print("expected exactly one FILE.md; see usage")
        return 2
    rp, src = enpath.locate(args[0], ROOT)
    if flag_write and edition_authored.is_authored(rp, ROOT):
        print("skipped %s: the edition writes this file itself (translation/edition-authored.yaml); apply never writes it" % rp)
        return 0
    text = source_text(rp, src)
    if flag_init:
        target = po_arg or po_path_for(rp)
        if os.path.exists(target):
            print("refusing to overwrite %s" % target)
            return 1
        try:
            seg = segment.Segmentation(text, rp)
        except segment.SegmentError as e:
            print("FAIL %s" % e)
            return 1
        os.makedirs(os.path.dirname(target), exist_ok=True)
        new_po(seg, rp, flag_identity).save(target)
        print("wrote %s (%d entries)" % (target, len(seg.segments())))
        return 0

    try:
        po = load_po(po_arg or po_path_for(rp))
        out, st = apply_text(text, po, rp, catalog.load(lang), strict=not flag_lenient)
    except (ApplyError, catalog.CatalogError, OSError) as e:
        print("FAIL %s" % e)
        return 1
    out = anchors.layout_text(out, rp)          # renamed paths in the layout of the checkout, fragments of the translated headings
    if flag_write:
        write_text(src, out)
    elif out_arg and out_arg != "-":
        write_text(out_arg, out)
    elif out_arg == "-":
        sys.stdout.write(out)
    print("applied %(applied)d of %(segments)d segments (empty %(empty)d, fuzzy %(fuzzy)d, "
          "orphan %(orphan)d, stale %(stale)d)" % st, file=sys.stderr if out_arg == "-" else sys.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
