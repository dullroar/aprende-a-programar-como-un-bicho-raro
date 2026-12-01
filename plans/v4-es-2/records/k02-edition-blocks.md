# Record: k02-edition-blocks

## Design (10 lines)

1. One list, `translation/edition-blocks.yaml`, holds all text that only the Spanish edition has. It is empty now.
2. `tools/edition_blocks.py` loads and checks the list. `--check` and `--list` are the commands.
3. An entry has `id`, `file`, `after`, `text`, `decision`, `reason`, and an optional `order`.
4. `after` is a segment id (`msgctxt`), `start` or `end`.
5. `segment.Segmentation.reassemble` has a new argument `extra`. It adds lines after a segment, before the body or after the last block.
6. `apply.apply_text` builds marker lines from the list. It fills them with the block text after the category passes. So the category passes never rewrite a block.
7. Every tool that builds "PO applied to English" calls `apply_text`. It gets the blocks for free: `verify.py`, `negative.py`, `release_report.py`, `breakage_pilot.py` and the `--relink` path.
8. `invariants.check_files` calls `edition_blocks.strip_blocks` on the Spanish text. It removes exactly the lines that apply inserted.
9. `verify.check_file` reports an orphan anchor as I16. `verify.route` runs `edition_blocks.py --check` when the list or the tool is touched.
10. A block after a segment needs an empty line after that segment. Without it, `apply.py` fails. This keeps insert and strip exact inverses.

## Files changed

- New: `tools/edition_blocks.py`, `tools/test_edition_blocks.py`, `tools/fixtures/edition-blocks/` (`doc.md`, `blocks.yaml`), `translation/edition-blocks.yaml`, `memory/edition-only-blocks.md`.
- Changed: `tools/segment.py` (`reassemble(extra=)`), `tools/apply.py`, `tools/invariants.py`, `tools/verify.py`, `tools/test_verify.py`, `memory/po-edits-and-waivers.md`, `memory/AGENTS.md` (generated).
- The tooling allowlist needed no row: the tool files are not tooling files in the sense of check I13.

## Checks that now exclude declared blocks

- `invariants.check_files` (called by `verify.check_file`): the lines of a declared block are removed from the Spanish text before I5, I6, I13 (block structure and inline code), I4 (links), I2, I11 and the prose lint. This one call covers every check of the finished file.
- `check_po` and the segment checks work on PO entries. A block is not a PO entry, so they have nothing to exclude.
- `I16` (file equals PO applied) needs no exclusion. Both sides are built by `apply_text`, so the block is on both sides.
- No check is disabled for a whole file. An undeclared extra paragraph still fails (test `test_declared_block_passes_and_undeclared_fails`).

## Limit

- The Spanish style lints (sentence length, banned terms, glossary) do not read the text of a block. The block lines are removed before `prose_lint.file_hits`. `edition_checks.py` reads the whole working file, so its checks do see a block. A later step must read each block against the house style.
- `anchors.layout_text` runs on the whole file, so a link in a block is rewritten like other links. Write links in a block in the working layout.

## Tests

- `python3 -I tools/test_edition_blocks.py`: 23 tests, all pass. Cases: block after a segment appears once; apply twice gives the same text; `start` (also after front matter) and `end`; two blocks at one place keep `order`; an anchor without an empty line after it fails; an unknown anchor fails; the category pass leaves the block text; strip is the exact inverse; orphan anchor, missing PO, duplicate id, same place without `order`, missing field and empty line in `text` fail `--check`; the finished-file check passes with a declared block and fails for the same text when it is not declared; a file with no entry (or another file's entry) is byte for byte the same.
- `test_apply` (48), `test_invariants` (151) and `test_verify` (36): pass.
- `tools/test_verify.py` change: the end-to-end test ran `verify.py --fast --files README.md` and expected exit 0. At HEAD, before this step, it fails: `README.md` has I7 findings for `callback` and `computer-science`, since step r01 changed those terms. The test now uses `lessons/indice.md`, which has no such finding. The test checks that `--fast` runs end to end. It does not check the content of one file. Step c03 fixes README.

## Empty list: same bytes as before

- Scratch script (kept outside the repository) ran over every authored file that has a PO file and a working file: 212 files. For each file it applied the PO with the shipped list and with no list (`blocks=[]`), and compared with the working file through `anchors.layout_text`.
- Result: 212 same, 0 different. The test suite also proves it: `test_no_entry_is_byte_identical`.

## Full tool suite against the baseline

- `python3 -m unittest discover -s tools -p "test_*.py"`: 1511 tests, 15 failures, 5 errors, 2 skipped.
- The 15 tests of `plans/archive/adopt-ralph/tools-test-baseline.txt` fail as before. Five more tests fail: `test_code_inventory` (1), `test_glossary_check` (2), `test_humor_register` (2). They fail the same way at the HEAD of this branch without my changes (checked with the changes set aside: 1488 tests, the same five). So there is no new failure from this step. They are not in the baseline file, and the gate of this step does not run them.
