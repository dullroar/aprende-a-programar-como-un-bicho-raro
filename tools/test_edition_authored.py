#!/usr/bin/env python3
"""Tests for tools/edition_authored.py and its use in verify.py, apply.py and impact.py (plan v4-es-2, step k03).
Run: python3 -I tools/test_edition_authored.py"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "lessons", "book", "locale"))
import apply as ap  # noqa: E402
import edition_authored as ea  # noqa: E402
import impact  # noqa: E402
import invariants  # noqa: E402
import verify  # noqa: E402

FIX = os.path.join(HERE, "fixtures", "edition-authored")


def read(name):
    with open(os.path.join(FIX, name), encoding="utf-8", newline="") as fh:
        return fh.read()


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


EN = read("en.md")
FREE = read("free.md")


def raw(path):
    with open(path, "rb") as fh:
        return fh.read()


def git(*args, cwd):
    subprocess.run(["git", "-C", cwd] + list(args), check=True, capture_output=True)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.root = os.path.join(self.tmp, "repo")
        os.makedirs(os.path.join(self.root, "translation"))
        shutil.copy(os.path.join(FIX, "free.md"), self.root)
        self.clone = os.path.join(self.tmp, "english")
        os.makedirs(self.clone)
        git("init", "-q", cwd=self.clone)
        self.set_english(EN)
        self.write_list(sha(EN))

    def set_english(self, text):
        with open(os.path.join(self.clone, "en.md"), "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        git("add", "en.md", cwd=self.clone)
        git("-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", "x", cwd=self.clone)
        out = subprocess.run(["git", "-C", self.clone, "rev-parse", "HEAD"], capture_output=True, text=True, check=True)
        self.cfg = {"english_clone_path": self.clone, "english_commit": out.stdout.strip()}

    def write_list(self, digest):
        text = read("list.yaml").replace("0" * 64, digest)
        with open(os.path.join(self.root, ea.LIST_FILE), "w", encoding="utf-8", newline="") as fh:
            fh.write(text)


class ListTests(Base):
    def test_is_authored(self):
        self.assertTrue(ea.is_authored("free.md", self.root))
        self.assertTrue(ea.is_authored("en.md", self.root))           # the English key
        self.assertFalse(ea.is_authored("other.md", self.root))

    def test_missing_list_is_empty(self):
        os.remove(os.path.join(self.root, ea.LIST_FILE))
        self.assertFalse(ea.is_authored("free.md", self.root))

    def test_shape_errors(self):
        with self.assertRaises(ea.AuthoredError):
            ea.shape([{"file": "a.md"}])                              # fields missing
        with self.assertRaises(ea.AuthoredError):
            ea.shape([{"file": "a.md", "english": "a.md", "english_sha256": "", "decision": "d", "reason": "r"}])
        with self.assertRaises(ea.AuthoredError):
            ea.shape("not a list")

    def test_repository_list_has_readme(self):
        self.assertTrue(ea.is_authored("README.md", ROOT))
        self.assertEqual([], ea.problems(ROOT, hash_of=lambda rel: ea.english_hash(ea.read_config(ROOT), rel)))


class HashTests(Base):
    def test_check_passes(self):
        self.assertEqual([], ea.problems(self.root, self.cfg))

    def test_changed_english_hash_fails(self):
        self.set_english(EN + "\nA new English line.\n")
        found = ea.problems(self.root, self.cfg)
        self.assertEqual(1, len(found))
        self.assertIn("--accept free.md", found[0])
        self.assertIn("changed", found[0])

    def test_accept_repairs(self):
        self.set_english(EN + "\nA new English line.\n")
        ea.accept("free.md", self.root, self.cfg)
        self.assertEqual([], ea.problems(self.root, self.cfg))
        with open(os.path.join(self.root, ea.LIST_FILE), encoding="utf-8") as fh:
            self.assertIn("decision: fixture", fh.read())             # the other lines stay

    def test_accept_unlisted_fails(self):
        with self.assertRaises(ea.AuthoredError):
            ea.accept("other.md", self.root, self.cfg)

    def test_missing_file_fails(self):
        os.remove(os.path.join(self.root, "free.md"))
        self.assertTrue(any("does not exist" in p for p in ea.problems(self.root, self.cfg)))


class VerifyTests(Base):
    @classmethod
    def setUpClass(cls):
        cls.ctx = invariants.load_context(root=ROOT)

    def test_listed_free_text_passes(self):
        self.assertEqual([], verify.authored_problems("free.md", FREE, self.ctx, self.root, self.cfg))

    def test_same_file_not_listed_fails(self):
        """The negative case: free Spanish text with no list entry and no PO file is a hand edit."""
        found = verify.check_file("free.md", EN, FREE, None, self.ctx, False)
        self.assertTrue(found)
        self.assertTrue(any("no PO file" in p for p in found))

    def test_changed_english_fails_verify(self):
        self.set_english(EN + "\nA new English line.\n")
        found = verify.authored_problems("free.md", FREE, self.ctx, self.root, self.cfg)
        self.assertEqual(1, len(found))
        self.assertIn("--accept", found[0])

    def test_lints_still_run(self):
        found = verify.authored_problems("free.md", read("banned.md"), self.ctx, self.root, self.cfg)
        self.assertTrue(any("ciencias de la computación" in p for p in found), found)

    def test_unclosed_fence_fails(self):
        found = verify.authored_problems("free.md", FREE + "\n```text\nopen\n", self.ctx, self.root, self.cfg)
        self.assertTrue(any("I26" in p for p in found), found)

    def test_missing_file(self):
        self.assertTrue(verify.authored_problems("free.md", None, self.ctx, self.root, self.cfg))

    def test_route_runs_check_for_the_list(self):
        acts = verify.route("translation/edition-authored.yaml", ["authored"])
        self.assertIn(("cmd", verify.EDITION_AUTHORED_CMD), acts)


class ApplyTests(unittest.TestCase):
    def test_apply_does_not_write_listed_file(self):
        path = os.path.join(ROOT, "README.md")
        before = raw(path)
        self.assertEqual(0, ap.main(["apply.py", "README.md", "--write"]))
        self.assertEqual(before, raw(path))

    def test_relink_skips_listed_file(self):
        path = os.path.join(ROOT, "README.md")
        before = raw(path)
        self.assertEqual([], ap.relink(["README.md"], write=True))
        self.assertEqual(before, raw(path))

    def test_identity_skips_listed_file(self):
        self.assertEqual([], ap.identity_files(["README.md"]))

    def test_unlisted_file_is_not_authored(self):
        self.assertFalse(ea.is_authored("CHALLENGE.md", ROOT))


class ImpactTests(unittest.TestCase):
    def test_english_change_of_listed_file_is_review_by_hand(self):
        old = {"README.md": b"# Title\n\nOld text.\n", "CHALLENGE.md": b"# Challenge\n\nOld.\n"}
        new = {"README.md": b"# Title\n\nNew text.\n", "CHALLENGE.md": b"# Challenge\n\nNew.\n"}
        rep = impact.impact(old, new, [])
        by_path = {u["en_path"]: u for u in rep["units"]}
        self.assertEqual("review by hand", by_path["README.md"]["action"])
        self.assertNotEqual("review by hand", by_path["CHALLENGE.md"]["action"])
        self.assertFalse(any(u.startswith("README.md") for u in rep["translate_units"]))
        self.assertTrue(any(u.startswith("CHALLENGE.md") for u in rep["translate_units"]))


if __name__ == "__main__":
    unittest.main()
