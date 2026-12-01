#!/usr/bin/env python3
"""Tests for tools/edition_checks.py (plan v4-es-2, step r02).

Each check has one passing fixture and one failing fixture under tools/fixtures/edition/<ID>/{pass,fail}.
Run: python3 -I tools/test_edition_checks.py"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import edition_checks  # noqa: E402

FIX = os.path.join(HERE, "fixtures", "edition")


def run(cid, kind):
    root = os.path.join(FIX, cid, kind)
    return [f for f in edition_checks.run_checks(root, {cid}) if f[0] == cid]


class EditionChecksTest(unittest.TestCase):
    def setUp(self):
        self._min = edition_checks.MIN_LESSONS
        edition_checks.MIN_LESSONS = 1

    def tearDown(self):
        edition_checks.MIN_LESSONS = self._min

    def test_e15_frozen_pcre2_quotes(self):
        # Step v02 (CR-02, CR-03): the pattern with Spanish names and the Spanish tape named as the PCRE2 subject both fail.
        failures = run("E15", "fail")
        self.assertEqual(sorted(f[2] for f in failures), [3, 5])

    def test_e16_english_question_in_text_block(self):
        self.assertEqual([f[2] for f in run("E16", "fail")], [6])

    def test_list_has_16_checks(self):
        ids = [cid for cid, _ in edition_checks.CHECKS]
        self.assertEqual(ids, ["E%02d" % n for n in range(1, 17)])
        self.assertEqual(set(ids), set(edition_checks.FUNCS))

    def test_fixtures_exist(self):
        for cid, _ in edition_checks.CHECKS:
            for kind in ("pass", "fail"):
                self.assertTrue(os.path.isdir(os.path.join(FIX, cid, kind)), "%s/%s" % (cid, kind))

    def test_pass_fixtures_pass(self):
        for cid, _ in edition_checks.CHECKS:
            with self.subTest(check=cid):
                self.assertEqual(run(cid, "pass"), [])

    def test_fail_fixtures_fail(self):
        for cid, _ in edition_checks.CHECKS:
            with self.subTest(check=cid):
                self.assertTrue(run(cid, "fail"), "%s: the failing fixture did not fail" % cid)

    def test_failures_name_path_and_line(self):
        cid, path, line, msg = run("E12", "fail")[0]
        self.assertEqual((cid, path, line), ("E12", "README.md", 3))
        self.assertIn("10,000", msg)

    def test_e06_scope_heading_ignores_prose(self):
        failures = run("E06", "fail")
        self.assertEqual(sorted(f[3].split("'")[1] for f in failures), ["Rarezas", "tarjetas de tiempo"])

    def test_e09_allow_file(self):
        root = os.path.join(FIX, "E09", "allowed")
        self.assertEqual(edition_checks.run_checks(root, {"E09"}), [])

    def test_e09_reads_code_spans_of_lesson_files(self):
        # Step c23, finding F5: a code span in a lesson sentence is checked. Only line 3 holds an English word.
        failures = run("E09", "span")
        self.assertEqual([(f[1], f[2]) for f in failures], [("lessons/respuestas.md", 3)])

    def test_e10_keeps_other_labels(self):
        labels = sorted(f[3].split("'")[1] for f in run("E10", "fail"))
        self.assertEqual(labels, ["true", "yes"])

    def test_e13_text_block_is_exempt(self):
        self.assertEqual(run("E13", "pass"), [])

    def test_e13_sees_trailing_comments_and_notes(self):
        # Step c23, finding F8: a comment after code, an APL comment and a `<-` note in a text block are checked.
        # The `#` line of program output in the text block is not.
        failures = run("E13", "trailing")
        self.assertEqual(sorted(f[2] for f in failures), [4, 9, 13])

    def test_e14_ignores_code_spans(self):
        self.assertEqual(run("E14", "pass"), [])

    def test_paths_limit_the_corpus(self):
        root = os.path.join(FIX, "E12", "fail")
        for paths, expect in ((["README.md"], True), (["READ*.md"], True), ([""], False), (["docs"], False),
                              (["lessons/*.md"], False), (["README.md", "docs"], True)):
            with self.subTest(paths=paths):
                got = edition_checks.run_checks(root, {"E12"}, paths)
                self.assertEqual(bool(got), expect)

    def test_paths_name_a_folder_or_a_file(self):
        ctx = edition_checks.Ctx(os.path.join(FIX, "E12", "fail"), ["lessons", "docs/a.md", "*.md"])
        self.assertTrue(ctx.in_paths("lessons/x/y.md"))
        self.assertTrue(ctx.in_paths("docs/a.md"))
        self.assertTrue(ctx.in_paths("README.md"))
        self.assertFalse(ctx.in_paths("docs/b.md"))
        self.assertFalse(ctx.in_paths("lessonsx/y.md"))

    def test_main_paths_option(self):
        quiet = open(os.devnull, "w")
        old = sys.stderr, sys.stdout
        sys.stderr = sys.stdout = quiet
        try:
            root = os.path.join(FIX, "E12", "fail")
            hit = edition_checks.main(["--root", root, "--only", "E12", "--paths", "README.md"])
            miss = edition_checks.main(["--root", root, "--only", "E12", "--paths", "docs", "lessons"])
        finally:
            sys.stderr, sys.stdout = old
            quiet.close()
        self.assertEqual((hit, miss), (1, 0))

    def test_main_exit_codes(self):
        quiet = open(os.devnull, "w")
        old = sys.stderr, sys.stdout
        sys.stderr = sys.stdout = quiet
        try:
            ok = edition_checks.main(["--root", os.path.join(FIX, "E12", "pass"), "--only", "E12"])
            bad = edition_checks.main(["--root", os.path.join(FIX, "E12", "fail"), "--only", "E12"])
            unknown = edition_checks.main(["--only", "E99"])
        finally:
            sys.stderr, sys.stdout = old
            quiet.close()
        self.assertEqual((ok, bad, unknown), (0, 1, 2))


if __name__ == "__main__":
    unittest.main()
