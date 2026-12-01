---
gist: "Read me when: the Spanish edition needs a paragraph, a list or a table row that has no English segment (the credit to the English source, the license note, the house-word sentence, a note that an entry prints English words)."
---

# Edition-only blocks

## When to use one

- Use an edition block only for text that has no English segment. A PO entry is the translation of one English segment. A new paragraph cannot be a PO entry.
- Never put edition-only text inside a `msgstr`. It fails checks I2, I3, I10 and I13.
- For a changed English sentence, edit the `msgstr`. That is not an edition block.

## Format

The list is `translation/edition-blocks.yaml`. Each entry has:

- `id`: short and unique.
- `file`: the English path that keys the PO file, for example `lessons/front-matter.md`.
- `after`: the `msgctxt` of the segment that the block follows, or `start`, or `end`.
- `text`: one Markdown block with no empty line inside (a paragraph, a group of list items, a group of table rows).
- `decision`: the decision or step that allows the block.
- `reason`: one sentence in English.
- `order`: optional integer. It is needed when two entries of one file have the same `after`.

## Where the block goes

- After a segment: one empty line, then the block. The line after the segment must be empty. If it is not, `apply.py` fails.
- `start`: before the first body block, after the front matter, then one empty line.
- `end`: one empty line, then the block, after the last block that is not empty.
- The category passes of `apply.py` never change the text of a block.

## Commands

- `python3 -I tools/edition_blocks.py --check`: every entry is valid and every anchor exists in its PO file.
- `python3 -I tools/edition_blocks.py --list`: one line for each entry.
- `python3 -I tools/test_edition_blocks.py`: the tests.

## How the tools use it

- `apply.apply_text` inserts the blocks. `verify.py`, `negative.py` and the release report build the expected text with that same function. So "working file == PO applied to English" stays true.
- `invariants.check_files` removes the declared block lines from the Spanish text before it compares with the English. Only those lines are skipped. An undeclared extra paragraph still fails.
- The style lints do not read the text of a block. Read it yourself against `translation/house-style.es.md`.
- An orphan entry (its anchor is gone after a new pin) fails `edition_blocks.py --check` and `verify.py --fast` for that file.
- A block is not in any PO file, so a msgid change does not move it. After a new pin, run `--check` and fix each orphan.
- Write links in a block in the form of the working layout. `anchors.layout_text` runs on the whole file.

## Add a block

1. Find the `msgctxt` of the anchor segment in the PO file, or use `start` or `end`.
2. Add the entry to `translation/edition-blocks.yaml`.
3. Regenerate the working file from its PO (see `memory/po-edits-and-waivers.md`). The block appears.
4. Run `edition_blocks.py --check` and `verify.py --fast`.

A whole file that must differ in structure from the English file (the root `README.md`) is not a block. See `memory/edition-authored-files.md`.
