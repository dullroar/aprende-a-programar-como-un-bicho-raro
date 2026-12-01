#!/usr/bin/env python3
"""Tests for tools/edition_blocks.py and its use in apply.py and invariants.py (plan v4-es-2, step k02).
Run: python3 -I tools/test_edition_blocks.py"""
import copy
import os
import sys
import tempfile
import unittest

import polib
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "lessons", "book", "locale"))
import apply as ap  # noqa: E402
import edition_blocks as eb  # noqa: E402
import invariants  # noqa: E402
import segment  # noqa: E402

FIX = os.path.join(HERE, "fixtures", "edition-blocks")
REL = "doc.md"


def read(name):
    with open(os.path.join(FIX, name), encoding="utf-8", newline="") as fh:
        return fh.read()


EN = read("doc.md")
SEG = segment.Segmentation(EN, REL)


def seg_id(part):
    hits = [b.id for b in SEG.segments() if part in b.text]
    assert len(hits) == 1, part
    return hits[0]


def entries():
    """The fixture list: one block at `start`, one at `end`."""
    return copy.deepcopy(yaml.safe_load(read("blocks.yaml")))


def middle(after, id_="fx-mid", text="Edition paragraph after the second one."):
    return {"id": id_, "file": REL, "after": after, "text": text, "decision": "fixture", "reason": "Test."}


def po_with_spanish():
    po = ap.new_po(SEG, REL, identity=False)
    spanish = {"First paragraph": "Primer párrafo de la página.", "Second paragraph": "Segundo párrafo de la página.\nSigue el segundo párrafo.",
               "Last paragraph": "Último párrafo de la página.", "Phase one": "Fase uno"}
    for e in po:
        for k, v in spanish.items():
            if k in e.msgid:
                e.msgstr = v
    return po


def apply(blocks, po=None):
    return ap.apply_text(EN, po or po_with_spanish(), REL, None, strict=True, blocks=blocks)[0]


class Apply(unittest.TestCase):
    def test_no_entry_is_byte_identical(self):
        self.assertEqual(ap.apply_text(EN, ap.new_po(SEG, REL, True), REL, None, True, [])[0], EN)

    def test_other_file_is_unchanged(self):
        other = middle(seg_id("Second paragraph"))
        other["file"] = "other.md"
        self.assertEqual(apply([other]), apply([]))

    def test_block_after_a_segment_appears_once(self):
        out = apply([middle(seg_id("Second paragraph"))])
        self.assertEqual(out.count("Edition paragraph after the second one."), 1)
        self.assertIn("Sigue el segundo párrafo.\n\nEdition paragraph after the second one.\n\n- First item", out)

    def test_apply_twice_gives_the_same_text(self):
        blocks = [middle(seg_id("Second paragraph"))] + entries()
        self.assertEqual(apply(blocks), apply(blocks))

    def test_start_and_end(self):
        out = apply(entries())
        self.assertTrue(out.startswith("Only the Spanish edition has this first block.\n\n# Fase uno\n"))
        self.assertTrue(out.endswith("Último párrafo de la página.\n\n- A note item one.\n- A note item two.\n"))

    def test_start_after_front_matter(self):
        text = "---\ntitle: T\n---\n\nBody paragraph here.\n"
        po = ap.new_po(segment.Segmentation(text, "fm.md"), "fm.md", False)
        b = middle("start", text="Edition first.")
        b["file"] = "fm.md"
        out, _ = ap.apply_text(text, po, "fm.md", None, True, [b])
        self.assertEqual(out, "---\ntitle: T\n---\n\nEdition first.\n\nBody paragraph here.\n")

    def test_two_blocks_one_place_keep_the_order(self):
        a, b = middle("end", "a", "Block A."), middle("end", "b", "Block B.")
        a["order"], b["order"] = 2, 1
        out = apply([a, b])
        self.assertLess(out.index("Block B."), out.index("Block A."))

    def test_anchor_must_be_followed_by_a_blank_line(self):
        with self.assertRaises(ap.ApplyError):
            apply([middle(seg_id("First item"))])

    def test_unknown_anchor_is_refused(self):
        with self.assertRaises(ap.ApplyError):
            apply([middle("s-000000000000-0099")])

    def test_markers_survive_the_category_pass_and_text_is_not_rewritten(self):
        old = ap.category_files
        ap.category_files = lambda: {REL}
        try:
            out = apply([middle("end", text="Prints Meetings in English.")])
        finally:
            ap.category_files = old
        self.assertIn("Prints Meetings in English.", out)


class Strip(unittest.TestCase):
    def test_strip_gives_back_the_text_without_blocks(self):
        for blocks in (entries(), [middle(seg_id("Second paragraph"))],
                       [middle(seg_id("Second paragraph"), "a", "Block A."), middle(seg_id("Second paragraph"), "b", "Block B.")]):
            for i, e in enumerate(blocks):
                e.setdefault("order", i)
            self.assertEqual(eb.strip_blocks(apply(blocks), REL, blocks), apply([]))

    def test_strip_without_entry_is_the_same_object_text(self):
        self.assertEqual(eb.strip_blocks(EN, REL, []), EN)


class FinishedFile(unittest.TestCase):
    def test_declared_block_passes_and_undeclared_fails(self):
        blocks = [middle(seg_id("Second paragraph"))]
        finished = apply(blocks)
        ctx = invariants.Context()
        declared = [f for f in invariants.check_files(EN, finished, REL, ctx, blocks) if f.inv in ("I1", "I2", "I13", "I11", "I4")]
        undeclared = [f for f in invariants.check_files(EN, finished, REL, ctx, []) if f.inv in ("I13", "I2", "I11", "I4")]
        # the same finished text: the block is not a difference when it is declared, and it is one when it is not
        self.assertEqual([f for f in declared if f.inv != "I1"], [])
        self.assertTrue(undeclared, "an undeclared block must be a difference from the English text")

    def test_declared_block_with_code_span_does_not_count_as_extra_code(self):
        blocks = [middle("end", text="Use `new-thing` here.")]
        finished = apply(blocks)
        bad = [f for f in invariants.check_files(EN, finished, REL, invariants.Context(), blocks) if f.inv == "I13"]
        self.assertEqual(bad, [])
        bad = [f for f in invariants.check_files(EN, finished, REL, invariants.Context(), []) if f.inv == "I13"]
        self.assertTrue(bad)


class Check(unittest.TestCase):
    def root_with_po(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        d = os.path.join(tmp.name, "translation", "po")
        os.makedirs(d)
        po_with_spanish().save(os.path.join(d, REL + ".po"))
        return tmp.name

    def write_list(self, root, data):
        p = os.path.join(root, "translation", "edition-blocks.yaml")
        with open(p, "w", encoding="utf-8") as fh:
            yaml.safe_dump(data, fh, allow_unicode=True)
        return p

    def test_valid_list_passes(self):
        root = self.root_with_po()
        self.write_list(root, [middle(seg_id("Second paragraph")), middle("end", "e2", "Other.")])
        self.assertEqual(eb.check(root), [])

    def test_empty_list_passes(self):
        root = self.root_with_po()
        self.write_list(root, [])
        self.assertEqual(eb.check(root), [])

    def test_orphan_anchor_fails(self):
        root = self.root_with_po()
        self.write_list(root, [middle("s-aaaaaaaaaaaa-0042")])
        out = eb.check(root)
        self.assertTrue(out and "orphan" in out[0])

    def test_missing_po_fails(self):
        root = self.root_with_po()
        e = middle("end")
        e["file"] = "nope.md"
        self.write_list(root, [e])
        self.assertTrue(eb.check(root))

    def test_duplicate_id_fails(self):
        root = self.root_with_po()
        self.write_list(root, [middle("end", "same", "A."), middle("start", "same", "B.")])
        out = eb.check(root)
        self.assertTrue(out and "duplicate id" in out[0])

    def test_same_place_without_order_fails(self):
        root = self.root_with_po()
        self.write_list(root, [middle("end", "a", "A."), middle("end", "b", "B.")])
        self.assertTrue(any("no `order`" in p for p in eb.check(root)))

    def test_missing_field_and_empty_line_fail(self):
        root = self.root_with_po()
        e = middle("end")
        del e["reason"]
        self.write_list(root, [e])
        self.assertTrue(eb.check(root))
        self.write_list(root, [middle("end", text="One.\n\nTwo.")])
        self.assertTrue(eb.check(root))

    def test_shipped_list_is_valid(self):
        self.assertEqual(eb.check(), [])


def replacing(segment, id_="fx-replace", text="Edition paragraph that stands in place of the second one."):
    """A block that replaces a segment (plan bow-es, step u01: the paragraph that points to the other edition)."""
    return {"id": id_, "file": REL, "replaces": segment, "text": text, "decision": "fixture", "reason": "Test."}


class Replace(unittest.TestCase):
    """An entry with `replaces`: the segment is not printed and the block stands in its place."""

    def setUp(self):
        self.sid = seg_id("Second paragraph")

    def test_the_block_takes_the_place_of_the_segment(self):
        out = apply([replacing(self.sid)])
        self.assertIn("First paragraph de la página.\n\nEdition paragraph that stands in place of the second one.\n\n- First item", out.replace("Primer párrafo de la página.", "First paragraph de la página."))
        self.assertNotIn("Segundo párrafo", out)
        self.assertNotIn("Second paragraph", out)

    def test_a_translation_of_the_replaced_segment_is_not_printed_either(self):
        po = po_with_spanish()
        self.assertTrue(any("Segundo" in e.msgstr for e in po))      # the PO has a msgstr for it, and it still does not print
        self.assertNotIn("Segundo párrafo", apply([replacing(self.sid)], po))

    def test_apply_twice_gives_the_same_text(self):
        blocks = [replacing(self.sid)]
        self.assertEqual(apply(blocks), apply(blocks))

    def test_strip_gives_back_the_english_segment(self):
        blocks = [replacing(self.sid)]
        stripped = eb.strip_blocks(apply(blocks), REL, blocks, english=EN)
        self.assertIn("Second paragraph of the page.\nStill the second paragraph.", stripped)
        self.assertNotIn("Edition paragraph", stripped)

    def test_a_finished_file_compares_with_the_english_text(self):
        # the block carries a link that the English segment does not have: declared, it is no difference; undeclared, it is one (I4)
        blocks = [replacing(self.sid, text="Edition paragraph with [a link](https://example.org/other).")]
        finished = apply(blocks)
        names = ("I2", "I4", "I5", "I6", "I11", "I13")
        found = [f for f in invariants.check_files(EN, finished, REL, invariants.Context(), blocks) if f.inv in names]
        self.assertEqual(found, [])
        self.assertTrue([f for f in invariants.check_files(EN, finished, REL, invariants.Context(), []) if f.inv in names])

    def test_a_replaced_segment_needs_no_msgstr(self):
        po = ap.new_po(SEG, REL, identity=False)
        for e in po:
            e.msgstr = "Texto." if e.msgctxt != self.sid else ""
        ctx = invariants.Context()
        before = [f for f in invariants.check_po(EN, po, REL, ctx) if f.inv == "I16" and f.where == self.sid]
        self.assertTrue(before)                      # untranslated, as the check always said
        orig = eb.load
        eb.load = lambda root=eb.ROOT, path=None: [replacing(self.sid) | {"file": REL}]
        try:
            after = [f for f in invariants.check_po(EN, po, REL, ctx) if f.inv == "I16" and f.where == self.sid]
        finally:
            eb.load = orig
        self.assertEqual(after, [])

    def test_replaced_ids(self):
        entries_ = [replacing(self.sid), middle(seg_id("First paragraph"))]
        self.assertEqual(eb.replaced_ids(REL, entries_), {self.sid})
        self.assertEqual(eb.replaced_ids("other.md", entries_), set())

    def test_an_unknown_segment_is_refused(self):
        with self.assertRaises(ap.ApplyError):
            apply([replacing("s-000000000000-0099")])


class ReplaceShape(unittest.TestCase):
    def root_with_po(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        d = os.path.join(tmp.name, "translation", "po")
        os.makedirs(d)
        po_with_spanish().save(os.path.join(d, REL + ".po"))
        return tmp.name

    def write_list(self, root, data):
        with open(os.path.join(root, "translation", "edition-blocks.yaml"), "w", encoding="utf-8") as fh:
            yaml.safe_dump(data, fh, allow_unicode=True)

    def test_valid(self):
        root = self.root_with_po()
        self.write_list(root, [replacing(seg_id("Second paragraph"))])
        self.assertEqual(eb.check(root), [])

    def test_after_and_replaces_together_fail(self):
        root = self.root_with_po()
        both = replacing(seg_id("Second paragraph"))
        both["after"] = "end"
        self.write_list(root, [both])
        self.assertTrue(any("exactly one of" in p for p in eb.check(root)))

    def test_neither_fails(self):
        root = self.root_with_po()
        none = replacing(seg_id("Second paragraph"))
        del none["replaces"]
        self.write_list(root, [none])
        self.assertTrue(any("exactly one of" in p for p in eb.check(root)))

    def test_replaces_start_or_end_fails(self):
        root = self.root_with_po()
        self.write_list(root, [replacing("end")])
        self.assertTrue(any("segment id" in p for p in eb.check(root)))

    def test_an_orphan_replaced_id_fails(self):
        root = self.root_with_po()
        self.write_list(root, [replacing("s-aaaaaaaaaaaa-0042")])
        self.assertTrue(any("orphan" in p for p in eb.check(root)))

    def test_two_blocks_for_one_segment_fail(self):
        root = self.root_with_po()
        sid = seg_id("Second paragraph")
        self.write_list(root, [replacing(sid, "a", "A."), replacing(sid, "b", "B.")])
        self.assertTrue(any("more than one block" in p for p in eb.check(root)))

    def test_a_block_after_the_replaced_segment_fails(self):
        root = self.root_with_po()
        sid = seg_id("Second paragraph")
        self.write_list(root, [replacing(sid), middle(sid)])
        self.assertTrue(any("follows the replaced segment" in p for p in eb.check(root)))



class Fixture(unittest.TestCase):
    def test_fixture_list_is_valid_in_shape(self):
        data = yaml.safe_load(read("blocks.yaml"))
        self.assertEqual(len(eb.shape_problems(data)[1]), 2)


if __name__ == "__main__":
    unittest.main()
