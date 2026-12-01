"""Metadata-driven parts of the book: entry frontmatter, concept pages, generated chapters and tables.

Everything here is a pure function of files in the repository. There are no timestamps, no network
access and no dependence on directory listing order (every list is sorted), so the same sources
always produce the same bytes.

Sources (hand-written):
  src/<entry>/README.md          YAML frontmatter: name, kind, tags, analogies, counterexamples, ... (see ENTRY_FIELDS)
  lessons/cs-source/chapters/    one intro file per chapter:        NN-slug.md  (title)
  lessons/cs-source/concepts/    one file per computer-science concept: <id>.md (title, chapter, order; optionally
                                 applies-to, applies-because, exercise: see CONCEPT_OPTIONAL)
  lessons/cs-source/roles/       one file per "what plays the loop" role: <id>.md (title, order)
  lessons/cs-source/index.md     intro of the "By computer science concept" opener
  lessons/book/link-hosts.txt    the only external hosts prose may link to

Output (generated, committed, and checked for drift by `build.py --check`):
  lessons/cs/*.md               the chapters and the opener
  <!-- BEGIN GENERATED name --> ... <!-- END GENERATED name -->   blocks inside other lessons pages

The frontmatter dialect is a strict subset of YAML so that no parser library is needed:
  key: plain text            key: "quoted text"           key: [item, item]
  # comment lines and blank lines are ignored. Anything else is an error.
"""
import json, os, posixpath, re, sys, unicodedata
from urllib.parse import urlparse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "locale"))            # never name a package `locale`: it would shadow the stdlib module
import catalog                                              # the locale catalog (needs PyYAML, like the rest of the book tooling)
import diagrams

LESSONS = os.path.dirname(HERE)
REPO = os.path.dirname(LESSONS)
SRC = os.path.join(REPO, "src")
CSSRC = os.path.join(LESSONS, "cs-source")
CAT = None      # the locale catalog of the current language; it also names this edition's files and folders (paths.*)
CSOUT = None    # lessons/<generated chapters folder>, set with the language

def P(rel):
    """This edition's path, relative to lessons/, for the English path `rel` (also relative to lessons/): plan 5.6."""
    return CAT.lessons_path(rel)

def E(rel):
    """The English path, relative to lessons/, of a path of this edition (the key of every generated file)."""
    return CAT.lessons_english(rel)

KINDS = ("idiomatic", "weird", "port")
ASSURANCE = ("guaranteed", "implementation-permitted", "accidentally-exploited")   # frontmatter values: data, never translated

# The words of the generated text come from the locale catalog (lessons/book/locale/<lang>.yaml, keys cs.*). The language is
# BOOK_LANG (default "en", as in diagrams.py); `set_language` switches it, for example in tests. A missing key fails loudly
# (catalog.MissingKeyError); there is no silent fallback to English.
#   W         key -> text (macros expanded) for every key in WORD_KEYS      ASSURANCE_LABELS  frontmatter value -> label
#   RELATION  relation kind -> word                                          STALE_PHRASES     lower-case phrases the prose lint refuses
#   BANNER    the comment on top of every generated file                     CHALLENGE_ANCHOR  slug of the intro's challenge heading
WORD_KEYS = (
    ["banner", "lead_in_in_repo", "lead_in_applies_all", "lead_in_applies_machine", "lead_in_practice", "lead_in_entries",
     "applies_all", "applies_machine", "practice_only", "users_all", "users_machine", "users_exercise", "role_empty", "concepts_of",
     "program_flow_heading", "program_flow_intro", "program_flow_of", "program_flow_from", "opener_title", "opener_chapters",
     "opener_index", "index_title", "index_intro", "index_concepts", "index_languages", "index_entries", "index_roles",
     "index_language_line", "study_guides_heading", "study_guides_intro", "study_guides_languages", "study_guides_concepts",
     "stale_phrases.1", "stale_phrases.2", "teaches_prefix", "teaches_label"]
    + ["assurance." + k for k in ("guaranteed", "implementation_permitted", "accidentally_exploited")]
    + ["relation." + k for k in ("demonstrates", "analogy", "counterexample")]
    + ["kind." + k for k in ("idiomatic", "weird", "port")]
    + ["evaluation." + k for k in ("eager", "lazy", "deferred", "rewriting", "search", "declarative")]
    + ["header." + k for k in ("language_tool", "real_machine", "state_lives_long", "lesson", "place", "entry", "name", "evaluation",
                               "languages", "kind", "plays_loop", "assurance", "pairs_with", "language", "teaches", "how_relates",
                               "machine", "state_lives", "concept", "chapter", "used_by")]
)
LANG = BANNER = CHALLENGE_ANCHOR = None
W, ASSURANCE_LABELS, RELATION, STALE_PHRASES = {}, {}, {}, ()
KIND_LABELS, EVALUATION_LABELS = {}, {}      # frontmatter value -> the word of the generated tables (step c23)


def nfc(text):
    return unicodedata.normalize("NFC", text)


def set_language(lang):
    """Load the cs.* words of `lang` into the module constants, and the diagrams.* words too. All or nothing: a missing key
    leaves the old language in place."""
    global LANG, BANNER, CHALLENGE_ANCHOR, W, ASSURANCE_LABELS, RELATION, STALE_PHRASES, CAT, CSOUT
    global KIND_LABELS, EVALUATION_LABELS
    cat = catalog.load(lang)
    cat.require(["cs." + k for k in WORD_KEYS] + ["study_guides.challenge_heading"])
    words = {k: nfc(cat.text("cs." + k)) for k in WORD_KEYS}
    anchor = slug(nfc(cat.text("study_guides.challenge_heading")))
    diagrams.set_language(lang)      # last, so that nothing above can fail after it has switched
    LANG, W, CHALLENGE_ANCHOR, CAT = lang, words, anchor, cat
    CSOUT = os.path.join(LESSONS, cat.lessons_path("cs"))
    BANNER = f"<!-- {words['banner']} -->"
    ASSURANCE_LABELS = {"guaranteed": words["assurance.guaranteed"],
                        "implementation-permitted": words["assurance.implementation_permitted"],
                        "accidentally-exploited": words["assurance.accidentally_exploited"]}
    RELATION = {k: words["relation." + k] for k in ("demonstrates", "analogy", "counterexample")}
    KIND_LABELS = {k: words["kind." + k] for k in ("idiomatic", "weird", "port")}
    EVALUATION_LABELS = {k: words["evaluation." + k] for k in EVALUATION}
    STALE_PHRASES = (words["stale_phrases.1"].lower(), words["stale_phrases.2"].lower())


def teaches_line(body):
    """The README's fixed bold lead-in line (the printed label comes from the catalog, cs.teaches_label); None if absent."""
    return re.search(r"^\*\*" + re.escape(W["teaches_label"]) + r"\*\* (.+)$", body, re.M)


def fill(key, **values):
    """The catalog text `key` with each {name} replaced by its value (one pass, so a value is never re-expanded)."""
    return re.sub(r"\{([a-z_]+)\}", lambda m: str(values[m.group(1)]), W[key])

EVALUATION = ("eager", "lazy", "deferred", "rewriting", "search", "declarative")
# field -> (type, required)   type: str | list
ENTRY_FIELDS = {
    "name": ("str", True), "teaches": ("str", True), "kind": ("str", True), "languages": ("list", True),
    "lesson": ("str", True), "loop-by": ("str", True), "evaluation": ("str", True), "assurance": ("str", True),
    "tags": ("list", True), "pairs-with": ("str", False), "machine": ("str", True), "state": ("str", True),
    # How an entry relates to a concept it does not DEMONSTRATE. `tags` = a direct demonstration. `analogies` = the entry
    # looks like the concept without being an instance of it. `counterexamples` = the entry shows what the concept is not.
    "analogies": ("list", False), "counterexamples": ("list", False),
}
RELATIONS = (("tags", "demonstrates"), ("analogies", "analogy"), ("counterexamples", "counterexample"))
CONCEPT_FIELDS = {"title": "str", "chapter": "str", "order": "str"}
# A concept that no entry demonstrates must still be grounded. Either it applies to every entry (or every entry that has a
# field) for a stated reason, or it points at an exercise. Nothing else makes a concept acceptable.
CONCEPT_OPTIONAL = {"applies-to": "str", "applies-because": "str", "exercise": "str"}
APPLIES_TO = ("all", "has:machine")
ROLE_FIELDS = {"title": "str", "order": "str"}
CHAPTER_FIELDS = {"title": "str"}

def slug(heading):
    h = re.sub(r"`", "", heading.strip().lower())
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")

set_language(os.environ.get("BOOK_LANG", "en"))

class Problems(list):
    def add(self, where, msg):
        self.append(f"{where}: {msg}")

# ---------------------------------------------------------------- frontmatter

def parse_frontmatter(text, where, problems):
    """Return (dict, body). A file without frontmatter gives ({}, text)."""
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return {}, text
    rest = text[4:] if text.endswith("\n") else text[4:] + "\n"
    end = rest.find("\n---\n") if not rest.startswith("---\n") else -1
    if rest.startswith("---\n"):          # empty block
        return {}, rest[4:]
    if end < 0:
        problems.add(where, "frontmatter starts with --- but has no closing ---")
        return {}, text
    block, body = rest[:end], rest[end + 5:]
    data = {}
    for n, line in enumerate(block.split("\n"), 2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.fullmatch(r"([a-z][a-z0-9-]*):\s*(.*?)\s*", line)
        if not m:
            problems.add(where, f"line {n}: not 'key: value' ({line[:40]!r})")
            continue
        key, raw = m.groups()
        if key in data:
            problems.add(where, f"line {n}: duplicate key {key!r}")
        if raw.startswith("["):
            if not raw.endswith("]"):
                problems.add(where, f"line {n}: list does not end with ]")
                continue
            inner = raw[1:-1].strip()
            data[key] = [i.strip() for i in inner.split(",")] if inner else []
        elif raw.startswith('"'):
            try:
                data[key] = json.loads(raw)
            except ValueError:
                problems.add(where, f"line {n}: bad quoted string")
        else:
            if " #" in raw:
                problems.add(where, f"line {n}: '#' comment after a value; quote the value or move the comment")
            data[key] = raw
    return data, body

def check_fields(data, spec, where, problems):
    for k in data:
        if k not in spec:
            problems.add(where, f"unknown frontmatter key {k!r} (allowed: {', '.join(sorted(spec))})")

# ---------------------------------------------------------------- loading

def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")

def load_entries(problems):
    entries = {}
    for d in sorted(os.listdir(SRC)):
        readme = os.path.join(SRC, d, "README.md")
        if not os.path.isfile(readme):
            continue
        where = f"src/{d}/README.md"
        text = read(readme)
        data, body = parse_frontmatter(text, where, problems)
        if not data:
            problems.add(where, "no frontmatter; add the block described in CONTRIBUTING.md")
            continue
        check_fields(data, {k: v[0] for k, v in ENTRY_FIELDS.items()}, where, problems)
        for k, (typ, req) in ENTRY_FIELDS.items():
            if k not in data:
                if req:
                    problems.add(where, f"missing required key {k!r}")
                continue
            if typ == "list" and not isinstance(data[k], list):
                problems.add(where, f"{k!r} must be a [list]")
            if typ == "str" and not isinstance(data[k], str):
                problems.add(where, f"{k!r} must be text, not a list")
        data["dir"] = d
        data["_body"] = body
        # The README contract: one `## Program Flow` section with one Mermaid diagram (see diagrams.py and CONTRIBUTING.md).
        data["_flow"], flow_problems = diagrams.program_flow(body, where)
        problems.extend(flow_problems)
        entries[d] = data
    return entries

def load_dir(sub, spec, problems, optional=()):
    out = {}
    base = os.path.join(CSSRC, sub)
    if not os.path.isdir(base):
        return out
    for fn in sorted(os.listdir(base)):
        if not fn.endswith(".md"):
            continue
        where = f"lessons/cs-source/{sub}/{fn}"
        data, body = parse_frontmatter(read(os.path.join(base, fn)), where, problems)
        check_fields(data, {**spec, **{k: "str" for k in optional}}, where, problems)
        for k in spec:
            if k not in data:
                problems.add(where, f"missing required key {k!r}")
        data["id"] = fn[:-3]
        data["body"] = body.strip("\n")
        out[data["id"]] = data
    return out

class Model:
    def __init__(self):
        self.problems = Problems()
        p = self.problems
        self.entries = load_entries(p)
        self.concepts = load_dir("concepts", CONCEPT_FIELDS, p, CONCEPT_OPTIONAL)
        self.roles = load_dir("roles", ROLE_FIELDS, p)
        self.chapters = load_dir("chapters", CHAPTER_FIELDS, p)
        opener = os.path.join(CSSRC, "index.md")      # path-ok: lessons/cs-source/index.md is not renamed (not lessons/index.md)
        self.index = parse_frontmatter(read(opener), "cs-source/index.md", p)[1].strip("\n") if os.path.isfile(opener) else ""  # path-ok
        self.hosts = self._hosts()
        self.languages = self._languages()
        for c in self.concepts.values():
            try:
                c["chapter"], c["order"] = int(c["chapter"]), int(c["order"])
            except (ValueError, KeyError):
                p.add(f"concept {c['id']}", "chapter and order must be whole numbers")
                c["chapter"], c["order"] = 0, 0
        for r in self.roles.values():
            try:
                r["order"] = int(r["order"])
            except (ValueError, KeyError):
                p.add(f"role {r['id']}", "order must be a whole number"); r["order"] = 0
        self.chapter_files = {}      # chapter number -> file name
        for cid, ch in self.chapters.items():
            m = re.fullmatch(r"(\d\d)-.+", cid)
            if not m:
                p.add(f"chapter {cid}", "file name must start with two digits, e.g. 03-control-flow.md")
                continue
            ch["number"] = int(m.group(1))
            self.chapter_files[ch["number"]] = cid + ".md"
        self._lint()
        self._lint_stale()

    def _lint_stale(self):
        """Prose that says a concept is unused must not come back: the generator now decides, from the metadata."""
        texts = [(f"concept {i}", c["body"]) for i, c in self.concepts.items()] + [(f"role {i}", r["body"]) for i, r in self.roles.items()] \
              + [(f"chapter {i}", c["body"]) for i, c in self.chapters.items()] + [("cs-source/index.md", self.index)]  # path-ok: not renamed
        for fn in sorted(os.listdir(LESSONS)):
            if fn.endswith(".md"):
                texts.append((f"lessons/{fn}", read(os.path.join(LESSONS, fn))))
        for where, text in texts:
            for ph in STALE_PHRASES:
                if ph in text.lower():
                    self.problems.add(where, f"stale wording {ph!r}: the generator says which concepts have entries, exercises or cross-cutting reasons")

    def _languages(self):
        """id -> display name, from lessons/cs-source/languages.txt (`id: Name`, optional quotes)."""
        path = os.path.join(CSSRC, "languages.txt")
        out = {}
        if not os.path.isfile(path):
            self.problems.add("lessons/cs-source/languages.txt", "missing")
            return out
        for n, line in enumerate(read(path).splitlines(), 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            m = re.fullmatch(r"([a-z][a-z0-9-]*):\s*(.+?)\s*", line)
            if not m:
                self.problems.add("lessons/cs-source/languages.txt", f"line {n}: not 'id: Name'")
                continue
            name = m.group(2)
            name = name[1:-1] if len(name) > 1 and name[0] == name[-1] == '"' else name
            # the catalog may give a display name for a language id (language_names.<id>); languages.txt is shared with English
            out[m.group(1)] = nfc(str(CAT.flat.get("language_names." + m.group(1), name)))
        return out

    def lang_names(self, e):
        return ", ".join(self.languages.get(l, l) for l in e["languages"])

    def _hosts(self):
        path = os.path.join(HERE, "link-hosts.txt")
        if not os.path.isfile(path):
            return set()
        return {l.strip() for l in read(path).splitlines() if l.strip() and not l.startswith("#")}

    def _lint(self):
        p = self.problems
        for d, e in sorted(self.entries.items()):
            w = f"src/{d}/README.md"
            teaches = e.get("teaches")
            if isinstance(teaches, str) and not teaches.startswith(W["teaches_prefix"] + " "):
                p.add(w, f"'teaches' must start with a lowercase {W['teaches_prefix']!r} clause")
            if e.get("kind") not in KINDS and "kind" in e:
                p.add(w, f"kind must be one of {KINDS}")
            if e.get("assurance") not in ASSURANCE and "assurance" in e:
                p.add(w, f"assurance must be one of {ASSURANCE}")
            if e.get("evaluation") not in EVALUATION and "evaluation" in e:
                p.add(w, f"evaluation must be one of {EVALUATION}")
            if e.get("loop-by") and e["loop-by"] not in self.roles:
                p.add(w, f"loop-by {e['loop-by']!r} is not a role in lessons/cs-source/roles/")
            for t in e.get("tags", []):
                if t not in self.concepts:
                    p.add(w, f"unknown tag {t!r}; tags are the file names in lessons/cs-source/concepts/ "
                             f"(a maintainer adds new ones)")
            if len(set(e.get("tags", []))) != len(e.get("tags", [])):
                p.add(w, "duplicate tag")
            for key in ("analogies", "counterexamples"):
                for t in e.get(key, []):
                    if t not in self.concepts:
                        p.add(w, f"unknown concept {t!r} in {key}; use the file names in lessons/cs-source/concepts/")
                    if t in e.get("tags", []):
                        p.add(w, f"{t!r} is both a tag (a demonstration) and in {key}; an entry relates to a concept one way")
                if len(set(e.get(key, []))) != len(e.get(key, [])):
                    p.add(w, f"duplicate in {key}")
            for t in set(e.get("analogies", [])) & set(e.get("counterexamples", [])):
                p.add(w, f"{t!r} is both an analogy and a counterexample")
            for l in e.get("languages", []):
                if l not in self.languages:
                    p.add(w, f"unknown language {l!r}; languages are listed in lessons/cs-source/languages.txt "
                             f"(a maintainer adds new ones)")
            if "pairs-with" in e and e["pairs-with"] not in self.entries:
                p.add(w, f"pairs-with {e['pairs-with']!r} is not an entry")
            if "lesson" in e:
                self._check_lesson(w, e["lesson"])
            m = teaches_line(e["_body"])
            if m and "teaches" in e and m.group(1).strip() != e["teaches"]:
                p.add(w, f"'teaches' differs from the README's **{W['teaches_label']}** line; make them identical")
        for cid, c in sorted(self.concepts.items()):
            w = f"concept {cid}"
            if not re.fullmatch(r"[a-z][a-z0-9-]*", cid):
                p.add(w, "id must be lowercase letters, digits and hyphens")
            if c["chapter"] not in self.chapter_files:
                p.add(w, f"chapter {c['chapter']} has no file in lessons/cs-source/chapters/")
            if c["chapter"] == 9:
                p.add(w, "chapter 9 is generated from roles; concepts belong in 1-8")
            if not c["body"].strip():
                p.add(w, "empty body")
            self._lint_links(w, c["body"])
            self._lint_grounding(cid, c)
        for rid, r in sorted(self.roles.items()):
            self._lint_links(f"role {rid}", r["body"])
        for n in range(1, 10):
            if n not in self.chapter_files:
                p.add("chapters", f"chapter {n} is missing in lessons/cs-source/chapters/")
        for cid, ch in self.chapters.items():
            self._lint_links(f"chapter {cid}", ch["body"])
        for name, o in (("concept", self.concepts), ("role", self.roles)):
            orders = {}
            for i, x in o.items():
                key = (x.get("chapter", 0), x["order"]) if name == "concept" else x["order"]
                orders.setdefault(key, []).append(i)
            for k, ids in orders.items():
                if len(ids) > 1:
                    p.add(name + "s", f"same order {k} for {', '.join(sorted(ids))}")

    def related(self, cid):
        """concept id -> [(entry dir, kind)] where kind is 'demonstrates', 'analogy' or 'counterexample'; sorted."""
        return sorted(((d, kind) for d, e in self.entries.items() for key, kind in RELATIONS if cid in e.get(key, [])),
                      key=lambda dk: (dk[0].casefold(), dk[0]))

    def applies(self, cid):
        """The entries a cross-cutting concept applies to (all of them, or those with a given field)."""
        how = self.concepts[cid].get("applies-to")
        if how == "all":
            return sorted(self.entries, key=str.casefold)
        if how and how.startswith("has:"):
            return sorted((d for d, e in self.entries.items() if how[4:] in e), key=str.casefold)
        return []

    def _lint_grounding(self, cid, c):
        """Every concept needs something real behind it: an entry (in any relation), a stated cross-cutting fact, or an exercise."""
        p, w = self.problems, f"concept {cid}"
        how = c.get("applies-to")
        if how is not None and how not in APPLIES_TO:
            p.add(w, f"applies-to must be one of {APPLIES_TO}")
        if how is not None and len(c.get("applies-because", "").split()) < 8:
            p.add(w, "applies-to needs an applies-because sentence (at least 8 words) saying why it is true of every one of those entries")
        if how is None and "applies-because" in c:
            p.add(w, "applies-because without applies-to")
        if "exercise" in c:
            ex = c["exercise"]
            if not ex.startswith("exercises.md#"):
                p.add(w, "exercise must look like exercises.md#heading-anchor")
            else:
                self._check_lesson(w, ex)
        if not self.related(cid) and how is None and "exercise" not in c:
            p.add(w, "no entry demonstrates, parallels or contradicts it, it has no applies-to, and it has no exercise: "
                     "ground it with an honest link, or write an exercise; do not invent evidence")
        if how is not None and "exercise" not in c and not self.related(cid) and not self.applies(cid):
            p.add(w, f"applies-to {how!r} matches no entry")

    def _check_lesson(self, where, lesson):
        path, _, frag = lesson.partition("#")
        full = os.path.join(LESSONS, path)
        if not os.path.isfile(full):
            self.problems.add(where, f"lesson {lesson!r}: no such file under lessons/")
        elif frag:
            heads = {slug(m.group(2)) for m in re.finditer(r"^(#{1,6}) (.+)$", read(full), re.M)}
            if frag not in heads:
                self.problems.add(where, f"lesson {lesson!r}: no heading with that anchor")

    def _lint_links(self, where, text):
        for url in urls_in(text):
            u = urlparse(url)
            if u.scheme != "https":
                self.problems.add(where, f"external link must be https: {url}")
            elif u.hostname not in self.hosts and not any("/" in h and (u.hostname + u.path).startswith(h) for h in self.hosts):
                self.problems.add(where, f"link host {u.hostname!r} is not in lessons/book/link-hosts.txt: {url}")
            elif u.hostname == "en.wikipedia.org" and not re.match(r"/wiki/[^/?#]+$", u.path):
                self.problems.add(where, f"Wikipedia links must look like https://en.wikipedia.org/wiki/Title: {url}")
            elif u.hostname == "www.rfc-editor.org" and not re.fullmatch(r"/rfc/rfc\d+", u.path):
                self.problems.add(where, f"RFC links must look like https://www.rfc-editor.org/rfc/rfc2119: {url}")

def urls_in(text):
    found = []
    for m in re.finditer(r"https?://[^\s<>\"]+", text):
        u = m.group(0)
        while u and (u[-1] in ".,;:*_" or (u[-1] == ")" and u.count(")") > u.count("("))):
            u = u[:-1]
        found.append(u)
    return found

# ---------------------------------------------------------------- generation helpers

def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")

def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
    out += ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows]
    return "\n".join(out)

class Links:
    """Relative links from a file in lessons/<where>/ (where = '' for lessons/ itself)."""
    def __init__(self, model, where):
        """`where` is the folder of the page, relative to lessons(), in the layout of this edition."""
        self.m, self.where = model, where
    def lessons(self, path):
        return posixpath.relpath(path, self.where or ".")
    def repo(self, path):
        return posixpath.relpath("../" + path, self.where or ".")
    def entry(self, d):
        return f"[`{d}`]({self.repo('src/' + d + '/README.md')})"
    def concept(self, cid, text=None):
        c = self.m.concepts[cid]
        return f"[{text or c['title']}]({self.lessons(P('cs/' + self.m.chapter_files[c['chapter']]))}#{slug(c['title'])})"
    def role(self, rid, text=None):
        r = self.m.roles[rid]
        return f"[{text or r['title']}]({self.lessons(P('cs/' + self.m.chapter_files[9]))}#{slug(r['title'])})"
    def lesson(self, lesson):
        return f"[{lesson.partition('#')[0].rsplit('/', 1)[-1][:-3]}]({self.lessons(lesson)})"

def sorted_entries(model, pred=lambda e: True):
    return sorted((e for e in model.entries.values() if pred(e)), key=lambda e: (e["name"].casefold(), e["dir"]))

def lesson_label(rel):
    """The link text of a lesson in a table. English: the file name without the suffix. Spanish edition (step c01, item X7):
    the title of the lesson, so that the column shows a title and not a file name."""
    path = rel.partition("#")[0]
    if LANG == "es":
        for line in read(os.path.join(LESSONS, path)).splitlines():
            if line.startswith("# "):
                return line[2:].strip()
    return path.rsplit("/", 1)[-1][:-3]

def tbl_machines(model, L):
    rows = [(e["name"], e["machine"], e["state"],
             f"[{lesson_label(e['lesson'])}]({L.lessons(e['lesson'])})")
            for e in sorted_entries(model, lambda e: "machine" in e)]
    return table(heads("language_tool", "real_machine", "state_lives_long", "lesson"), rows)

def heads(*keys):
    """Column headers from the catalog (cs.header.<key>)."""
    return [W["header." + k] for k in keys]

def tbl_control_state(model, L):
    rows = [(e["state"], f"{L.lesson(e['lesson'])}: {L.entry(e['dir'])}") for e in sorted_entries(model, lambda e: "state" in e)]
    return table(heads("place", "entry"), rows)

def tbl_evaluation(model, L):
    rows = [(L.entry(e["dir"]), e["name"], e["evaluation"]) for e in sorted_entries(model)]
    rows.sort(key=lambda r: (EVALUATION.index(r[2]), r[1].casefold()))
    rows = [(entry, name, EVALUATION_LABELS[value]) for entry, name, value in rows]
    return table(heads("entry", "name", "evaluation"), rows)

def tbl_glance(model, L):
    rows = []
    for e in sorted_entries(model):
        rows.append((L.entry(e["dir"]), model.lang_names(e), KIND_LABELS[e["kind"]], L.role(e["loop-by"], model.roles[e["loop-by"]]["title"]), EVALUATION_LABELS[e["evaluation"]],
                     ASSURANCE_LABELS[e["assurance"]], L.entry(e["pairs-with"]) if "pairs-with" in e else ""))
    return table(heads("entry", "languages", "kind", "plays_loop", "evaluation", "assurance", "pairs_with"), rows)

def cap(text):
    return text[:1].upper() + text[1:]

def tbl_entries_for(model, L, pred):
    rows = [(L.entry(e["dir"]), model.lang_names(e), cap(e["teaches"])) for e in sorted_entries(model, pred)]
    return table(heads("entry", "language", "teaches"), rows) if rows else ""

def heading_for(rel):
    """The text of the heading that a lessons-relative link 'file.md#anchor' points at."""
    path, _, frag = rel.partition("#")
    for m in re.finditer(r"^(#{1,6}) (.+)$", read(os.path.join(LESSONS, path)), re.M):
        if slug(m.group(2)) == frag:
            return m.group(2).strip()
    return rel

def in_this_repo(model, L, cid):
    """The 'In this repo' block of one concept: a table of entries with HOW each relates, plus any cross-cutting
    statement or exercise. A concept never says 'no entry uses this'; the linter makes sure there is always something."""
    c, parts = model.concepts[cid], []
    how = c.get("applies-to")
    if how == "all":
        parts.append(f"**{W['lead_in_applies_all']}** " + fill("applies_all", n=len(model.entries), because=c["applies-because"]))
    elif how:
        parts.append(f"**{W['lead_in_applies_machine']}** " + fill("applies_machine", n=len(model.applies(cid)), total=len(model.entries),
                                                                    link=L.lessons(P("goals.md")), because=c["applies-because"]))
    rel = model.related(cid)
    if rel:
        rows = [(L.entry(d), model.lang_names(model.entries[d]), RELATION[kind], cap(model.entries[d]["teaches"])) for d, kind in rel]
        parts.append(table(heads("entry", "language", "how_relates", "teaches"), rows))
    if "exercise" in c:
        parts.append(f"**{W['lead_in_practice']}** [{heading_for(c['exercise'])}]({L.lessons(c['exercise'])})."
                     + ("" if rel or how else W["practice_only"]))
    return f"**{W['lead_in_in_repo']}**\n\n" + "\n\n".join(parts)

def users_of(model, cid, fmt=lambda d: f"`{d}`"):
    """Short text for the indexes: who is tied to this concept, and how."""
    out = [fmt(d) + ("" if kind == "demonstrates" else f" ({RELATION[kind]})") for d, kind in model.related(cid)]
    c = model.concepts[cid]
    if c.get("applies-to") == "all":
        out.append(W["users_all"])
    elif c.get("applies-to"):
        out.append(W["users_machine"])
    if "exercise" in c:
        out.append(W["users_exercise"])
    return out

def blk_roles(model, L, expand):
    parts = []
    for rid, r in sorted(model.roles.items(), key=lambda kv: kv[1]["order"]):
        rows = [(L.entry(e["dir"]), model.lang_names(e), e.get("machine", ""), e.get("state", ""), EVALUATION_LABELS[e["evaluation"]], ASSURANCE_LABELS[e["assurance"]])
                for e in sorted_entries(model, lambda e: e["loop-by"] == rid)]
        body = expand(r["body"])
        if rows:
            body += f"\n\n**{W['lead_in_entries']}**\n\n" + table(heads("entry", "language", "machine", "state_lives", "evaluation", "assurance"), rows)
        else:
            body += f"\n\n*{W['role_empty']}*"
        parts.append(f"## {r['title']}\n\n{body}")
    return "\n\n".join(parts)

def on_page(e, lesson_file):
    """Is the lesson page of entry `e` the page a generated block names? The page in the `lesson:` front matter is written in the
    layout of this edition; the BEGIN GENERATED marker may name it by its English key or by its path here, so both go to the
    English key before they are compared."""
    return E(e["lesson"].partition("#")[0]) == E(lesson_file)

def blk_concepts_of(model, L, lesson_file):
    ids = sorted({t for e in model.entries.values() if on_page(e, lesson_file) for t in e["tags"]},
                 key=lambda t: (model.concepts[t]["chapter"], model.concepts[t]["order"]))
    if not ids:
        return ""
    return fill("concepts_of", list=", ".join(L.concept(t) for t in ids))

PLAIN_LINK = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)")

def rebase_links(text, entry_dir, L, problems):
    """The Program Flow section is written for src/<entry>/README.md. Copied into a lesson page, its relative links must point at the
    same files from there (a link to ../cobol/README.md stays a link to src/cobol/README.md)."""
    def sub(m):
        label, target = m.group(1), m.group(2)
        if re.match(r"[a-z]+:", target) or target.startswith("#"):
            return m.group(0)
        path, _, frag = target.partition("#")
        full = posixpath.normpath(posixpath.join("src", entry_dir, path))
        if not os.path.exists(os.path.join(REPO, full)):
            problems.add(f"src/{entry_dir}/README.md", f"Program Flow link to a missing file: {target}")
            return m.group(0)
        return f"[{label}]({L.repo(full)}{'#' + frag if frag else ''})"
    return PLAIN_LINK.sub(sub, text)

def blk_program_flow(model, L, lesson_file):
    """The Program Flow sections of the entries whose lesson page is `lesson_file`, copied from their READMEs. GitHub draws the
    Mermaid; the book build turns each fence into a rendered figure."""
    es = sorted_entries(model, lambda e: on_page(e, lesson_file) and e.get("_flow"))
    if not es:
        return ""
    parts = ["## " + W["program_flow_heading"], fill("program_flow_intro", link=f"{L.lessons(P('intro.md'))}#{CHALLENGE_ANCHOR}")]
    for e in es:
        source = f"{L.repo('src/' + e['dir'] + '/README.md')}#{slug(diagrams.SECTION)}"
        parts.append(f"### {fill('program_flow_of', dir=e['dir'])}\n\n{fill('program_flow_from', entry=L.entry(e['dir']), link=source)}"
                     f"\n\n{rebase_links(e['_flow'], e['dir'], L, model.problems)}")
    return "\n\n".join(parts)

TABLES = {"machines": tbl_machines, "control-state": tbl_control_state, "evaluation": tbl_evaluation, "glance": tbl_glance}

def make_expander(model, L):
    def expand(text):
        def wiki(m):
            target, _, label = m.group(1).partition("|")
            if target.startswith("entry:"):
                d = target[6:]
                if d not in model.entries:
                    model.problems.add("prose", f"[[{m.group(1)}]]: no such entry")
                    return m.group(0)
                return f"[{label}]({L.repo('src/' + d + '/README.md')})" if label else L.entry(d)
            if target.startswith("role:"):
                if target[5:] not in model.roles:
                    model.problems.add("prose", f"[[{m.group(1)}]]: no such role"); return m.group(0)
                return L.role(target[5:], label or None)
            if target not in model.concepts:
                model.problems.add("prose", f"[[{m.group(1)}]]: no such concept")
                return m.group(0)
            return L.concept(target, label or None)
        text = re.sub(r"\[\[([^\]]+)\]\]", wiki, text)
        def tbl(m):
            name = m.group(1)
            if name == "roles":
                return blk_roles(model, L, expand)
            if name not in TABLES:
                model.problems.add("prose", f"{{{{table:{name}}}}}: no such table"); return m.group(0)
            return TABLES[name](model, L)
        return re.sub(r"\{\{table:([a-z-]+)\}\}", tbl, text)
    return expand

# ---------------------------------------------------------------- generated files

def generate_cs(model):
    """-> {path relative to lessons/: text}"""
    out = {}
    L = Links(model, P("cs"))
    expand = make_expander(model, L)
    for n, fn in sorted(model.chapter_files.items()):
        ch = model.chapters[fn[:-3]]
        parts = [BANNER, f"# {ch['title']}", expand(ch["body"])]
        for cid, c in sorted(((i, c) for i, c in model.concepts.items() if c["chapter"] == n), key=lambda kv: kv[1]["order"]):
            parts.append(f"## {c['title']}\n\n{expand(c['body'])}")
            parts.append(in_this_repo(model, L, cid))
        out["cs/" + fn] = "\n\n".join(p for p in parts if p.strip()) + "\n"
    # opener: chapter list, then an A-Z index
    chapters = []
    for n, fn in sorted(model.chapter_files.items()):
        title = model.chapters[fn[:-3]]["title"]
        ids = [c["title"] for _, c in sorted(((i, c) for i, c in model.concepts.items() if c["chapter"] == n), key=lambda kv: kv[1]["order"])]
        if n == 9:
            ids = [r["title"] for r in sorted(model.roles.values(), key=lambda r: r["order"])]
        chapters.append(f"- [{title}]({posixpath.basename(P('cs/' + fn))})" + "".join(f"\n  - {item}" for item in ids))
    idx = table(heads("concept", "chapter", "used_by"), [
        (L.concept(cid), model.chapters[model.chapter_files[c["chapter"]][:-3]]["title"], ", ".join(users_of(model, cid)))
        for cid, c in sorted(model.concepts.items(), key=lambda kv: fold(kv[1]["title"]))])   # Spanish collation (CR-21)
    opener = [BANNER, "# " + W["opener_title"], expand(model.index),
              f"## {W['opener_chapters']}\n\n" + "\n".join(chapters), f"## {W['opener_index']}\n\n" + idx]
    out["cs/README.md"] = "\n\n".join(opener) + "\n"  # en-key: generated files are keyed by their English path
    return out

def orphan_report(model):
    """A deterministic report of how every concept is grounded. Returns (lines, number of concepts with nothing behind them)."""
    groups = {"demonstrated by an entry": [], "only an analogy or counterexample": [], "cross-cutting": [], "exercise only": [], "NOTHING": []}
    for cid in sorted(model.concepts):
        c, rel = model.concepts[cid], model.related(cid)
        if any(k == "demonstrates" for _, k in rel):
            groups["demonstrated by an entry"].append(f"{cid} ({sum(k == 'demonstrates' for _, k in rel)} direct)")
        elif rel:
            groups["only an analogy or counterexample"].append(f"{cid} ({', '.join(f'{d}: {k}' for d, k in rel)})")
        elif c.get("applies-to"):
            groups["cross-cutting"].append(f"{cid} ({c['applies-to']}: {len(model.applies(cid))} entries)")
        elif "exercise" in c:
            groups["exercise only"].append(f"{cid} ({c['exercise']})")
        else:
            groups["NOTHING"].append(cid)
    lines = []
    for name, ids in groups.items():
        lines.append(f"{name}: {len(ids)}")
        lines += [f"  {i}" for i in ids] if name != "demonstrated by an entry" else []
    return lines, len(groups["NOTHING"])

def fold(text):
    """Sort key: case and accents ignored (á sorts with a), but ñ sorts after n and before o, as in the Spanish alphabet.
    For plain ASCII this is exactly str.casefold."""
    t = nfc(text).casefold().replace("ñ", "n￿")
    return "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c))

def letter(text):
    for ch in nfc(text):
        if ch.isalnum():
            if not ch.isalpha():
                return "0-9"
            return "Ñ" if ch in "ñÑ" else unicodedata.normalize("NFD", ch)[0].upper()
    return "#"

SPANISH_ARTICLE = re.compile(r"(?:el|la|los|las|un|una|unos|unas)\s+(?=\S)", re.I)

def filing_key(key):
    """The key an index entry is filed under. In Spanish an entry that starts with an article is filed under its noun
    ("El contador de programa" goes under C). English keys are unchanged. The printed link text is not changed."""
    if LANG == "es":
        return SPANISH_ARTICLE.sub("", key, count=1) if SPANISH_ARTICLE.match(key) else key
    return key

def lettered(items):
    """items: [(sort key, markdown line)] -> markdown with a bold letter heading before each group."""
    out, cur = [], None
    items = [(filing_key(k), line) for k, line in items]
    for key, line in sorted(items, key=lambda kv: (fold(kv[0]), kv[0])):
        l = letter(key)
        if l != cur:
            out += ["", f"**{l}**", ""]
            cur = l
        out.append(line)
    return "\n".join(out).strip("\n")

def lesson_title(rel):
    for line in read(os.path.join(LESSONS, rel)).splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return rel

def study_guides_section():
    """The "Study guides" section of the index: one link per guide, read from lessons/study-guides/chapters.txt (the guides are hand-written;
    only this list is generated). Returns "" when the study guides do not exist, so the book builds without them."""
    guides = P("study-guides")
    manifest = os.path.join(LESSONS, guides, "chapters.txt")
    if not os.path.isfile(manifest):
        return ""
    paths = [l.strip() for l in read(manifest).splitlines() if l.strip() and not l.startswith("#") and l.strip() != "README.md"]
    def entry(rel):
        title = lesson_title(f"{guides}/{rel}")
        return f"- [{title}]({guides}/{rel})"
    sub = lambda name: posixpath.relpath(P("study-guides/" + name), guides) + "/"      # the folder, as chapters.txt spells it
    langs = [entry(r) for r in paths if r.startswith(sub("languages"))]
    concepts = [entry(r) for r in paths if r.startswith(sub("concepts"))]
    return "\n\n".join(["## " + W["study_guides_heading"], W["study_guides_intro"],
                         f"**{W['study_guides_languages']}**\n\n" + "\n".join(langs), f"**{W['study_guides_concepts']}**\n\n" + "\n".join(concepts)])

def generate_index(model):
    L = Links(model, "")
    dirs = lambda ids: ", ".join(L.entry(d) for d in sorted(ids, key=str.casefold))
    concepts = [(c["title"], f"- {L.concept(cid)}: " + ", ".join(users_of(model, cid, L.entry)))
                for cid, c in model.concepts.items()]
    langs = []
    for lid, name in model.languages.items():
        es = [d for d, e in model.entries.items() if lid in e["languages"]]
        if not es:
            continue
        pages = sorted({model.entries[d]["lesson"].partition("#")[0] for d in es})
        langs.append((name, fill("index_language_line", name=name, entries=dirs(es),
                                 pages=", ".join(f"[{lesson_title(p)}]({p})" for p in pages))))
    entries = [(d, f"- {L.entry(d)}: {model.lang_names(e)}; {KIND_LABELS[e['kind']]}; "
                   + L.role(e["loop-by"], model.roles[e["loop-by"]]["title"]))
               for d, e in model.entries.items()]
    roles = [(r["title"], f"- {L.role(rid)}: " + dirs(d for d, e in model.entries.items() if e["loop-by"] == rid))
             for rid, r in model.roles.items()]
    wrap = lambda body: '<div class="book-index">\n\n' + body + "\n\n</div>"
    parts = [BANNER, "# " + W["index_title"], W["index_intro"],
             "## " + W["index_concepts"], wrap(lettered(concepts)),
             "## " + W["index_languages"], wrap(lettered(langs)),
             "## " + W["index_entries"], wrap(lettered(entries)),
             "## " + W["index_roles"], wrap(lettered(roles))]
    guides = study_guides_section()
    if guides:
        parts.append(guides)
    return "\n\n".join(parts) + "\n"

MARK = re.compile(r"(<!-- BEGIN GENERATED ([\w:./-]+) -->)\n.*?(<!-- END GENERATED \2 -->)", re.S)

def generate_blocks(model, rel):
    """Return the text of lessons/<rel> with its generated blocks refreshed (unchanged if it has none)."""
    text = read(os.path.join(LESSONS, P(rel)))
    L = Links(model, posixpath.dirname(P(rel)))
    def sub(m):
        name = m.group(2)
        if name in TABLES:
            body = TABLES[name](model, L)
        elif name.startswith("concepts:"):
            body = blk_concepts_of(model, L, name[9:])
        elif name.startswith("program-flow:"):
            body = blk_program_flow(model, L, name[13:])
        else:
            model.problems.add(rel, f"unknown generated block {name!r}")
            return m.group(0)
        return m.group(1) + "\n" + body + "\n" + m.group(3)
    return MARK.sub(sub, text)

def block_files():
    """The pages with generated blocks, as English keys relative to lessons/ (the pages themselves sit at P(key))."""
    folder = os.path.join(LESSONS, P("languages"))
    keys = ["goals.md", "patterns.md", "languages/README.md"]  # en-key
    return keys + [E(f"{P('languages')}/{f}") for f in sorted(os.listdir(folder)) if f.endswith(".md") and f != "README.md"]

def generate_all(model):
    files = generate_cs(model)
    files["index.md"] = generate_index(model)  # en-key
    for rel in block_files():
        new = generate_blocks(model, rel)
        if new != read(os.path.join(LESSONS, P(rel))):
            files[rel] = new
    return files

def write_all(files):
    """`files` is keyed by the English path relative to lessons/; each is written at its path in this edition."""
    for rel, text in files.items():
        path = os.path.join(LESSONS, P(rel))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)

def drift(files):
    """Generated files whose committed text differs from what the sources produce."""
    bad = []
    for rel, text in sorted(files.items()):
        path = os.path.join(LESSONS, P(rel))
        if not os.path.isfile(path) or read(path) != text:
            bad.append("lessons/" + P(rel))
    cs = os.path.join(CSOUT)
    if os.path.isdir(cs):
        for fn in sorted(os.listdir(cs)):
            if E(f"{P('cs')}/{fn}") not in files:
                bad.append(f"lessons/{P('cs')}/{fn} (stale: no source produces it)")
    return bad

def check_links(model):
    """Network check (NOT part of the deterministic build): every external link in the prose must load.
    Returns a list of failure strings."""
    import urllib.request, urllib.error
    urls = {}
    texts = [(f"concept {i}", c["body"]) for i, c in model.concepts.items()] + \
            [(f"role {i}", r["body"]) for i, r in model.roles.items()] + \
            [(f"chapter {i}", c["body"]) for i, c in model.chapters.items()] + [("index", model.index)]
    for where, text in texts:
        for u in urls_in(text):
            urls.setdefault(u, where)
    bad = []
    for u, where in sorted(urls.items()):
        req = urllib.request.Request(u, headers={"User-Agent": "learn-programming-the-weird-way-link-check/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                if r.status != 200:
                    bad.append(f"{where}: HTTP {r.status}: {u}")
        except urllib.error.HTTPError as e:
            bad.append(f"{where}: HTTP {e.code}: {u}")
        except Exception as e:
            bad.append(f"{where}: {type(e).__name__}: {u}")
    print(f"checked {len(urls)} external link(s)")
    return bad
