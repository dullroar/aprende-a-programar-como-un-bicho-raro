#!/usr/bin/env python3
"""Tests for tools/edition_checks.py (plan v4-es-2, step r02).

Each check has one passing fixture and one failing fixture under tools/fixtures/edition/<ID>/{pass,fail}.
Run: python3 -I tools/test_edition_checks.py"""
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import edition_checks  # noqa: E402

FIX = os.path.join(HERE, "fixtures", "edition")


def run(cid, kind):
    root = os.path.join(FIX, cid, kind)
    return [f for f in edition_checks.run_checks(root, {cid}) if f[0] == cid]


# Checks whose tests build a tree in a temporary folder and not under tools/fixtures/edition.
TEMP_TREE_CHECKS = {"E20"}


def FIXTURE_CHECKS():
    return [c for c in edition_checks.CHECKS if c[0] not in TEMP_TREE_CHECKS]


QUESTIONS = """# Preguntas

## A. Primer grupo

### P01. Uno

### P02. Dos

## B. Segundo grupo

### P03. Tres

## Sin preguntas

Texto.
"""
GOOD_INDEX = ["- A. Primer grupo: P01 a P02", "- B. Segundo grupo: P03 a P03"]


def invitation(index, links="[las preguntas](review/editors/pendientes.md)"):
    return "# Ayúdanos a mejorar\n\n%s\n" % links + "\n".join(
        [edition_checks.E20_BEGIN] + index + [edition_checks.E20_END]) + "\n"


def e20_tree(root, index, links="[las preguntas](review/editors/pendientes.md)", backlinks=True):
    files = {
        "AYUDANOS-A-MEJORAR.md": invitation(index, links),
        "review/editors/pendientes.md": QUESTIONS,
        "README.md": "[Ayúdanos](AYUDANOS-A-MEJORAR.md)\n" if backlinks else "Sin enlace.\n",
        "GUIA-DEL-REPO.md": "[Ayúdanos](AYUDANOS-A-MEJORAR.md)\n",
    }
    for rel, text in files.items():
        path = os.path.join(root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    return root


class InvitationIndexTest(unittest.TestCase):
    def check(self, *args, **kwargs):
        with tempfile.TemporaryDirectory() as tmp:
            e20_tree(tmp, *args, **kwargs)
            return [f for f in edition_checks.run_checks(tmp, {"E20"}) if f[0] == "E20"]

    def test_expected_index_has_one_line_for_each_group_with_questions(self):
        self.assertEqual(edition_checks.e20_expected_index(QUESTIONS), GOOD_INDEX)

    def test_index_that_equals_the_groups_passes(self):
        self.assertEqual(self.check(GOOD_INDEX), [])

    def test_index_that_lacks_a_group_fails(self):
        failures = self.check(GOOD_INDEX[:1])
        self.assertEqual(len(failures), 1)
        self.assertIn("lacks the line", failures[0][3])
        self.assertIn("Segundo grupo", failures[0][3])

    def test_index_with_a_wrong_range_fails(self):
        failures = self.check(["- A. Primer grupo: P01 a P03", GOOD_INDEX[1]])
        self.assertEqual(len(failures), 2)

    def test_index_in_the_wrong_order_fails(self):
        failures = self.check(list(reversed(GOOD_INDEX)))
        self.assertEqual(len(failures), 1)
        self.assertIn("order", failures[0][3])

    def test_a_link_without_a_target_fails(self):
        failures = self.check(GOOD_INDEX, links="[las preguntas](review/editors/pendientes.md) [x](no-existe.md)")
        self.assertEqual(len(failures), 1)
        self.assertIn("no-existe.md", failures[0][3])

    def test_a_missing_link_to_the_question_list_fails(self):
        self.assertEqual(len(self.check(GOOD_INDEX, links="Sin enlace.")), 1)

    def test_a_readme_without_the_link_fails(self):
        failures = self.check(GOOD_INDEX, backlinks=False)
        self.assertEqual([f[1] for f in failures], ["README.md"])

    def test_missing_markers_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            e20_tree(tmp, GOOD_INDEX)
            with open(os.path.join(tmp, "AYUDANOS-A-MEJORAR.md"), "w", encoding="utf-8") as fh:
                fh.write("# Ayúdanos\n\n[las preguntas](review/editors/pendientes.md)\n")
            failures = edition_checks.run_checks(tmp, {"E20"})
        self.assertEqual(len(failures), 1)
        self.assertIn("markers", failures[0][3])

    def test_no_invitation_means_no_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(edition_checks.run_checks(tmp, {"E20"}), [])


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

    def test_e17_link_text_is_the_title_of_the_target(self):
        # Step c24 (W2, CR-24): "comparados" and "comparado" are near a title but are not the title. Lower-case
        # descriptions stay free.
        failures = run("E17", "fail")
        # Plan bow-es, step c01 (X1): lines 6 to 8 are the start of a title, a near title of a guide ("Cómo leer programas
        # adversariales") and the short title of a guide that is close to a chapter title.
        self.assertEqual([f[2] for f in failures], [3, 3, 6, 7, 8])

    def test_e17_exact_titles_and_descriptions_pass(self):
        self.assertEqual(run("E17", "pass"), [])

    def test_e18_pointer_paragraphs_exact(self):
        # Plan bow-es, step u01 (decision D1): the four English paragraphs pass by their exact text. A Spanish pointer, a changed
        # address, a wrong language mark and an English paragraph at a fifth place all fail.
        self.assertEqual(run("E18", "pass"), [])
        failures = run("E18", "fail")
        self.assertEqual(sorted((f[1], f[2]) for f in failures), [
            ("README.md", 8), ("lessons/front-matter.md", 0), ("lessons/other.md", 1), ("lessons/study-guides/front-matter.md", 0)])

    def test_e18_texts_are_the_decision(self):
        # The four texts of the check are the `d01-...` lines of the decision record, word for word.
        record = os.path.join(os.path.dirname(HERE), "plans", "bow-es", "records", "d01-decisions.md")
        if not os.path.isfile(record):
            self.skipTest("no decision record in this tree")
        with open(record, encoding="utf-8") as fh:
            lines = {ln.split(": ", 1)[0]: ln.split(": ", 1)[1].rstrip("\n") for ln in fh if ln.startswith("d01-")}
        for en, (name, markdown) in edition_checks.POINTERS.items():
            self.assertEqual(lines[name], markdown, name)

    def test_e19_chapter_references_name_the_printed_number(self):
        # Plan bow-es, step a01: the pass fixture has right numbers (and a link to a file that is not a chapter). The fail
        # fixture has a wrong number with a label (line 3) and a wrong number in a table cell (line 6).
        self.assertEqual(run("E19", "pass"), [])
        self.assertEqual([f[2] for f in run("E19", "fail")], [3, 6])

    def test_e21_callback_form_in_code_facing_files(self):
        # Plan native-reader-feedback, step 04a (decision D3b). The pass fixture has the first-use gloss, then only
        # *callback*; "retrollamada" stays only in link text, a code span and a code block; a file outside the glob is
        # not checked. The fail fixture has a bare "callback" that is also the first use without the gloss (line 3),
        # two "retrollamada" in prose (line 5, two findings) and a second gloss (line 7).
        self.assertEqual(run("E21", "pass"), [])
        self.assertEqual([f[2] for f in run("E21", "fail")], [3, 3, 5, 5, 7])
        self.assertTrue(all(f[1] == "src/eventos/README.md" for f in run("E21", "fail")))

    def test_e21_scope_comes_from_the_glossary(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "src", "x"))
            with open(os.path.join(tmp, "src", "x", "README.md"), "w", encoding="utf-8") as fh:
                fh.write("Una retrollamada sin gloss.\n")
            self.assertEqual(edition_checks.run_checks(tmp, {"E21"}), [])      # no glossary, no scope

    def test_list_has_21_checks(self):
        ids = [cid for cid, _ in edition_checks.CHECKS]
        self.assertEqual(ids, ["E%02d" % n for n in range(1, 22)])
        self.assertEqual(set(ids), set(edition_checks.FUNCS))

    def test_fixtures_exist(self):
        for cid, _ in FIXTURE_CHECKS():
            for kind in ("pass", "fail"):
                self.assertTrue(os.path.isdir(os.path.join(FIX, cid, kind)), "%s/%s" % (cid, kind))

    def test_pass_fixtures_pass(self):
        for cid, _ in FIXTURE_CHECKS():
            with self.subTest(check=cid):
                self.assertEqual(run(cid, "pass"), [])

    def test_fail_fixtures_fail(self):
        for cid, _ in FIXTURE_CHECKS():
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

    def test_e09_allow_is_exact_and_counts_every_word(self):
        # Step k05, item 8. Line 3 is on the list. Line 5 has one more category word: another line, so it fails.
        # Line 7 is on the list in its blanked form, but the code span adds a word: it fails. Line 9 has a span with no
        # category word, so the blanked form frees it. The message names every word of the line.
        failures = run("E09", "extra")
        self.assertEqual([f[2] for f in failures], [5, 7])
        self.assertIn("'Meetings', 'Coding'", failures[0][3])

    def test_e10_keeps_other_labels(self):
        labels = sorted(f[3].split("'")[1] for f in run("E10", "fail"))
        self.assertEqual(labels, ["true", "yes"])

    def test_e13_text_block_is_exempt(self):
        self.assertEqual(run("E13", "pass"), [])

    def test_e13_sees_trailing_comments_and_notes(self):
        # Step c23, finding F8: a comment after code, an APL comment and a `<-` note in a text block are checked.
        # Step k05, item 4: the English `#` line in the text block (line 15) is checked too, because it is not listed.
        # Step c24, finding W4: a comment of three English words such as "the stop rule" (line 19) is checked too.
        failures = run("E13", "trailing")
        self.assertEqual(sorted(f[2] for f in failures), [4, 9, 13, 15, 19])

    def test_e01_scans_listed_fence_comments(self):
        # Step k05, item 5: an English comment of fence-comments.json in a fenced block fails (line 4 only).
        failures = run("E01", "fencecomment")
        self.assertEqual([(f[1], f[2]) for f in failures], [("README.md", 4)])

    def test_e13_scans_comment_lines_of_text_blocks(self):
        # Step k05, item 4: an English line that starts with a comment marker in a `text` or unlabeled block is checked.
        failures = run("E13", "textblock")
        self.assertEqual(sorted(f[2] for f in failures), [4, 8])

    def test_e13_listed_output_is_not_checked(self):
        # The line is a listed comment of translation/fence-comments.json.
        self.assertEqual(run("E13", "listed"), [])

    def test_e13_allow_list_frees_a_line(self):
        old = dict(edition_checks.E13_ALLOW)
        edition_checks.E13_ALLOW["lessons/ejemplo.md:# the sum of the hours is that"] = "test"
        try:
            self.assertEqual(sorted(f[2] for f in run("E13", "textblock")), [8])
        finally:
            edition_checks.E13_ALLOW.clear()
            edition_checks.E13_ALLOW.update(old)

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
