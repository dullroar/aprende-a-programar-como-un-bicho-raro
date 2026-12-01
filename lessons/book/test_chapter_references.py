"""A number that names a chapter must be the printed number of the chapter it links to. Run from any directory with Python 3."""
from pathlib import Path
import os
import re
import unittest

import build

P = build.cs.P          # this edition's name of a file, from the English name (the locale catalog, paths.*)
LABEL = build.cs.CAT.text("curriculum.chapter_label")      # "Cap." in Spanish: the chapter label of the table links
REPO = Path(build.HERE).resolve().parents[1]
LESSONS = REPO / "lessons"
# "[Cap. 4](../informatica/01-x.md)", "[capítulo 4](x.md#h)" or, in a table of guides, "[4](../informatica/01-x.md)"
REFERENCE = re.compile(r"\[(?:(?:Ch|Chs|Chapter|chapter|chapters|" + re.escape(LABEL) + r"|Caps\.|capítulo|capítulos|Capítulo) )?(\d+)\]\(([^)\s#]+\.md)(?:#[^)]*)?\)")


def sources():
    """The documents that can name a chapter: README, docs, CONTRIBUTING, TRANSLATING, the lessons (not the build output) and the program READMEs."""
    files = [REPO / n for n in ("README.md", "CONTRIBUTING.md", "TRANSLATING.md", "TRADUCTORIO.md", build.cs.CAT.path("house-style.md"))]
    files += sorted((REPO / "docs").glob("*.md")) + sorted(LESSONS.rglob("*.md")) + sorted((REPO / "src").glob("*/README.md"))
    return [f for f in files if f.is_file() and "out" not in f.relative_to(REPO).parts]


def wrong_references(text, base, numbers):
    """Problems in one text: a reference whose number is not the printed number of the linked chapter."""
    problems = []
    for m in REFERENCE.finditer(re.sub(r"```.*?```", "", text, flags=re.S)):
        target = os.path.normpath(os.path.join(base, m.group(2)))
        rel = Path(target).relative_to(LESSONS).as_posix() if Path(target).is_relative_to(LESSONS) else None
        if rel not in numbers:
            continue                                  # not a chapter file
        if numbers[rel] != int(m.group(1)):
            problems.append(f"{m.group(0)}: {rel} prints as chapter {numbers[rel]}")
    return problems


class ChapterReferences(unittest.TestCase):
    def test_chapter_references_match_the_printed_numbers(self):
        numbers = build.printed_numbers()
        found = 0
        for f in sources():
            text = f.read_text(encoding="utf-8")
            found += len(REFERENCE.findall(text))
            self.assertEqual(wrong_references(text, str(f.parent), numbers), [], str(f.relative_to(REPO)))
        self.assertGreaterEqual(found, 19)                # the curriculum and the table of guides are covered

    def test_chapter_references_fail_on_a_wrong_number(self):
        numbers = build.printed_numbers()
        base = str(LESSONS / P("study-guides"))
        good = "[4](../%s)" % P("cs/04-evaluation-and-demand.md")
        self.assertEqual(wrong_references(good, base, numbers), [])
        bad = "[%s 7](../%s#x)" % (LABEL, P("cs/04-evaluation-and-demand.md"))
        self.assertEqual(len(wrong_references(bad, base, numbers)), 1)
        # the old numbering (file 01 printed as 4) is caught in the curriculum style
        old = "[%s 4](../lessons/%s)" % (LABEL, P("cs/01-reading-an-adversarial-program.md"))
        self.assertEqual(len(wrong_references(old, str(REPO / "docs"), numbers)), 1)

    def test_chapter_references_in_the_curriculum_use_ch_numbers(self):
        text = (REPO / build.cs.CAT.path("docs/curriculum.md")).read_text(encoding="utf-8")
        self.assertGreaterEqual(len(re.findall(r"\[" + re.escape(LABEL) + r" \d+\]", text)), 8)


if __name__ == "__main__":
    unittest.main()
