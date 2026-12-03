#!/usr/bin/env python3
"""Edition checks of plan v4-es-2: deterministic checks for the systemic findings of the review of 2026-11-30.

Run me when: you change Spanish text, a heading, a link or a locale string, and you must know if the edition
still reads as a Spanish book. Also run me before a commit of a content step (use --only with the check ids).

Usage:
  python3 -I tools/edition_checks.py                 run all the checks
  python3 -I tools/edition_checks.py --only E01,E05  run only those checks
  python3 -I tools/edition_checks.py --list          print one line for each check: id and title
  python3 -I tools/edition_checks.py --summary       print only the count of failures of each check
  python3 -I tools/edition_checks.py --paths docs 'lessons/*.md'   limit the corpus to files, folders or patterns

Each failure prints `ID path:line message`. The exit code is 0 only when every selected check passes.
The tool needs only the standard library and PyYAML. The option --root is for the tests (fixtures).
"""
import argparse
import difflib
import fnmatch
import json
import os
import re
import subprocess
import sys
from collections import Counter
from urllib.parse import unquote

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import glossary_check  # noqa: E402

CATEGORY_WORDS = ("Meetings", "Coding", "Debugging", "Learning")
CATEGORY_ALLOW_FILE = "translation/category-english-allow.txt"
DECISIONS_FILE = "plans/v4-es-2/records/d01-decisions.md"
ENGLISH_ARTIFACT = re.compile(r"(^|/)(curriculum\.(pdf|epub)|learn-programming-the-weird-way[^/]*)$")
ENGLISH_TITLE = "Learn Programming the Weird Way!"
BAD_SUBTITLE = re.compile(r"Funciones (del lenguaje|de los lenguajes)")
DECISION_LABELS = {"yes", "Yes", "sí", "no", "true", "false"}
# E10: a decision label that is a literal value of the code. Key: (path suffix, label). Value: the reason.
# Add a row only with a reason. The reason is the same for the entry, the lesson and the guide copy.
_FORTH_FLAG = "the node shows the Forth flag that until consumes (a literal value of the code)"
E10_LITERAL_ALLOW = {
    (suffix, label): _FORTH_FLAG
    for suffix in ("src/forth/README.md", "lessons/lenguajes/forth.md", "lessons/guias-de-estudio/lenguajes/forth.md")
    for label in ("true", "false")
}
# E13: a comment line that may keep English. Key: "path:line-text". Value: the reason. It is the list of program output
# (step k05, item 4): a locked program writes the line, so the book cannot translate it.
_LISP_NOTE = "# PUNCH had 5 OR methods and 3 ran: the class precedence list is the loop, and OR is the stop rule"
_TCL_NOTE = "# every proc that ran was fetched from SQLite by unknown: born category hours init runid week"
E13_ALLOW = {
    "lessons/lenguajes/lisp.md:" + _LISP_NOTE: "program output of src/lisp-weird (locked program)",
    "lessons/guias-de-estudio/lenguajes/common-lisp.md:" + _LISP_NOTE: "program output of src/lisp-weird (locked program)",
    "lessons/lenguajes/tcl.md:" + _TCL_NOTE: "program output of src/tcl-weird (locked program)",
    "lessons/guias-de-estudio/lenguajes/tcl.md:" + _TCL_NOTE: "program output of src/tcl-weird (locked program)",
    "lessons/respuestas.md:# PUNCH had 0 OR methods and 5 ran: the class precedence list is the loop, and OR is the stop rule":
        "program output of src/lisp-weird after the mutation of answer B10 (locked program)",
}
# Step c23 (finding F8): the list holds English words that are not Spanish words. A comment needs two of them.
E13_WORDS = frozenset("the and of to is are that with from this for it its be by not when then until after before "
                      "into each all was which than on at as returns kept going passes passed "
                      "stop rule final state tally marks".split())
# A comment after code (`x = 1   # the die`) starts at a marker that follows a space.
E13_NOTE = re.compile(r"\s<-\s+(\S.*)$")
E13_TRAILING =re.compile(r"(?:^|\s)(?:#|//|--|;|⍝|<-|%|\(\*|\{-|REM )\s*(\S.*)$")
# E04: a step name must be the `###` heading of at least this many lesson files. The tests lower it.
MIN_LESSONS = 10
COMMENT_PREFIXES =("#", "//", "--", ";", "%", "/*", "*", "<!--", "(*", "{-", "REM ")

CHECKS = [
    ("E01", "No string of the English locale in a Spanish file"),
    ("E02", "README links have a target and are not English artifacts"),
    ("E03", "No English PDF or EPUB tracked in the root"),
    ("E04", "Introduction step names match the lesson headings"),
    ("E05", "One form for each recurring heading of the lessons"),
    ("E06", "No banned form of edition-terms.yaml"),
    ("E07", "The subtitle of decision D7 everywhere"),
    ("E08", "The English title in the three preliminary pages and the title page marks"),
    ("E09", "No English card category outside the allowed output lines"),
    ("E10", "No English or lower-case decision label in a Mermaid edge"),
    ("E11", "English Wikipedia and MDN links say 'en inglés'"),
    ("E12", "No English thousands comma in prose"),
    ("E13", "No English comment line in example code"),
    ("E14", "Every local Markdown link has a target"),
    ("E15", "A quote of the frozen family regex-pcre2 agrees with its source"),
    ("E16", "No English question in a plain text block"),
    ("E17", "A link text that quotes a title is the exact title of its target"),
    ("E18", "The four paragraphs that point to the English original (decision D1 of plan bow-es), exact, and no Spanish pointer"),
    ("E19", "A numbered chapter reference with a link names the printed number of the linked chapter"),
    ("E20", "The index of open questions in the invitation to review equals the groups of pendientes.md"),
    ("E21", "Code-facing files: *callback* in italics, first use glossed once as (retrollamada), no other retrollamada in prose"),
]


# ---------------------------------------------------------------------------------------------- helpers

class Ctx:
    """The repository (or a fixture tree) and its derived facts."""

    def __init__(self, root, paths=None):
        self.root = os.path.abspath(root)
        self.paths = list(paths or [])
        self._cache = {}
        self.pathmap = {}
        pm = self.path("translation/path-map.yaml")
        if os.path.isfile(pm):
            with open(pm, encoding="utf-8") as fh:
                self.pathmap = (yaml.safe_load(fh) or {}).get("paths", {})

    def path(self, rel):
        return os.path.join(self.root, rel)

    def exists(self, rel):
        return os.path.exists(self.path(rel))

    def read(self, rel):
        if rel not in self._cache:
            with open(self.path(rel), encoding="utf-8", errors="replace") as fh:
                self._cache[rel] = fh.read()
        return self._cache[rel]

    def yaml(self, rel):
        with open(self.path(rel), encoding="utf-8") as fh:
            return yaml.safe_load(fh) or {}

    def es(self, en_path):
        """The Spanish path of an English path (through translation/path-map.yaml)."""
        return self.pathmap.get(en_path, en_path)

    def es_dir(self, en_dir):
        """The Spanish directory of an English directory (found through the mapped files under it)."""
        prefix = en_dir + "/"
        for en, es in sorted(self.pathmap.items()):
            if en.startswith(prefix):
                rel = en[len(prefix):]
                if es.endswith("/" + rel):
                    return es[: -len(rel) - 1]
        return en_dir

    def md_files(self, rel_dir, recursive=False):
        base = self.path(rel_dir)
        out = []
        if not os.path.isdir(base):
            return out
        if recursive:
            for dirpath, dirnames, filenames in os.walk(base):
                dirnames.sort()
                for name in sorted(filenames):
                    if name.endswith(".md"):
                        out.append(os.path.relpath(os.path.join(dirpath, name), self.root))
        else:
            for name in sorted(os.listdir(base)):
                if name.endswith(".md") and os.path.isfile(os.path.join(base, name)):
                    out.append(os.path.join(rel_dir, name) if rel_dir != "." else name)
        return out

    def corpus(self):
        """The Spanish corpus of the checks (sorted, no duplicates)."""
        files = []
        for en in ("README.md", "CHALLENGE.md", "CONTRIBUTING.md", "SANDBOX-SETUP.md"):
            rel = self.es(en)
            if os.path.isfile(self.path(rel)):
                files.append(rel)
        files += [f for f in self.md_files("docs") if f != "docs/prit.md"]
        src = self.path("src")
        if os.path.isdir(src):
            for name in sorted(os.listdir(src)):
                rel = os.path.join("src", name, "README.md")
                if os.path.isfile(self.path(rel)):
                    files.append(rel)
        files += self.md_files("lessons")
        for en_dir in ("lessons/cs", "lessons/languages", "lessons/study-guides", "lessons/cs-source",
                       "lessons/curriculum"):
            files += self.md_files(self.es_dir(en_dir), recursive=True)
        seen, out = set(), []
        for f in files:
            if f not in seen and self.in_paths(f):
                seen.add(f)
                out.append(f)
        return sorted(out)

    def in_paths(self, rel):
        """True if no --paths limit is set, or the file matches a given file, folder or pattern."""
        if not self.paths:
            return True
        parts = rel.split("/")
        for pat in self.paths:
            pat = pat.strip("/") if pat != "/" else pat
            pparts = pat.split("/")
            if len(pparts) > len(parts):
                continue
            # A pattern that is shorter than the path names a folder. An equal length names a file.
            if all(fnmatch.fnmatchcase(a, b) for a, b in zip(parts, pparts)):
                return True
        return False

    def tracked(self):
        listing = self.path("tracked-files.txt")
        if os.path.isfile(listing):
            with open(listing, encoding="utf-8") as fh:
                return [ln.strip() for ln in fh if ln.strip()]
        res = subprocess.run(["git", "-C", self.root, "ls-files"], capture_output=True, text=True, check=False)
        return [ln for ln in res.stdout.splitlines() if ln]


FENCE = re.compile(r"^\s*(`{3,}|~{3,})\s*(.*)$")
CODE_SPAN = re.compile(r"(`+)(.+?)\1")
LINK_TARGET = re.compile(r"\]\([^)]*\)")


def scan(text):
    """Split a Markdown text. Return (prose, blocks).

    prose  = list of (lineno, line) outside fences. Inline code spans are blanked.
    blocks = list of (info, [(lineno, line), ...]) for each fenced block.
    """
    prose, blocks = [], []
    fence, info, cur = None, "", []
    for n, line in enumerate(text.splitlines(), 1):
        m = FENCE.match(line)
        if fence is None:
            if m:
                fence, info, cur = m.group(1), m.group(2).strip(), []
                continue
            prose.append((n, CODE_SPAN.sub(lambda mm: " " * len(mm.group(0)), line)))
        else:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
                blocks.append((info, cur))
                fence = None
                continue
            cur.append((n, line))
    if fence is not None:
        blocks.append((info, cur))
    return prose, blocks


def needle(text):
    """A regex for a literal text. A word edge gets a lookaround, so 'metas' does not match 'programetas'."""
    pat = re.escape(text)
    if re.match(r"\w", text[0]):
        pat = r"(?<!\w)" + pat
    if re.match(r"\w", text[-1]):
        pat += r"(?!\w)"
    return re.compile(pat)


def fail(out, cid, path, line, msg):
    out.append((cid, path, line, msg))


# ---------------------------------------------------------------------------------------------- checks

def _locale_needles(ctx):
    """Strings of en.yaml that generate headings and lead-ins, found in no Spanish file."""
    en = ctx.yaml("lessons/book/locale/en.yaml")
    es = ctx.yaml("lessons/book/locale/es.yaml")
    sources = []
    cs = en.get("cs", {})
    for key, val in cs.items():
        if key in ("banner", "stale_phrases", "relation", "assurance", "teaches_prefix"):
            continue
        sources.append((("cs", key), val))
    for key, val in en.get("diagrams", {}).items():
        sources.append((("diagrams", key), val))
    sg = en.get("study_guides", {})
    for key in ("sections", "lead_in_five", "lead_in_four", "challenge_heading"):
        if key in sg:
            sources.append((("study_guides", key), sg[key]))

    def values(val):
        if isinstance(val, str):
            yield val
        elif isinstance(val, list):
            for v in val:
                yield from values(v)
        elif isinstance(val, dict):
            for v in val.values():
                yield from values(v)

    def lookup(tree, key):
        node = tree
        for part in key:
            node = node.get(part, {}) if isinstance(node, dict) else {}
        return node

    found = {}
    for key, val in sources:
        es_values = set(values(lookup(es, key)))
        for text in values(val):
            if text in es_values:
                continue
            for piece in re.split(r"\{[^}]*\}", text):
                piece = piece.strip(" []()*`#.:;,\"'")
                words = piece.split()
                if len(words) < 2 or len(piece) < 12:
                    continue
                found[piece] = key
                if len(words) >= 5:
                    found[" ".join(words[:3])] = key
    return found


def check_e01(ctx, out):
    needles = _locale_needles(ctx)
    path = "translation/fence-comments.json"
    listed_fence_comments = sorted(json.loads(ctx.read(path))) if ctx.exists(path) else []
    for rel in ctx.corpus():
        # Prose only. A code span or a fenced block quotes literal text (a template of a README, a worksheet),
        # and the translation lints (I13) require that text to equal the English source.
        prose, blocks = scan(ctx.read(rel))
        for n, line in prose:
            for text in sorted(needles):
                if text in line:
                    fail(out, "E01", rel, n, "English locale string: %r (key %s)" % (text, ".".join(needles[text])))
                    break
        # Step k05, item 5: the comments that translation/fence-comments.json lists must be Spanish in a fenced block.
        for _info, body in blocks:
            for n, line in body:
                for text in listed_fence_comments:
                    if text in line:
                        fail(out, "E01", rel, n, "English fence comment: %r" % text)
                        break


def _md_links(prose):
    for n, line in prose:
        for m in re.finditer(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", line):
            yield n, m.group(1)


def _local_target(target):
    if not target or target.startswith("#") or "{" in target or "<" in target:
        return None
    if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target) or target.startswith("//"):
        return None
    return unquote(re.split(r"[#?]", target, maxsplit=1)[0])


def _link_exists(ctx, rel, target):
    local = _local_target(target)
    if not local:
        return True
    if local.startswith("/"):
        full = ctx.path(local.lstrip("/"))
    else:
        full = os.path.normpath(os.path.join(ctx.path(os.path.dirname(rel)), local))
    return os.path.exists(full)


def check_e02(ctx, out):
    for rel in ("README.md", "lessons/README.md"):
        if not ctx.exists(rel):
            continue
        prose, _ = scan(ctx.read(rel))
        for n, target in _md_links(prose):
            local = _local_target(target)
            if not local:
                continue
            if ENGLISH_ARTIFACT.search(local):
                fail(out, "E02", rel, n, "link to an English artifact: %s" % target)
            elif not _link_exists(ctx, rel, target):
                fail(out, "E02", rel, n, "link has no target file: %s" % target)


def check_e03(ctx, out):
    pat = re.compile(r"^(learn-programming-the-weird-way[^/]*\.(pdf|epub)|curriculum\.(pdf|epub))$")
    for f in ctx.tracked():
        if "/" not in f and pat.match(f):
            fail(out, "E03", f, 0, "English artifact tracked in the root")


def check_e04(ctx, out):
    intro = ctx.es("lessons/intro.md")
    if not ctx.exists(intro):
        fail(out, "E04", intro, 0, "introduction not found")
        return
    lang_dir = ctx.es_dir("lessons/languages")
    heads = Counter()
    for rel in ctx.md_files(lang_dir):
        seen = set()
        prose, _ = scan(ctx.read(rel))
        for _, line in prose:
            m = re.match(r"^###\s+(.+?)\s*#*\s*$", line)
            if m:
                seen.add(m.group(1))
        heads.update(seen)
    text = ctx.read(intro)
    prose, _ = scan(text)
    for n, line in prose:
        m = re.match(r"^\|\s*\d+\.\s*\*\*(.+?)\*\*", line)
        if m and heads[m.group(1)] < MIN_LESSONS:
            fail(out, "E04", intro, n, "step name %r is the heading of %d lesson files (need %d)"
                 % (m.group(1), heads[m.group(1)], MIN_LESSONS))
    want = ctx.yaml("lessons/book/locale/es.yaml").get("cs", {}).get("program_flow_heading", "")
    for n, line in enumerate(text.splitlines(), 1):
        for m in re.finditer(r"\*\*(Cómo [^*]*? cada programa)\*\*", line):
            if m.group(1) != want:
                fail(out, "E04", intro, n, "heading %r differs from program_flow_heading %r" % (m.group(1), want))


FAMILIES = [
    ("quirks", re.compile(r"^(Rarezas|Peculiaridades|Particularidades|Quirks)$")),
    ("behind this page", re.compile(r"(detrás de esta página|behind this page)$")),
    ("each program", re.compile(r"(cada programa$|^How each program runs$)")),
]


def check_e05(ctx, out):
    found = {name: [] for name, _ in FAMILIES}
    for rel in ctx.md_files(ctx.es_dir("lessons/languages")):
        prose, _ = scan(ctx.read(rel))
        for n, line in prose:
            m = re.match(r"^##\s+(.+?)\s*#*\s*$", line)
            if not m:
                continue
            for name, pat in FAMILIES:
                if pat.search(m.group(1)):
                    found[name].append((m.group(1), rel, n))
    for name, items in found.items():
        forms = Counter(h for h, _, _ in items)
        if len(forms) < 2:
            continue
        main = sorted(forms.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
        for h, rel, n in items:
            if h != main:
                fail(out, "E05", rel, n, "family %r: heading %r (the common form is %r)" % (name, h, main))


def check_e06(ctx, out):
    terms = ctx.yaml("translation/edition-terms.yaml").get("entries", [])
    for rel in ctx.corpus():
        prose, _ = scan(ctx.read(rel))
        for n, line in prose:
            is_heading = bool(re.match(r"^#{1,6}\s", line))
            for ent in terms:
                scope = ent.get("scope", "prose")
                if scope == "heading" and not is_heading:
                    continue
                if needle(ent["banned"]).search(line):
                    fail(out, "E06", rel, n, "banned form %r (use %r; %s)" % (ent["banned"], ent["use"], ent.get("finding", "")))


def _normal(text):
    text = re.sub(r"<br\s*/?>", " ", text)
    return re.sub(r"\s+", " ", text)


def check_e07(ctx, out):
    dec = ctx.read(DECISIONS_FILE)
    m = re.search(r"^d07-subtitle:\s*(.+?)\s*$", dec, re.M)
    if not m:
        fail(out, "E07", DECISIONS_FILE, 0, "line d07-subtitle not found")
        return
    subtitle = m.group(1)
    for rel in ("lessons/preliminares.md", "lessons/book/metadata.yaml", "README.md", "lessons/README.md"):
        if not ctx.exists(rel):
            fail(out, "E07", rel, 0, "file not found")
            continue
        text = ctx.read(rel)
        if subtitle not in _normal(text):
            fail(out, "E07", rel, 0, "the subtitle of decision D7 is missing")
        for n, line in enumerate(text.splitlines(), 1):
            if BAD_SUBTITLE.search(line):
                fail(out, "E07", rel, n, "wrong subtitle form: %s" % BAD_SUBTITLE.search(line).group(0))


def check_e08(ctx, out):
    pages = [ctx.es(p) for p in ("lessons/front-matter.md", "lessons/study-guides/front-matter.md",
                                 "lessons/curriculum/front-matter.md")]
    for rel in pages:
        if not ctx.exists(rel):
            fail(out, "E08", rel, 0, "file not found")
        elif ENGLISH_TITLE not in ctx.read(rel):
            fail(out, "E08", rel, 0, "the English title %r is missing" % ENGLISH_TITLE)
    book = pages[0]
    if ctx.exists(book):
        m = re.search(r'<h1 class="book-title">(.*?)</h1>', ctx.read(book), re.S)
        if not m:
            fail(out, "E08", book, 0, "book title not found")
        else:
            title = re.sub(r"<[^>]+>", "", m.group(1))
            if "¡" not in title or "!" not in title:
                fail(out, "E08", book, 0, "the book title lacks the marks ¡ and !: %r" % title.strip())


def _category_allow(ctx):
    allowed = set()
    if ctx.exists(CATEGORY_ALLOW_FILE):
        for ln in ctx.read(CATEGORY_ALLOW_FILE).splitlines():
            if ln.strip() and not ln.startswith("#"):
                allowed.add(ln.rstrip("\n"))
    return allowed


def check_e09(ctx, out):
    allowed = _category_allow(ctx)
    pat = re.compile(r"(?<!\w)(%s)(?!\w)" % "|".join(CATEGORY_WORDS))
    for rel in ctx.corpus():
        text = ctx.read(rel)
        prose, blocks = scan(text)
        raw = text.splitlines()
        lines = [(n, LINK_TARGET.sub("](...)", ln)) for n, ln in prose]
        if rel.startswith("lessons/"):
            for _, body in blocks:
                lines += body
            # Step c23 (finding F5): scan() blanks the inline code spans of a prose line, and a span is where a
            # sentence quotes what the program reads or prints (`1s/^/Meetings /`). In a lesson file the span text is
            # checked too. A line stays allowed when its blanked form or its full form is on the allow list.
            lines += [(n, LINK_TARGET.sub("](...)", raw[n - 1])) for n, _ in prose if "`" in raw[n - 1]]
        blanked = dict(lines[:len(prose)])
        for n, line in sorted(set(lines)):
            words = pat.findall(line)                  # every English category word of the line, not only the first
            if not words or "%s:%s" % (rel, line.strip()) in allowed:
                continue
            # Step k05, item 8: the blanked form frees the line only when the code spans add no category word.
            blank = blanked.get(n, line)
            if "%s:%s" % (rel, blank.strip()) in allowed and sorted(pat.findall(blank)) == sorted(words):
                continue
            fail(out, "E09", rel, n, "English card category %s" % ", ".join(repr(w) for w in words))


def _mermaid_labels(line):
    if not re.search(r"-->|---|==>|-\.->", line):
        return
    for m in re.finditer(r"\|\s*\"?([^|\"]*?)\"?\s*\|", line):
        yield m.group(1)
    for m in re.finditer(r"--\s+\"?([^\">|]+?)\"?\s+-->", line):
        yield m.group(1)


def check_e10(ctx, out):
    for rel in ctx.corpus():
        _, blocks = scan(ctx.read(rel))
        for info, body in blocks:
            if info.split()[:1] != ["mermaid"]:
                continue
            for n, line in body:
                for label in _mermaid_labels(line):
                    if label.strip() in DECISION_LABELS:
                        if any(rel.endswith(suffix) and label.strip() == lab for (suffix, lab) in E10_LITERAL_ALLOW):
                            continue
                        fail(out, "E10", rel, n, "decision label %r (use Sí or No)" % label.strip())


HOSTS = re.compile(r"https?://(?:en\.wikipedia\.org|developer\.mozilla\.org/en-US)[^\s)>\]]*")


def check_e11(ctx, out):
    for rel in ctx.corpus():
        prose, _ = scan(ctx.read(rel))
        for n, line in prose:
            for m in HOSTS.finditer(line):
                rest = line[m.end():]
                nxt = re.search(r"\[", rest)
                if nxt:
                    rest = rest[: nxt.start()]
                if "en inglés" not in rest:
                    fail(out, "E11", rel, n, "link to an English page without 'en inglés': %s" % m.group(0))


def check_e12(ctx, out):
    pat = re.compile(r"(?<![\d,.])\d{1,3},\d{3}(?!\d)")
    for rel in ctx.corpus():
        prose, _ = scan(ctx.read(rel))
        for n, line in prose:
            m = pat.search(LINK_TARGET.sub("](...)", line))
            if m:
                fail(out, "E12", rel, n, "English thousands comma: %s" % m.group(0))


def _listed_output(ctx, s):
    """True when the comment-marker line `s` of a text block is a listed comment of fence-comments.json."""
    path = "translation/fence-comments.json"
    if not ctx.exists(path):
        return False
    listed = json.loads(ctx.read(path))
    return any(text in s for pair in listed.items() for text in pair)


def check_e13(ctx, out):
    files = ctx.md_files("lessons") + ctx.md_files(ctx.es_dir("lessons/languages")) \
        + ctx.md_files(ctx.es_dir("lessons/cs-source"), recursive=True) \
        + ctx.md_files(ctx.es_dir("lessons/study-guides"), recursive=True)
    for rel in sorted(set(files)):
        _, blocks = scan(ctx.read(rel))
        for info, body in blocks:
            # A `mermaid` block holds labels, not code comments.
            kind = info.split()[:1]
            if kind == ["mermaid"]:
                continue
            # A `text` block (or a block without a language) holds program output and the `<- ...` notes of the book.
            # A `<- ...` note at the end of a line is always checked (step c23, F8). A line that starts with a comment
            # marker is checked too (step k05, item 4), unless it is listed as program output: E13_ALLOW or the
            # comments of translation/fence-comments.json.
            output = kind in ([], ["text"])
            for n, line in body:
                s = line.strip()
                if output:
                    m = E13_NOTE.search(s)
                    comment = m.group(1) if m else ""
                    if not comment and s.startswith(COMMENT_PREFIXES) and not _listed_output(ctx, s):
                        comment = s
                elif s.startswith(COMMENT_PREFIXES):
                    comment = s
                else:
                    # step c23: a comment that follows code on the same line counts too
                    m = E13_TRAILING.search(s)
                    if not m:
                        continue
                    comment = m.group(1)
                words = [w for w in re.findall(r"[A-Za-z']+", comment.lower()) if w in E13_WORDS]
                if len(words) >= 2 and "%s:%s" % (rel, s) not in E13_ALLOW:
                    fail(out, "E13", rel, n, "English comment line: %s" % s[:70])


def check_e14(ctx, out):
    for rel in ctx.corpus():
        # lessons/cs-source is the generator source. Its links are written for the generated
        # pages (lessons/informatica and lessons/guias-de-estudio), so they do not resolve here.
        # The check covers the generated pages instead.
        if rel.startswith("lessons/cs-source/"):
            continue
        prose, _ = scan(ctx.read(rel))
        for n, target in _md_links(prose):
            if not _link_exists(ctx, rel, target):
                fail(out, "E14", rel, n, "link has no target file: %s" % target)


PCRE2_SOURCE = "src/regex-pcre2/timecards.c"
SPANISH_TAPE = "ReunionesProgramaciónDepuraciónAprendizajeReuniones"       # the tape of pcre2grep, a localized family
CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)")


def check_e15(ctx, out):
    """Step v02 (cold read CR-02, CR-03): a line that quotes the frozen family regex-pcre2 agrees with its source.
    A pattern with a callout is a part of the C source. The Spanish tape of pcre2grep is not the subject of PCRE2."""
    if not ctx.exists(PCRE2_SOURCE):
        return
    source = ctx.read(PCRE2_SOURCE).replace('\\"', '"')
    joined = re.sub(r'"\s*\n\s*"', "", source)
    for rel in ctx.corpus():
        if rel.startswith("lessons/cs-source/"):
            continue
        for n, line in enumerate(ctx.read(rel).splitlines(), 1):
            for m in CODE_SPAN.finditer(line):
                span = m.group(2)
                if '(?C"' in span and span not in source and span not in joined:
                    fail(out, "E15", rel, n, "pattern with a callout is not in %s: %s" % (PCRE2_SOURCE, span[:60]))
            if SPANISH_TAPE in line:
                for sentence in re.split(r"(?<=[.;:])\s", line):
                    if SPANISH_TAPE in sentence and "PCRE2" in sentence:
                        fail(out, "E15", rel, n, "the Spanish tape is the tape of pcre2grep, not the subject of PCRE2")


ENGLISH_QUESTION = re.compile(r"^\s*(Where|What|Which|How|Who|When|Why|Is|Are|Does|Do|Can|Should) [^¿]*\?\s*$")


def check_e16(ctx, out):
    """Step v02 (second page check, N1): a line of a plain text block that is an English question. The worksheet of the
    study guides printed seven of them. The text of a block that the book wrote is Spanish (translation/fence-comments.json)."""
    for rel in ctx.corpus():
        _, blocks = scan(ctx.read(rel))
        for info, body in blocks:
            if info not in ("", "text"):
                continue
            for n, line in body:
                if ENGLISH_QUESTION.match(line):
                    fail(out, "E16", rel, n, "English question in a text block: %s" % line.strip()[:70])


TITLE_LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\s#]+\.md)\)")
TITLE_PREFIX = re.compile(r"^(?:guías? de estudio(?: de| sobre)?\s+|por\s+)", re.IGNORECASE)
TITLE_ARTICLE = re.compile(r"^(?:el|la|los|las)\s+")
TITLE_NEAR = 0.85
TITLE_AMBIGUOUS = 0.88     # a guide title this close to a chapter title must be written in full
TITLE_NEAR_LOOSE = 0.72    # step c01 (X1): "Cómo leer programas adversariales" for "Lectura de programas adversariales"


def _title_norm(text):
    """A title or a link text without marks, case, the lead "Guía de estudio de" or "Por", and a leading article."""
    low = re.sub(r"[¡!*\"“”]", "", text).strip().casefold()
    low = TITLE_PREFIX.sub("", low)
    return TITLE_ARTICLE.sub("", low)


def check_e17(ctx, out):
    """Step c24 (finding W2, CR-24): a cross-reference that quotes a title uses the exact title of its target.
    A link text that is close to the title of the target (similarity of at least 0.8) but not equal to it fails.
    A link without a fragment is checked. A text far from the title, a text that starts with a lower-case letter and a
    text of fewer than three words are descriptions and stay free."""
    titles = {}
    # Plan bow-es, step c01 (finding X1): the title of each page, to tell a guide from a chapter with a close title.
    page_titles = {}
    for rel in ctx.corpus():
        if rel.startswith("lessons/cs-source/") or not rel.endswith(".md"):
            continue
        for body in ctx.read(rel).splitlines():
            if body.startswith("# "):
                page_titles[rel] = body[2:].strip()
                break
    for rel in ctx.corpus():
        if rel.startswith("lessons/cs-source/"):
            continue
        prose, _ = scan(ctx.read(rel))
        for n, line in prose:
            for m in TITLE_LINK.finditer(line):
                text, target = m.group(1).strip(), m.group(2)
                local = _local_target(target)
                if not local:
                    continue
                if local.startswith("/"):
                    full = local.lstrip("/")
                else:
                    full = os.path.normpath(os.path.join(os.path.dirname(rel), local))
                if full not in titles:
                    titles[full] = None
                    if ctx.exists(full):
                        for body in ctx.read(full).splitlines():
                            if body.startswith("# "):
                                titles[full] = body[2:].strip()
                                break
                title = titles[full]
                if not title:
                    continue
                # A text that starts with a lower-case letter, or has fewer than three words, is a description.
                if not text[:1].isupper() or len(text.split()) < 3:
                    continue
                low, form = _title_norm(text), _title_norm(title)
                if low == form:
                    # Same words as the title. A guide whose short title is also close to the title of a chapter
                    # must be named with its full title ("Guía de estudio de ..."), so that the reader knows which one it is.
                    # A table row (the index of the guides) lists guides only, so the short title is clear there.
                    if title.casefold().startswith("guía de estudio") and text.strip().casefold() != title.casefold() \
                            and not line.lstrip().startswith("|"):
                        for other, other_title in page_titles.items():
                            if other == full or other_title.casefold().startswith("guía de estudio"):
                                continue
                            if difflib.SequenceMatcher(None, low, _title_norm(other_title)).ratio() >= TITLE_AMBIGUOUS \
                                    and low != _title_norm(other_title):
                                fail(out, "E17", rel, n, "guide named with a short title that is close to the title of a chapter: "
                                     "[%s] -> %s (write the full title: %s)" % (text, target, title))
                                break
                    continue
                if form.startswith((low + ":", low + ",")) or (form.startswith(low + " ") and not form[len(low):].lstrip().startswith("(")):
                    fail(out, "E17", rel, n, "link text is only the start of the title of its target: [%s] -> %s (title: %s)"
                         % (text, target, title))
                elif difflib.SequenceMatcher(None, low, form).ratio() >= TITLE_NEAR_LOOSE:
                    fail(out, "E17", rel, n, "link text is not the title of its target: [%s] -> %s (title: %s)"
                         % (text, target, title))


# E18 (plan bow-es, step u01). Decision D1 of plans/bow-es/records/d01-decisions.md: the edition prints one paragraph in
# English near the front of the README and of each document. These are the four texts, copied from the decision (the
# `d01-...` lines). They are the only English paragraphs that the edition prints on purpose, and this check allows them
# by their exact text. The Spanish paragraph of the English source (the one that asks "¿Prefieres leer en español?")
# is never printed.
POINTER_SPANISH = "¿Prefieres leer en español?"
POINTER_MARK = "Prefer to read in English?"
_LEARN = "https://github.com/dullroar/learn-programming-the-weird-way"
POINTERS = {       # English path of the file -> (decision line, the paragraph as the decision gives it)
    "README.md": ("d01-readme", "**Prefer to read in English?** This is the Spanish edition of *Learn Programming the Weird Way!* "
                                "The original English project starts at its [README](%s#readme)." % _LEARN),
    "lessons/front-matter.md": ("d01-book", "**Prefer to read in English?** This book is the Spanish edition of "
                                            "[*Learn Programming the Weird Way!*](%s/blob/HEAD/learn-programming-the-weird-way.pdf)" % _LEARN),
    "lessons/study-guides/front-matter.md": ("d01-guides", "**Prefer to read in English?** These study guides are the Spanish edition of the "
                                                           "[*Learn Programming the Weird Way!* study guides](%s/blob/HEAD/learn-programming-the-weird-way-study-guides.pdf)" % _LEARN),
    "lessons/curriculum/front-matter.md": ("d01-course", "**Prefer to read in English?** This course document is the Spanish edition of the "
                                                         "[*Learn Programming the Weird Way!* curriculum](%s/blob/HEAD/curriculum.pdf)" % _LEARN),
}


def _pointer_html(markdown):
    """The HTML of a front-matter pointer paragraph: the decision text as one section of the title-page files."""
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", markdown)
    text = re.sub(r"\[((?:[^\[\]]|\*[^*]+\*)+)\]\(([^)]+)\)", lambda m: '<a href="%s">%s</a>' % (m.group(2), re.sub(r"\*([^*]+)\*", r"<em>\1</em>", m.group(1))), text)
    text = re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])", r"<em>\1</em>", text)
    return '<section class="otheredition" lang="en">\n<p>%s</p>\n</section>' % text


def check_e18(ctx, out):
    homes = {ctx.es(en): en for en in POINTERS}
    for rel in ctx.corpus():                       # the Spanish paragraph is nowhere, the English one only in its four files
        text = ctx.read(rel)
        for n, line in enumerate(text.splitlines(), 1):
            if POINTER_SPANISH in line:
                fail(out, "E18", rel, n, "the Spanish pointer paragraph of the English source must not be printed")
            if POINTER_MARK in line and rel not in homes:
                fail(out, "E18", rel, n, "the English pointer paragraph belongs to the four places of decision D1 only")
    for en, (name, markdown) in POINTERS.items():
        rel = ctx.es(en)
        if not ctx.exists(rel):
            fail(out, "E18", rel, 0, "file not found")
            continue
        text = ctx.read(rel)
        if text.count(POINTER_MARK) != 1:
            fail(out, "E18", rel, 0, "%s: the pointer paragraph must occur once (found %d)" % (name, text.count(POINTER_MARK)))
            continue
        if en == "README.md":
            lines = text.split("\n")
            at = [i for i, ln in enumerate(lines) if ln == markdown]
            if not at:
                fail(out, "E18", rel, 0, "%s: no line has the exact text of the decision" % name)
                continue
            before = [ln for ln in lines[:at[0]] if ln.strip()]
            if not before or not before[-1].startswith("<!--") or not before[-2].startswith("> **"):
                fail(out, "E18", rel, at[0] + 1, "%s: the paragraph must follow the line with the count of challenges and its comment" % name)
            elif lines[at[0] - 1].strip() or (at[0] + 1 < len(lines) and lines[at[0] + 1].strip()):
                fail(out, "E18", rel, at[0] + 1, "%s: the paragraph must stand alone, with an empty line before and after it" % name)
        else:
            html = _pointer_html(markdown)
            sections = re.findall(r'<section class="otheredition"[^>]*>.*?</section>', text, re.S)
            if [re.sub(r"[ \t]+\n", "\n", x) for x in sections] != [html]:
                fail(out, "E18", rel, 0, "%s: the section of the pointer paragraph is not the exact text of the decision" % name)

# E19 (plan bow-es, step a01). The reference has an optional label ("Cap.", "capítulo", "capítulos", "Caps.") and a number.
# The number must be the printed number of the chapter that the link names. The printed numbers come from
# lessons/book/chapters.txt: the order of the chapters, without the introduction, the four maps and the back index.
E19_REFERENCE = re.compile(r"\[(?:(?:Cap\.|Caps\.|[Cc]ap[íi]tulos?|Ch|Chs|[Cc]hapters?) )?(\d+)\]\(([^)\s#]+\.md)(?:#[^)]*)?\)")
E19_UNNUMBERED = ("lessons/intro.md", "lessons/goals.md", "lessons/cs/README.md", "lessons/languages/README.md",
                  "lessons/patterns.md", "lessons/index.md")


def _printed_numbers(ctx):
    """{path of a chapter relative to the root: its printed number, or None}, or {} if the tree has no chapter list."""
    listing = "lessons/book/chapters.txt"
    if not ctx.exists(listing):
        return {}
    skip = {ctx.es(name)[len("lessons/"):] for name in E19_UNNUMBERED}
    numbers, n = {}, 0
    for line in ctx.read(listing).splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line in skip:
            numbers["lessons/" + line] = None
        else:
            n += 1
            numbers["lessons/" + line] = n
    return numbers


def check_e19(ctx, out):
    """A reference such as [Cap. 4](../informatica/01-x.md) or [4](x.md) in a table must name the number that the printed
    book shows for the linked chapter. A link to a file that is not a chapter is not checked. Code blocks are skipped."""
    numbers = _printed_numbers(ctx)
    if not numbers:
        return
    for rel in ctx.corpus():
        prose, _ = scan(ctx.read(rel))
        for n, line in prose:
            for m in E19_REFERENCE.finditer(line):
                full = os.path.normpath(os.path.join(os.path.dirname(rel), m.group(2)))
                if full not in numbers:
                    continue
                if numbers[full] != int(m.group(1)):
                    fail(out, "E19", rel, n, "chapter reference %s: %s prints as chapter %s"
                         % (m.group(0), full, numbers[full] if numbers[full] is not None else "no number"))


# Plan edition-review-followup, step 12c. The open invitation to review keeps a short index of the open questions. The
# index sits between two HTML comment markers. It has one line for each group of `review/editors/pendientes.md` that has
# questions: "- <group heading>: P<first> a P<last>". The tool does not write it. It only compares.
E20_INVITATION = "AYUDANOS-A-MEJORAR.md"
E20_QUESTIONS = "review/editors/pendientes.md"
E20_BEGIN = "<!-- INDICE-PENDIENTES:INICIO -->"
E20_END = "<!-- INDICE-PENDIENTES:FIN -->"
E20_BACKLINKS = ("README.md", "GUIA-DEL-REPO.md")


def e20_expected_index(text):
    """The index lines that the question list implies: one for each `##` heading that has `### P<n>.` questions."""
    groups, current = [], None
    for line in text.splitlines():
        if line.startswith("## "):
            current = [line[3:].strip(), []]
            groups.append(current)
        else:
            m = re.match(r"^### P(\d+)\.", line)
            if m and current is not None:
                current[1].append(int(m.group(1)))
    return ["- %s: P%02d a P%02d" % (head, min(nums), max(nums)) for head, nums in groups if nums]


def check_e20(ctx, out):
    """The index in the invitation equals the groups of pendientes.md, and the links of the invitation have targets."""
    if not ctx.exists(E20_INVITATION):
        return
    text = ctx.read(E20_INVITATION)
    lines = text.splitlines()
    if E20_BEGIN not in lines or E20_END not in lines or lines.index(E20_BEGIN) > lines.index(E20_END):
        fail(out, "E20", E20_INVITATION, 0, "the index markers %s and %s are missing or out of order" % (E20_BEGIN, E20_END))
    elif not ctx.exists(E20_QUESTIONS):
        fail(out, "E20", E20_INVITATION, 0, "the question list %s does not exist" % E20_QUESTIONS)
    else:
        start, end = lines.index(E20_BEGIN), lines.index(E20_END)
        have = [ln.strip() for ln in lines[start + 1:end] if ln.strip()]
        want = e20_expected_index(ctx.read(E20_QUESTIONS))
        for missing in [w for w in want if w not in have]:
            fail(out, "E20", E20_INVITATION, start + 1, "the index lacks the line: %s" % missing)
        for extra in [h for h in have if h not in want]:
            fail(out, "E20", E20_INVITATION, start + 1, "the index has a line that %s does not support: %s" % (E20_QUESTIONS, extra))
        if not [w for w in want if w not in have] and not [h for h in have if h not in want] and have != want:
            fail(out, "E20", E20_INVITATION, start + 1, "the index lines are not in the order of %s" % E20_QUESTIONS)
    prose, _ = scan(text)
    targets = set()
    for n, target in _md_links(prose):
        local = _local_target(target)
        if local:
            targets.add(local)
            if not _link_exists(ctx, E20_INVITATION, target):
                fail(out, "E20", E20_INVITATION, n, "link has no target file: %s" % target)
    if E20_QUESTIONS not in targets:
        fail(out, "E20", E20_INVITATION, 0, "no link to %s" % E20_QUESTIONS)
    for rel in E20_BACKLINKS:
        if ctx.exists(rel) and "(%s)" % E20_INVITATION not in ctx.read(rel):
            fail(out, "E20", rel, 0, "no link to %s" % E20_INVITATION)


# Plan native-reader-feedback, step 04a (decision D3b). In the code-facing files (the globs of the `callback` entry of
# translation/glossary.es.yaml, key `scoped_forms`) the lead term is the masculine *callback* in italics. The first use in
# a file is "*callback* (retrollamada)" or "***callback*** (retrollamada)" (a plural is allowed; the book uses the first form, because I11 counts the second as an extra bold span). After that the file does
# not use "retrollamada" in prose. A link text, a link destination, a URL, a code span, a code block and a generated
# block (it copies text of an entry README, which has its own check) are not prose.
E21_FIRST = re.compile(r"\*{1,3}callbacks?\*{1,3} \(retrollamadas?\)")
E21_CALLBACK = re.compile(r"(?<![\w`])callbacks?(?![\w`])", re.I)
E21_ITALIC = re.compile(r"(?<![*\w])(\*{1,3})(?=\S)(.+?)(?<=\S)\1(?![*\w])")      # an emphasis span: *el callback* is fine
E21_RETRO = re.compile(r"(?<!\w)retrollamadas?(?!\w)", re.I)
E21_LINK = re.compile(r"!?\[[^\]\n]*\]\([^)\n]*\)|!?\[[^\]\n]*\]\[[^\]\n]*\]|^ {0,3}\[[^\]\n]+\]:\s*\S+|<https?://[^>\s]+>|https?://[^\s)>\]]+", re.M)


def e21_globs(ctx):
    """The code-facing globs: the scoped forms of the glossary term `callback`."""
    if not ctx.exists("translation/glossary.es.yaml"):
        return []
    for term in ctx.yaml("translation/glossary.es.yaml").get("terms", []) or []:
        if isinstance(term, dict) and term.get("id") == "callback":
            return [g for _, globs in glossary_check.scoped_forms(term) for g in globs]
    return []


def _e21_prose_lines(text):
    """(line number, line) of the prose: no front matter, no code block, no code span, no link, no generated block."""
    prose, _ = scan(text)
    lines = text.splitlines()
    skip = 0
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                skip = i + 1
                break
    out, generated = [], False
    for n, line in prose:
        # A generated block copies text of an entry README, which this check reads in its own file.
        if line.lstrip().startswith("<!-- BEGIN GENERATED"):
            generated = True
        elif line.lstrip().startswith("<!-- END GENERATED"):
            generated = False
        elif n > skip and not generated:
            out.append((n, E21_LINK.sub(lambda m: " " * len(m.group(0)), line)))
    return out


def check_e21(ctx, out):
    globs = e21_globs(ctx)
    if not globs:
        return
    for rel in ctx.corpus():
        if not glossary_check.path_in_scope(rel, globs):
            continue
        seen_callback = seen_gloss = False
        for n, line in _e21_prose_lines(ctx.read(rel)):
            gloss = [m.span() for m in E21_FIRST.finditer(line)]
            italic = [m.span() for m in E21_ITALIC.finditer(line)]
            for m in E21_CALLBACK.finditer(line):
                if not any(a <= m.start() < b for a, b in italic):
                    fail(out, "E21", rel, n, "'%s' must be in italics (*callback*)" % m.group(0))
                if not seen_callback:
                    seen_callback = True
                    if not any(a <= m.start() < b for a, b in gloss):
                        fail(out, "E21", rel, n, "the first use of *callback* must carry the gloss: *callback* (retrollamada)")
            for m in E21_RETRO.finditer(line):
                if any(a <= m.start() < b for a, b in gloss):
                    if seen_gloss:
                        fail(out, "E21", rel, n, "second gloss '(retrollamada)': gloss the term once in each file")
                    seen_gloss = True
                else:
                    fail(out, "E21", rel, n, "'%s' in prose: use *callback* (the gloss '(retrollamada)' is allowed once, at first use)"
                         % m.group(0))


FUNCS = {cid: globals()["check_" + cid.lower()] for cid, _ in CHECKS}


def run_checks(root, only=None, paths=None):
    """Run the checks on a tree. Return the failures: a list of (id, path, line, message).

    paths limits the Markdown corpus to the given files, folders or patterns (relative to the root)."""
    ctx = Ctx(root, paths)
    out = []
    for cid, _ in CHECKS:
        if only is None or cid in only:
            FUNCS[cid](ctx, out)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Edition checks of plan v4-es-2.")
    ap.add_argument("--list", action="store_true", help="print the id and title of each check")
    ap.add_argument("--only", help="comma-separated check ids, for example E01,E05")
    ap.add_argument("--summary", action="store_true", help="print only the count of failures of each check")
    ap.add_argument("--paths", nargs="+", metavar="PATH",
                    help="limit the Markdown corpus to these files, folders or patterns (relative to the root)")
    ap.add_argument("--root",default=REPO, help="the tree to check (default: this repository)")
    args = ap.parse_args(argv)
    if args.list:
        for cid, title in CHECKS:
            print("%s %s" % (cid, title))
        return 0
    only = None
    if args.only:
        only = {c.strip().upper() for c in args.only.split(",") if c.strip()}
        unknown = only - {cid for cid, _ in CHECKS}
        if unknown:
            print("unknown check id: %s" % ", ".join(sorted(unknown)), file=sys.stderr)
            return 2
    failures = run_checks(args.root, only, args.paths)
    counts = Counter(cid for cid, _, _, _ in failures)
    ran = [cid for cid, _ in CHECKS if only is None or cid in only]
    if args.summary:
        for cid in ran:
            print("%s %d" % (cid, counts[cid]))
        return 1 if failures else 0
    for cid, path, line, msg in failures:
        print("%s %s:%d %s" % (cid, path, line, msg))
    for cid in ran:
        print("%s %s" % (cid, "FAIL (%d)" % counts[cid] if counts[cid] else "ok"), file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
