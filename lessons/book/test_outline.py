"""The outline of the book: parts, and printed chapter numbers. Run from any directory with Python 3."""
from pathlib import Path
import re
import unittest

import build

P = build.cs.P          # this edition's name of a file, from the English name (the locale catalog, paths.*)


class Outline(unittest.TestCase):
    def test_concept_chapter_n_prints_as_n(self):
        numbers = build.printed_numbers()
        concepts = [c for c in build.chapters() if re.match(re.escape(P("cs")) + r"/\d\d-", c)]
        self.assertEqual(len(concepts), 10)
        for c in concepts:
            self.assertEqual(numbers[c], int(c.split("/")[1][:2]), c)

    def test_maps_and_introduction_have_no_number(self):
        numbers = build.printed_numbers()
        for c in ("intro.md", "goals.md", "cs/README.md", "languages/README.md", "patterns.md", "index.md"):     # path-ok: English names, through P()
            self.assertIsNone(numbers[P(c)], c)

    def test_numbers_have_no_gap_and_follow_the_decision(self):
        numbers = build.printed_numbers()
        printed = [n for n in numbers.values() if n is not None]
        self.assertEqual(printed, list(range(1, len(printed) + 1)))
        self.assertEqual(printed[-1], 29)
        self.assertEqual(numbers[P("languages/apl.md")], 11)
        self.assertEqual(numbers[P("languages/tcl.md")], 25)
        self.assertEqual(numbers[P("problems-overcome.md")], 26)
        self.assertEqual(numbers[P("blocking-problems.md")], 27)
        self.assertEqual(numbers[P("exercises.md")], 28)
        self.assertEqual(numbers[P("answers-key.md")], 29)

    def test_parts_are_in_order(self):
        rows = build.outline()
        parts = []
        for part, _, _, _ in rows:
            if part and (not parts or parts[-1] != part):
                parts.append(part)
        self.assertEqual(parts, ["Parte I: Conceptos", "Parte II: Lenguajes", "Parte III: Patrones y problemas", "Parte IV: Práctica"])   # decision D2 of plan bow-es
        self.assertTrue(all(len(p) == 4 for p in rows))

    def test_each_part_opens_with_its_map_or_chapter(self):
        order = build.chapters()
        openers = [order.index(P(o)) for _, o in build.PARTS]
        self.assertEqual(openers, sorted(openers))

    def test_html_contents_match(self):
        html = Path(build.OUT, "weird-way.html")
        if not html.exists():
            self.skipTest("run build.py --check first")
        text = html.read_text(encoding="utf-8")
        for n in range(1, 30):
            self.assertIn(f'<h1 data-number="{n}" ', text)
        self.assertNotIn('<h1 data-number="30"', text)
        for part in build.part_titles().values():
            self.assertIn(f">{part}</h1>", text)


class FrontMatter(unittest.TestCase):
    """build.front_html: an edition note (Markdown) after a section goes into that section, whatever section follows it."""

    PAGE = ('<!-- c -->\n<section class="titlepage">\n<h1>T</h1>\n</section>\n\n<section class="copyrightpage">\n<p>C</p>\n</section>\n\n'
            'Nota con `codigo` y *énfasis*.\n\n<section class="otheredition" lang="en">\n<p>Pointer</p>\n</section>\n')

    def test_a_note_before_the_last_section_goes_into_the_section_before_it(self):
        out = build.front_html(self.PAGE)
        self.assertIn('<p>C</p>\n<p class="edition-note">Nota con <code>codigo</code> y <em>énfasis</em>.</p>\n</section>\n\n<section class="otheredition"', out)
        self.assertEqual(out.count("<section"), out.count("</section>"))
        self.assertNotIn("\n\nNota", out)

    def test_a_note_after_the_last_section_still_goes_into_it(self):
        out = build.front_html('<section class="copyrightpage">\n<p>C</p>\n</section>\n\nNota.\n')
        self.assertEqual(out, '<section class="copyrightpage">\n<p>C</p>\n<p class="edition-note">Nota.</p>\n</section>\n')

    def test_a_page_without_notes_is_unchanged(self):
        page = '<section class="titlepage">\n<h1>T</h1>\n</section>\n\n<section class="otheredition" lang="en">\n<p>P</p>\n</section>\n'
        self.assertEqual(build.front_html(page), page)


if __name__ == "__main__":
    unittest.main()
