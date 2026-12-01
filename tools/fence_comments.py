#!/usr/bin/env python3
"""fence_comments: Spanish comments in example code that the book itself wrote (step c17, finding F13 f).

Run me when: a comment in a fenced example is English and the book wrote it (not a locked source file, not program output).

The list is `translation/fence-comments.json`: one object, English comment text -> Spanish comment text. The text is the
comment from its marker to the end of the line (`-- Haskell: ...`, `# a scratch folder`). Rules:

  * `apply.py` replaces each listed English comment inside a fenced block by the Spanish text. Code, spacing and marker stay.
  * Check I13 maps the Spanish text back to the English text, so a fence still equals the English fence except for the listed comments.
  * A comment that is not on the list stays as it is. Program output is never listed.
"""
import json
import os
import re

# A listed text that starts with a comment marker is a comment: it runs to the end of the line.
COMMENT_START = re.compile(r"^(?:#|//|--|;|⍝|<-|%|\(\*|\{-|/\*|REM )")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PATH = os.path.join("translation", "fence-comments.json")

_cache = {}


def load(root=ROOT):
    """The mapping English -> Spanish, empty when the file does not exist."""
    if root not in _cache:
        try:
            with open(os.path.join(root, PATH), encoding="utf-8") as fh:
                _cache[root] = json.load(fh)
        except OSError:
            _cache[root] = {}
    return _cache[root]


def to_spanish(line, root=ROOT):
    """`line` with each listed English comment replaced by its Spanish text."""
    for en, es in load(root).items():
        if en in line:
            line = line.replace(en, es)
    return line


def to_english(line, root=ROOT):
    """`line` with each listed Spanish comment mapped back to its English text (for the fence comparison).

    A listed comment runs from its marker to the end of the line. Only that tail is mapped, and only when the marker
    stands at the start of the line or after a space. The code part of the line stays as it is, so a change of the
    code part (even a copy of the Spanish text inside it) is not masked (step k05, item 7).
    """
    for en, es in load(root).items():
        if not COMMENT_START.match(en):
            # A placeholder of a command (`<your copy>`) or a whole line of text: it may stand anywhere (step c24).
            line = line.replace(es, en)
            continue
        body = line.rstrip()
        if body.endswith(es):
            head = body[: len(body) - len(es)]
            if head == "" or head[-1] in " \t":
                line = head + en + line[len(body):]
    return line
