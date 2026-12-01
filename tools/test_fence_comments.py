#!/usr/bin/env python3
"""Tests for tools/fence_comments.py (plan v4-es-2, step k05, item 7).
Run: python3 -I tools/test_fence_comments.py"""
import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fence_comments  # noqa: E402


class ToEnglishTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.makedirs(os.path.join(self.tmp.name, "translation"))
        with open(os.path.join(self.tmp.name, fence_comments.PATH), "w", encoding="utf-8") as fh:
            json.dump({"# a scratch folder": "# una carpeta temporal"}, fh)
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def test_comment_at_line_start_maps_back(self):
        self.assertEqual(fence_comments.to_english("# una carpeta temporal", self.root), "# a scratch folder")

    def test_comment_after_code_maps_back(self):
        got = fence_comments.to_english("mkdir work   # una carpeta temporal", self.root)
        self.assertEqual(got, "mkdir work   # a scratch folder")

    def test_trailing_space_is_kept(self):
        self.assertEqual(fence_comments.to_english("ls # una carpeta temporal  ", self.root), "ls # a scratch folder  ")

    def test_spanish_text_inside_the_code_part_is_not_mapped(self):
        # A changed code part must not be masked: the Spanish text sits in a string, not after the marker.
        line = 'echo "# una carpeta temporal" # una carpeta temporal'
        self.assertEqual(fence_comments.to_english(line, self.root), 'echo "# una carpeta temporal" # a scratch folder')
        only_code = 'echo "# una carpeta temporal" && ls'
        self.assertEqual(fence_comments.to_english(only_code, self.root), only_code)

    def test_text_that_is_not_a_tail_stays(self):
        line = "# una carpeta temporal, y algo mas"
        self.assertEqual(fence_comments.to_english(line, self.root), line)

    def test_placeholder_maps_back_inside_a_line(self):
        # Step c24: a listed text that is not a comment (a placeholder such as `<your copy>`) may stand anywhere.
        path = os.path.join(self.tmp.name, fence_comments.PATH)
        with open(path, "w", encoding="utf-8") as fh:
            json.dump({"<your copy>": "<tu-copia>"}, fh)
        line = "run.ps1 <tu-copia> -RunArgs strict.xaml"
        self.assertEqual(fence_comments.to_english(line, self.root), "run.ps1 <your copy> -RunArgs strict.xaml")

    def test_marker_must_follow_a_space(self):
        line = "x=1# una carpeta temporal"
        self.assertEqual(fence_comments.to_english(line, self.root), line)


if __name__ == "__main__":
    unittest.main()
