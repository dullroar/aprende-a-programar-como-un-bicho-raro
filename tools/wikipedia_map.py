#!/usr/bin/env python3
"""wikipedia_map: Spanish link targets where a Spanish page exists (plan v4-es-2, step c14, decision D5).

Run me when: the Spanish corpus has a new link to en.wikipedia.org or to developer.mozilla.org/en-US, you change
translation/wikipedia-es-map.yaml, or a link to an English page must say "en inglés".

The map `translation/wikipedia-es-map.yaml` is a tracked file. It holds one entry for each English URL:
`es: <Spanish URL>` or `es: none`, a `checked` date and, for `none`, a short `reason`. Only --build and --review use the
network. They use the public MediaWiki API (`prop=langlinks`) and public MDN pages, and a generic user agent.
A Spanish article counts only if the language link exists. The tool never guesses a Spanish title.

How the map reaches the book:
  * The URL of a link is masked in a PO file (a DEST placeholder). So the URL swap is a pass of `apply.apply_text`
    (`rewrite_urls`), like the category passes. The checks of `invariants.check_files` apply the same pass to the
    English text, so I4 and I2 still compare equal destinations.
  * The words "en inglés" are Spanish text. `--apply` writes them into the `msgstr` of the PO entry that holds the link
    (`(Wikipedia)` becomes `(Wikipedia, en inglés)`), then writes the working file from its PO.

Usage:
  python3 tools/wikipedia_map.py --build [--mdn-only|--no-mdn]  ask the APIs, write the map (network)
  python3 tools/wikipedia_map.py --review [N]                   print the first sentence of N mapped Spanish articles (network)
  python3 tools/wikipedia_map.py --apply [--write] [--exclude PREFIX]...            add "en inglés" to the PO files; with --write also save them
                                                                and write the working files (the URL pass runs in apply.py)
  python3 tools/wikipedia_map.py --check                        exit 1 if a link of the corpus is not in the map, or a link
                                                                that has a Spanish page still points to the English page
"""
import datetime
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAP_REL = os.path.join("translation", "wikipedia-es-map.yaml")

USER_AGENT = "wikipedia-map-tool/1.0"
EN_WIKI = "https://en.wikipedia.org/wiki/"
ES_WIKI = "https://es.wikipedia.org/wiki/"
MDN_EN = "https://developer.mozilla.org/en-US/"
MDN_ES = "https://developer.mozilla.org/es/"
BATCH = 50
PAUSE = 2.0

# Hosts whose pages have no Spanish version. A link to one of them says "en inglés" (step c14).
ENGLISH_ONLY_HOSTS = ("nodejs.org", "www.rfc-editor.org", "owasp.org", "cheatsheetseries.owasp.org", "www.gnu.org")

HEADER = """# Spanish targets for the links to English Wikipedia and to MDN (step c14, decision D5).
# Built by `python3 tools/wikipedia_map.py --build` from the language links of the MediaWiki API. The file is tracked,
# so later runs need no network. Each entry: `es` is a Spanish URL or `none`; `checked` is the date; `reason` says why
# an English page stays when a language link or a Spanish MDN page exists but is not the same topic. `keep_none: true`
# marks a review decision: `--build` never rebuilds that entry.
"""


# ---------------------------------------------------------------------------------------------- links in text

def _balanced_end(text, start):
    """Index of the ')' that closes a link destination that begins at `start` (just after '](')."""
    depth = 0
    i = start
    while i < len(text):
        ch = text[i]
        if ch in "\n \t":
            return -1
        if ch == "(":
            depth += 1
        elif ch == ")":
            if depth == 0:
                return i
            depth -= 1
        i += 1
    return -1


def find_links(text):
    """(dest_start, dest_end, url) for each inline link `](url)` of `text`; `dest_end` is the index of the closing ')'."""
    out = []
    pos = 0
    while True:
        i = text.find("](", pos)
        if i < 0:
            return out
        start = i + 2
        end = _balanced_end(text, start)
        if end > start:
            out.append((start, end, text[start:end]))
            pos = end
        else:
            pos = start


def is_english_page(url):
    return url.startswith(EN_WIKI) or url.startswith(MDN_EN)


def is_english_only(url):
    host = urllib.parse.urlparse(url).hostname or ""
    return host in ENGLISH_ONLY_HOSTS


def rewrite_urls(text, mapping):
    """`text` with the destination of each link that the map sends to a Spanish page replaced by that page."""
    if not mapping or "](" not in text:
        return text
    out, last = [], 0
    for start, end, url in find_links(text):
        entry = mapping.get(url)
        if entry and entry.get("es") not in (None, "none"):
            out.append(text[last:start])
            out.append(entry["es"])
            last = end
    out.append(text[last:])
    return "".join(out)


_PAREN_LABEL = re.compile(r" \(([^()]{1,60})\)")
_NODE_TAIL = re.compile(r" de Node\.js")


def mark_tail(tail):
    """`tail`: the text after a link. Return it with "en inglés" added, or unchanged if it already says so."""
    window = tail.split("[", 1)[0]
    if "en inglés" in window:
        return tail
    m = _PAREN_LABEL.match(tail)
    if m:
        return " (%s, en inglés)" % m.group(1) + tail[m.end():]
    m = _NODE_TAIL.match(tail)
    if m:
        return " de Node.js (en inglés)" + tail[m.end():]
    return " (en inglés)" + tail


def needs_mark(url, mapping):
    if url.startswith(EN_WIKI) or url.startswith(MDN_EN):
        entry = mapping.get(url)
        return entry is None or entry.get("es") in (None, "none")
    return is_english_only(url)


def mark_links(text, mapping, resolve=None):
    """Add "en inglés" after each link to an English page. `resolve(dest_token)` gives the URL of a masked destination
    (`⟦DEST_0001⟧`) when `text` is a masked PO text; with `resolve` None the text holds the URLs."""
    if resolve is None:
        found = [(end + 1, url) for _s, end, url in find_links(text)]
    else:
        found = []
        for m in re.finditer(r"\]\((⟦DEST_\d+⟧)\)", text):
            url = resolve(m.group(1))
            if url is None:
                continue
            end = m.end()
            for _ in range(max(0, url.count("(") - url.count(")"))):    # the mask stops at the first ')' of the URL
                if text[end:end + 1] != ")":
                    break
                end += 1
                url += ")"
            found.append((end, url))
    out, last = [], 0
    for end, url in found:
        if end < last or not needs_mark(url, mapping):
            continue
        rest = text[end:]
        window_end = rest.find("[")
        tail_all = rest if window_end < 0 else rest[:window_end]
        newtail = mark_tail(tail_all)
        if newtail != tail_all:
            out.append(text[last:end])
            out.append(newtail)
            last = end + len(tail_all)
    out.append(text[last:])
    return "".join(out)


# ---------------------------------------------------------------------------------------------- map file

def map_path(root=ROOT):
    return os.path.join(root, MAP_REL)


def load_map(root=ROOT):
    path = map_path(root)
    if not os.path.isfile(path):
        return {}
    with open(path, encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}
    return data.get("links") or {}


def save_map(mapping, root=ROOT):
    body = yaml.safe_dump({"links": mapping}, allow_unicode=True, sort_keys=True, width=120, default_flow_style=False)
    with open(map_path(root), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(HEADER + body)


_MAPPING_CACHE = {}


def cached_map(root=ROOT):
    """The map for the tools (read once for each root and file time)."""
    path = map_path(root)
    try:
        stamp = os.stat(path).st_mtime_ns
    except OSError:
        return {}
    hit = _MAPPING_CACHE.get(path)
    if hit and hit[0] == stamp:
        return hit[1]
    mapping = load_map(root)
    _MAPPING_CACHE[path] = (stamp, mapping)
    return mapping


# ---------------------------------------------------------------------------------------------- corpus

def corpus_links(root=ROOT):
    """{url: [(file, line)]} for each link to an English Wikipedia or MDN page in the Spanish corpus."""
    sys.path.insert(0, HERE)
    import edition_checks
    ctx = edition_checks.Ctx(root)
    found = {}
    for rel in ctx.corpus():
        for n, line in enumerate(ctx.read(rel).split("\n"), 1):
            for _s, _e, url in find_links(line):
                if is_english_page(url):
                    found.setdefault(url, []).append((rel, n))
    return found


# ---------------------------------------------------------------------------------------------- network

def http_get(url, timeout=30):
    """(status, final_url, body bytes). Does not follow a redirect of MDN: the caller reads the status."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.geturl(), resp.read()
    except urllib.error.HTTPError as e:
        return e.code, url, b""


def api_json(host, params, get=None, retry_pause=PAUSE * 5):
    get = get or http_get
    url = "https://%s/w/api.php?%s" % (host, urllib.parse.urlencode(dict(params, format="json", formatversion="2")))
    for attempt in range(6):
        status, _final, body = get(url)
        if status in (429, 503) and attempt < 5:
            time.sleep(retry_pause * (2 ** attempt))        # be polite: back off when the API asks
            continue
        break
    if status != 200:
        raise RuntimeError("API %s answered %s" % (host, status))
    return json.loads(body.decode("utf-8"))


def en_title(url):
    return urllib.parse.unquote(url[len(EN_WIKI):]).replace("_", " ")


def es_url(title):
    return ES_WIKI + urllib.parse.quote(title.replace(" ", "_"), safe="_(),:!*~@")


def chunks(items, n):
    for i in range(0, len(items), n):
        yield items[i:i + n]


def _resolve(title, normalized, redirects):
    t = normalized.get(title, title)
    return redirects.get(t, t)


def langlinks_es(titles, get=None, pause=PAUSE):
    """{title: es title or None} for English titles, 50 for each request. Follows an English redirect."""
    result = {}
    for batch in chunks(sorted(titles), BATCH):
        data = api_json("en.wikipedia.org", {"action": "query", "prop": "langlinks", "lllang": "es",
                                             "lllimit": "max", "redirects": "1", "titles": "|".join(batch)}, get)
        q = data.get("query", {})
        normalized = {n["from"]: n["to"] for n in q.get("normalized", [])}
        redirects = {r["from"]: r["to"] for r in q.get("redirects", [])}
        pages = {p["title"]: p for p in q.get("pages", [])}
        for t in batch:
            page = pages.get(_resolve(t, normalized, redirects))
            es = None
            if page and not page.get("missing"):
                for ll in page.get("langlinks", []):
                    if ll.get("lang") == "es":
                        es = ll.get("title")
            result[t] = es
        time.sleep(pause)
    return result


def inspect_es(titles, get=None, pause=PAUSE):
    """{es title: {"extract", "redirect", "fragment", "disambiguation", "missing"}} from the Spanish API."""
    result = {}
    for batch in chunks(sorted(set(titles)), 20):          # extracts allow at most 20 pages for each request
        data = api_json("es.wikipedia.org", {"action": "query", "prop": "extracts|pageprops", "exintro": "1",
                                             "explaintext": "1", "exsentences": "2", "exlimit": "max",
                                             "ppprop": "disambiguation", "redirects": "1",
                                             "titles": "|".join(batch)}, get)
        q = data.get("query", {})
        normalized = {n["from"]: n["to"] for n in q.get("normalized", [])}
        redirects = {r["from"]: r for r in q.get("redirects", [])}
        pages = {p["title"]: p for p in q.get("pages", [])}
        for t in batch:
            n = normalized.get(t, t)
            red = redirects.get(n)
            target = red["to"] if red else n
            page = pages.get(target, {})
            result[t] = {
                "extract": (page.get("extract") or "").strip().replace("\n", " "),
                "redirect": red["to"] if red else "",
                "fragment": (red or {}).get("tofragment", ""),
                "disambiguation": "disambiguation" in (page.get("pageprops") or {}),
                "missing": bool(page.get("missing")) or not page,
            }
        time.sleep(pause)
    return result


def check_mdn(url, get=None):
    """The Spanish MDN URL of an English MDN URL when it answers 200 at the same path, else None."""
    get = get or http_get
    es = MDN_ES + url[len(MDN_EN):]
    try:
        status, final, _body = get(es)
    except (urllib.error.URLError, OSError):
        return None
    if status == 200 and final.split("#")[0].rstrip("/") == es.split("#")[0].rstrip("/"):
        return es
    return None


def build(urls, old=None, get=None, pause=PAUSE, today=None, do_wiki=True, do_mdn=True):
    """The map for `urls` (English URLs). Entries of `old` stay for the part that is not rebuilt."""
    today = today or datetime.date.today().isoformat()
    mapping = dict(old or {})
    wiki = sorted(u for u in urls if u.startswith(EN_WIKI))
    if do_wiki and wiki:
        by_title = {en_title(u): u for u in wiki}
        langs = langlinks_es(list(by_title), get, pause)
        es_titles = [t for t in langs.values() if t]
        info = inspect_es(es_titles, get, pause) if es_titles else {}
        for title, url in by_title.items():
            es = langs.get(title)
            entry = {"es": "none", "checked": today}
            if (mapping.get(url) or {}).get("keep_none"):
                continue                                      # a reviewed decision of a person: never rebuilt
            if es is None:
                entry["reason"] = "no Spanish language link on the English article"
            elif "#" in es:
                entry["reason"] = "the Spanish language link points to a section of %r, not to an article" % es.split("#")[0]
            else:
                i = info.get(es, {})
                if i.get("missing"):
                    entry["reason"] = "the Spanish language link points to a missing page: " + es
                elif i.get("redirect") and i.get("fragment"):
                    entry["reason"] = "the Spanish page %r redirects to a section of %r" % (es, i["redirect"])
                elif i.get("disambiguation"):
                    entry["reason"] = "the Spanish page %r is a disambiguation page" % es
                else:
                    entry["es"] = es_url(es)
            mapping[url] = entry
    mdn = sorted(u for u in urls if u.startswith(MDN_EN))
    if do_mdn:
        for url in mdn:
            es = check_mdn(url, get)
            entry = {"es": es or "none", "checked": today}
            if not es:
                entry["reason"] = "no Spanish MDN page at the same path"
            mapping[url] = entry
            time.sleep(pause)
    return mapping


# ---------------------------------------------------------------------------------------------- apply

def _po_wrap(path, po_module):
    """The wrap width that writes the PO file back unchanged (0 or 78)."""
    with open(path, encoding="utf-8", newline="") as fh:
        original = fh.read()
    for width in (0, 78):
        po = po_module.pofile(path, wrapwidth=width, encoding="utf-8")
        if str(po) == original or str(po) + "\n" == original:
            return width
    return 0


def apply_marks(root=ROOT, write=False, only=None, exclude=()):
    """Add "en inglés" to the msgstr of each PO entry that holds a link to an English page. Returns the changed files.
    With `write`, saves the PO files and writes each working file from its PO."""
    sys.path.insert(0, HERE)
    sys.path.insert(0, os.path.join(root, "lessons", "book", "locale"))
    import polib
    import apply as ap
    import anchors
    import catalog
    import enpath
    import segment
    mapping = load_map(root)
    layer = enpath.load(root)
    cat = catalog.load("es")
    changed = []
    po_dir = os.path.join(root, "translation", "po")
    for dirpath, dirs, files in os.walk(po_dir):
        dirs[:] = sorted(d for d in dirs if d != "code")
        for name in sorted(files):
            if not name.endswith(".md.po"):
                continue
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, po_dir)[:-3].replace(os.sep, "/")
            if only and rel not in only:
                continue
            if any(rel.startswith(x) for x in exclude):
                continue
            en_text = enpath.english_source(rel, root)
            if en_text is None or ("](" not in en_text):
                continue
            try:
                seg = segment.Segmentation(en_text, rel)
            except segment.SegmentError:
                continue
            by_id = {b.id: b for b in seg.segments()}
            width = _po_wrap(path, polib)
            po = polib.pofile(path, wrapwidth=width, encoding="utf-8")
            dirty = False
            for e in po:
                b = by_id.get(e.msgctxt)
                if b is None or not e.msgstr.strip() or "fuzzy" in e.flags or "⟦DEST_" not in e.msgstr:
                    continue
                new = mark_links(e.msgstr, mapping, lambda tok, b=b: b.mapping.get(tok))
                if new != e.msgstr:
                    e.msgstr = new
                    dirty = True
            if not dirty and not any(
                    (mapping.get(u) or {}).get("es", "none") != "none" or needs_mark(u, mapping)
                    for _s, _e, u in find_links(en_text)):
                continue
            if dirty and write:
                po.save(path)
            try:
                out, _st = ap.apply_text(en_text, ap.load_po(path) if write or not dirty else po, rel, cat, strict=True)
            except ap.ApplyError as ex:
                print("skipped %s: %s" % (rel, ex), file=sys.stderr)
                continue
            _, full = enpath.locate(rel, root, layer)
            out = anchors.layout_text(out, rel, None, root)
            with open(full, encoding="utf-8", newline="") as fh:
                current = fh.read()
            if not dirty and segment.strip_generated(out) == segment.strip_generated(current):
                continue
            changed.append(rel)
            if write:
                ap.write_text(full, out)
    return changed


def remaining_unmarked(root=ROOT):
    """Lines of the corpus with a link to an English page and no 'en inglés' after it (the E11 rule, for any host)."""
    mapping = load_map(root)
    sys.path.insert(0, HERE)
    import edition_checks
    ctx = edition_checks.Ctx(root)
    out = []
    for rel in ctx.corpus():
        for n, line in enumerate(ctx.read(rel).split("\n"), 1):
            for _s, end, url in find_links(line):
                if needs_mark(url, mapping):
                    rest = line[end + 1:].split("[", 1)[0]
                    if "en inglés" not in rest:
                        out.append((rel, n, url))
    return out


# ---------------------------------------------------------------------------------------------- check

def check(root=ROOT):
    """Problems of the corpus against the map (a list of text lines). Empty means the check passes."""
    mapping = load_map(root)
    problems = []
    if not mapping:
        return ["no map: run `python3 tools/wikipedia_map.py --build`"]
    for url, where in sorted(corpus_links(root).items()):
        entry = mapping.get(url)
        at = "%s:%d" % where[0]
        if entry is None:
            problems.append("%s: %s is not in the map" % (at, url))
        elif entry.get("es") not in (None, "none"):
            problems.append("%s: %s has a Spanish page (%s); the link must point to it" % (at, url, entry["es"]))
    for url, entry in sorted(mapping.items()):
        if not isinstance(entry, dict) or "es" not in entry or "checked" not in entry:
            problems.append("map entry %s needs `es` and `checked`" % url)
        elif entry["es"] != "none" and not (entry["es"].startswith(ES_WIKI) or entry["es"].startswith(MDN_ES)):
            problems.append("map entry %s: `es` must be none, an es.wikipedia.org URL or an MDN /es/ URL" % url)
    return problems


# ---------------------------------------------------------------------------------------------- main

def main(argv):
    args = list(argv)
    if "--build" in args:
        links = corpus_links()
        old = load_map()
        mapping = build(links, old, do_wiki="--mdn-only" not in args, do_mdn="--no-mdn" not in args)
        save_map(mapping)
        es = sum(1 for e in mapping.values() if e["es"] != "none")
        print("map: %d links, %d with a Spanish page, %d without" % (len(mapping), es, len(mapping) - es))
        return 0
    if "--review" in args:
        i = args.index("--review")
        n = int(args[i + 1]) if i + 1 < len(args) and args[i + 1].isdigit() else 30
        pairs = [(u, e["es"]) for u, e in sorted(load_map().items()) if e["es"].startswith(ES_WIKI)]
        step = max(1, len(pairs) // n)
        picked = pairs[::step][:n]
        info = inspect_es([urllib.parse.unquote(es[len(ES_WIKI):]).replace("_", " ") for _u, es in picked])
        for u, es in picked:
            t = urllib.parse.unquote(es[len(ES_WIKI):]).replace("_", " ")
            print("%s -> %s\n    %s" % (en_title(u), t, (info.get(t, {}).get("extract") or "(no extract)")[:240]))
        return 0
    if "--apply" in args:
        exclude = [args[i + 1] for i, a in enumerate(args) if a == "--exclude" and i + 1 < len(args)]
        changed = apply_marks(write="--write" in args, exclude=exclude)
        print("%s %d PO file(s)" % ("wrote" if "--write" in args else "would change", len(changed)))
        for rel in changed:
            print("  " + rel)
        return 0
    if "--check" in args:
        problems = check()
        for p in problems:
            print(p)
        print("wikipedia_map --check: %s" % ("FAIL (%d)" % len(problems) if problems else "ok"))
        return 1 if problems else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
