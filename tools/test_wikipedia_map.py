#!/usr/bin/env python3
"""Tests for tools/wikipedia_map.py (plan v4-es-2, step c14). None of them needs the network: the API is a fake.
Run: python3 -I tools/test_wikipedia_map.py"""
import json
import os
import sys
import tempfile
import unittest
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "lessons", "book", "locale"))
import apply as ap  # noqa: E402
import segment  # noqa: E402
import wikipedia_map as w  # noqa: E402

EN = "https://en.wikipedia.org/wiki/"
MAP = {
    EN + "ACID": {"es": "https://es.wikipedia.org/wiki/ACID", "checked": "2026-12-01"},
    EN + "Event_loop": {"es": "none", "checked": "2026-12-01"},
    EN + "Callback_(computer_programming)": {"es": "https://es.wikipedia.org/wiki/Retrollamada_(inform%C3%A1tica)",
                                              "checked": "2026-12-01"},
    "https://developer.mozilla.org/en-US/docs/Glossary/Scope": {
        "es": "https://developer.mozilla.org/es/docs/Glossary/Scope", "checked": "2026-12-01"},
    "https://developer.mozilla.org/en-US/docs/Glossary/Idempotent": {"es": "none", "checked": "2026-12-01"},
}


def fake_api(table):
    """A `get` function: `table(host, params)` returns the JSON data."""
    def get(url, timeout=30):
        parsed = urllib.parse.urlparse(url)
        params = {k: v[0] for k, v in urllib.parse.parse_qs(parsed.query).items()}
        return 200, url, json.dumps(table(parsed.hostname, params)).encode("utf-8")
    return get


class Links(unittest.TestCase):
    def test_find_links_keeps_parentheses_of_the_url(self):
        text = "- [Retrollamada](%sCallback_(computer_programming)) (Wikipedia)" % EN
        self.assertEqual([u for _s, _e, u in w.find_links(text)], [EN + "Callback_(computer_programming)"])

    def test_rewrite_swaps_only_links_with_a_spanish_page(self):
        text = "[a](%sACID) y [b](%sEvent_loop) y [c](https://example.com/x)" % (EN, EN)
        out = w.rewrite_urls(text, MAP)
        self.assertIn("(https://es.wikipedia.org/wiki/ACID)", out)
        self.assertIn("(%sEvent_loop)" % EN, out)
        self.assertIn("(https://example.com/x)", out)

    def test_rewrite_handles_a_url_with_parentheses(self):
        out = w.rewrite_urls("[x](%sCallback_(computer_programming)) (Wikipedia)" % EN, MAP)
        self.assertEqual(out, "[x](https://es.wikipedia.org/wiki/Retrollamada_(inform%C3%A1tica)) (Wikipedia)")

    def test_rewrite_is_a_no_op_without_a_map(self):
        text = "[a](%sACID)" % EN
        self.assertEqual(w.rewrite_urls(text, {}), text)


class Marks(unittest.TestCase):
    def test_label_in_parentheses(self):
        self.assertEqual(w.mark_tail(" (Wikipedia): idea"), " (Wikipedia, en inglés): idea")
        self.assertEqual(w.mark_tail(" (glosario de MDN)"), " (glosario de MDN, en inglés)")

    def test_no_label(self):
        self.assertEqual(w.mark_tail(" | 1969 |"), " (en inglés) | 1969 |")
        self.assertEqual(w.mark_tail(", una guía"), " (en inglés), una guía")

    def test_node_tail(self):
        self.assertEqual(w.mark_tail(" de Node.js y su guía"), " de Node.js (en inglés) y su guía")

    def test_idempotent(self):
        for tail in (" (Wikipedia, en inglés)", " (en inglés), una guía", " de Node.js (en inglés)"):
            self.assertEqual(w.mark_tail(tail), tail)

    def test_mark_links_marks_a_link_without_a_spanish_page_only(self):
        text = "- [Bucle](%sEvent_loop) (Wikipedia)\n- [ACID](%sACID) (Wikipedia)\n" % (EN, EN)
        out = w.mark_links(text, MAP)
        self.assertIn("Event_loop) (Wikipedia, en inglés)", out)
        self.assertIn("ACID) (Wikipedia)\n", out)

    def test_mark_links_unknown_url_counts_as_english(self):
        out = w.mark_links("[x](%sUnknown_page) (Wikipedia)" % EN, MAP)
        self.assertIn("(Wikipedia, en inglés)", out)

    def test_english_only_hosts(self):
        out = w.mark_links("[RFC](https://www.rfc-editor.org/rfc/rfc2119), una gramática", MAP)
        self.assertEqual(out, "[RFC](https://www.rfc-editor.org/rfc/rfc2119) (en inglés), una gramática")

    def test_only_the_window_before_the_next_link_counts(self):
        text = "[a](%sEvent_loop) y [b](%sEvent_loop) (Wikipedia, en inglés)" % (EN, EN)
        out = w.mark_links(text, MAP)
        self.assertEqual(out.count("en inglés"), 2)

    def test_masked_destination_with_parentheses(self):
        masked = "[Retrollamada](⟦DEST_0001⟧)) (Wikipedia)"
        table = {"⟦DEST_0001⟧": EN + "Callback_(computer_programming"}
        self.assertEqual(w.mark_links(masked, MAP, table.get), masked)      # it has a Spanish page: no mark
        gone = dict(MAP)
        gone[EN + "Callback_(computer_programming)"] = {"es": "none", "checked": "x"}
        self.assertEqual(w.mark_links(masked, gone, table.get), "[Retrollamada](⟦DEST_0001⟧)) (Wikipedia, en inglés)")

    def test_mdn(self):
        text = "[a](https://developer.mozilla.org/en-US/docs/Glossary/Idempotent) (MDN) y [b](https://developer.mozilla.org/en-US/docs/Glossary/Scope) (MDN)"
        out = w.mark_links(text, MAP)
        self.assertIn("Idempotent) (MDN, en inglés)", out)
        self.assertIn("Scope) (MDN)", out)


class Titles(unittest.TestCase):
    def test_en_title(self):
        self.assertEqual(w.en_title(EN + "G%C3%B6del_numbering"), "Gödel numbering")

    def test_es_url_encodes_but_keeps_parentheses(self):
        self.assertEqual(w.es_url("Retrollamada (informática)"),
                         "https://es.wikipedia.org/wiki/Retrollamada_(inform%C3%A1tica)")


class Build(unittest.TestCase):
    def table(self, host, p):
        if host == "en.wikipedia.org":
            titles = p["titles"].split("|")
            self.assertLessEqual(len(titles), w.BATCH)
            pages, redirects = [], []
            langs = {"ACID": "ACID", "Tail call": "Recursión#Cola", "Tcl": "TCL", "Gone": "Faltante",
                     "Tar": "Tar"}
            for t in titles:
                if t == "Old name":
                    redirects.append({"from": "Old name", "to": "Tar"})
                    t = "Tar"
                page = {"title": t, "pageid": 1}
                if t in langs:
                    page["langlinks"] = [{"lang": "es", "title": langs[t]}]
                pages.append(page)
            return {"query": {"pages": pages, "redirects": redirects,
                              "normalized": [{"from": t.replace(" ", "_"), "to": t} for t in titles]}}
        out = []
        for t in p["titles"].split("|"):
            if t == "Faltante":
                out.append({"title": t, "missing": True})
            elif t == "TCL":
                out.append({"title": t, "pageprops": {"disambiguation": ""}, "extract": "TCL puede ser"})
            else:
                out.append({"title": t, "extract": "Texto de " + t})
        return {"query": {"pages": out}}

    def test_build(self):
        names = ["ACID", "Tail_call", "Tcl", "Gone", "Old_name", "Nothing"]
        urls = [EN + n for n in names]
        # the fake answers for the English titles with a space, as the API does
        for u in urls:
            self.assertTrue(u.startswith(w.EN_WIKI))
        got = w.build(urls, get=fake_api(self.table), pause=0, today="2026-12-01", do_mdn=False)
        self.assertEqual(got[EN + "ACID"]["es"], "https://es.wikipedia.org/wiki/ACID")
        self.assertEqual(got[EN + "Tail_call"]["es"], "none")
        self.assertIn("section", got[EN + "Tail_call"]["reason"])
        self.assertEqual(got[EN + "Tcl"]["es"], "none")
        self.assertIn("disambiguation", got[EN + "Tcl"]["reason"])
        self.assertEqual(got[EN + "Gone"]["es"], "none")
        self.assertIn("missing", got[EN + "Gone"]["reason"])
        self.assertEqual(got[EN + "Old_name"]["es"], "https://es.wikipedia.org/wiki/Tar")      # an English redirect is followed
        self.assertEqual(got[EN + "Nothing"]["es"], "none")
        self.assertEqual(got[EN + "Nothing"]["reason"], "no Spanish language link on the English article")
        self.assertTrue(all(e["checked"] == "2026-12-01" for e in got.values()))

    def test_a_reviewed_entry_is_never_rebuilt(self):
        old = {EN + "ACID": {"es": "none", "checked": "2026-01-01", "keep_none": True, "reason": "review"}}
        got = w.build([EN + "ACID"], old, get=fake_api(self.table), pause=0, do_mdn=False)
        self.assertEqual(got[EN + "ACID"], old[EN + "ACID"])

    def test_batches_of_fifty(self):
        sizes = []

        def table(host, p):
            sizes.append(len(p["titles"].split("|")))
            return {"query": {"pages": [{"title": t} for t in p["titles"].split("|")]}}
        urls = ["%sPage_%03d" % (EN, i) for i in range(120)]
        w.build(urls, get=fake_api(table), pause=0, do_mdn=False)
        self.assertEqual(sizes, [50, 50, 20])

    def test_mdn(self):
        def get(url, timeout=30):
            if url.endswith("/Scope"):
                return 200, url, b""
            if url.endswith("/Redirected"):
                return 200, "https://developer.mozilla.org/en-US/docs/Redirected", b""
            return 404, url, b""
        base = "https://developer.mozilla.org/en-US/docs/Glossary/"
        got = w.build([base + n for n in ("Scope", "Redirected", "Absent")], get=get, pause=0, do_wiki=False)
        self.assertEqual(got[base + "Scope"]["es"], "https://developer.mozilla.org/es/docs/Glossary/Scope")
        self.assertEqual(got[base + "Redirected"]["es"], "none")
        self.assertEqual(got[base + "Absent"]["es"], "none")


class Files(unittest.TestCase):
    def make_root(self, readme, mapping):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        with open(os.path.join(tmp.name, "README.md"), "w", encoding="utf-8") as fh:
            fh.write(readme)
        os.makedirs(os.path.join(tmp.name, "translation"))
        if mapping is not None:
            w.save_map(mapping, tmp.name)
        return tmp.name

    def test_map_round_trip(self):
        root = self.make_root("x\n", MAP)
        self.assertEqual(w.load_map(root), MAP)

    def test_check_reports_a_link_missing_from_the_map(self):
        root = self.make_root("[a](%sUnknown) (Wikipedia, en inglés)\n" % EN, MAP)
        problems = w.check(root)
        self.assertEqual(len(problems), 1)
        self.assertIn("not in the map", problems[0])

    def test_check_reports_a_link_that_has_a_spanish_page(self):
        root = self.make_root("[a](%sACID) (Wikipedia)\n" % EN, MAP)
        self.assertIn("has a Spanish page", w.check(root)[0])

    def test_check_passes(self):
        root = self.make_root("[a](https://es.wikipedia.org/wiki/ACID) y [b](%sEvent_loop) (Wikipedia, en inglés)\n" % EN, MAP)
        self.assertEqual(w.check(root), [])

    def test_check_refuses_a_bad_entry(self):
        bad = {EN + "X": {"es": "https://example.com/x", "checked": "2026-12-01"}}
        root = self.make_root("hola\n", bad)
        self.assertIn("must be none", w.check(root)[0])

    def test_check_without_a_map(self):
        root = self.make_root("hola\n", None)
        self.assertIn("no map", w.check(root)[0])


class InTheTools(unittest.TestCase):
    """apply.py and the real map: the pass swaps the destination; an identity PO stays the English text."""
    REL = "doc.md"
    TEXT = "# Doc\n\nMira [ACID](%sACID) (Wikipedia).\n" % EN

    def test_pass_runs_for_a_translated_po_only(self):
        mapping = w.cached_map()
        self.assertEqual(mapping[EN + "ACID"]["es"], "https://es.wikipedia.org/wiki/ACID")
        seg = segment.Segmentation(self.TEXT, self.REL)
        po = ap.new_po(seg, self.REL, identity=True)
        out, _ = ap.apply_text(self.TEXT, po, self.REL, None)
        self.assertEqual(out, self.TEXT)
        for e in po:
            if "Mira" in e.msgid:
                e.msgstr = e.msgid.replace("Mira", "Consulta")
        out, _ = ap.apply_text(self.TEXT, po, self.REL, None)
        self.assertIn("Consulta [ACID](https://es.wikipedia.org/wiki/ACID) (Wikipedia).", out)


if __name__ == "__main__":
    unittest.main()
