---
id: k02-edition-blocks
status: done
depends_on: [c01-awk-block]
touches:
  - tools/**
  - translation/edition-blocks.yaml
  - translation/tooling-allowlist.txt
  - memory/edition-only-blocks.md
  - memory/po-edits-and-waivers.md
  - memory/AGENTS.md
  - plans/v4-es-2/records/k02-edition-blocks.md
  - plans/v4-es-2/steps/k02-edition-blocks.md
lane: none
gate: python3 -I tools/test_edition_blocks.py && python3 -I tools/edition_blocks.py --check && python3 -I tools/test_apply.py && python3 -I tools/test_invariants.py && python3 -I tools/test_verify.py && test -s memory/edition-only-blocks.md && test -s plans/v4-es-2/records/k02-edition-blocks.md && python3 scripts/build_indexes.py --check && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T03:33:01Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Let the tools carry text that only the Spanish edition has

Step `c02` stopped: the edition needs text that the English source does not have, and the PO workflow has no place for it. A PO entry is the translation of one English segment. A paragraph with no English segment cannot be a PO entry. A raw block inside a `msgstr` fails checks I2, I3, I10 and I13.

The edition needs such text in these places (later steps write the text; this step builds only the mechanism):

- The credit to the English source and the note about the license, on the copyright page of the three documents (`c02`).
- One line in `lessons/book/VERSIONS.md` (`c02`).
- The house-word sentence in the introduction (`c06`).
- The sentence "Esta entrada imprime las categorías en inglés." in chapters that show the output of a frozen family (`c09`).

## Change

Design rule: one small, declared, checked list of edition-only blocks. No silent edits. The mechanism must be the same code path for "apply" and for "verify", so that the check "working file == PO applied to English" stays true.

- `translation/edition-blocks.yaml` (new, tracked). A list. Each entry has: `id` (short, unique), `file` (the English path that keys the PO file, for example `lessons/front-matter.md`), `after` (the id of the segment after which the block goes, as the PO file names it; or the words `start` or `end`), `text` (one Markdown block: a paragraph, a list item group or a table row group; it can have inline code and links), `decision` (the decision line or step that allows it, for example `d06-credit`), `reason` (one sentence in English). Start the file with an empty list and a header comment that gives the format.
- `tools/edition_blocks.py` (new, standard library plus PyYAML, run as `python3 -I tools/edition_blocks.py`). It loads and validates the list. `--check`: exit 0 only if every entry is valid, every `file` has a PO file, every `after` names a segment that exists in that PO file (or is `start` or `end`), and no two entries have the same `id` or the same `file` and `after` with no order. `--list`: print one line for each entry. It also gives the function that other tools import to insert the blocks into an applied text.
- `tools/apply.py`: after it applies the PO to the English text, it inserts the edition blocks of that file. Use the function of `tools/edition_blocks.py`. A block goes after the end of its anchor segment, with one empty line before and after. The result must be the same on each run.
- The checks that compare the finished file with the English (`tools/invariants.py`, `tools/verify.py`, and any tool that rebuilds "PO applied to English", for example `tools/regen_po.py` or `tools/anchors.py` if they exist and are affected): they must build the expected text with the same function, and they must not count an edition block as a difference from the English (structure checks I1, I2, I13 and others that compare block counts, digits or signs with the English). Read the code to find every place. Do not disable a check for the whole file. Exclude only the lines of the declared blocks.
- The Spanish style lints (sentence length, banned terms, glossary) still run on the text of an edition block, if the code makes that possible without a large change. If it is not possible, say so in the record.
- An orphan entry (its anchor segment is gone, for example after a new pin) is an error of `--check` and of `verify.py --fast` when the list or the file is touched.
- `tools/verify.py`: when `translation/edition-blocks.yaml` or `tools/edition_blocks.py` is touched, run `tools/test_edition_blocks.py` and `edition_blocks.py --check`. Follow how the other tool files are registered there.
- `tools/test_edition_blocks.py` (new): tests with small fixtures (put them under `tools/fixtures/edition-blocks/`). At least: a block after a segment appears once in the applied text; apply twice gives the same text; `start` and `end` work; an orphan anchor fails `--check`; a duplicate `id` fails; the finished-file check passes with a declared block and fails with the same text when it is NOT declared (the negative case); a file with no entry is unchanged byte for byte.
- If the tooling allowlist (`translation/tooling-allowlist.txt`) must name the new or changed tool files, add them there.
- `memory/edition-only-blocks.md` (new, with the `gist:` front matter that the other memory files have: "Read me when: ..."): when to use an edition block, the format, the commands, and the rule "never put edition-only text inside a msgstr". Add one line to `memory/po-edits-and-waivers.md` that points to it. Run `python3 scripts/build_indexes.py`.
- `plans/v4-es-2/records/k02-edition-blocks.md`: the design in 10 lines, the files changed, each check that now excludes declared blocks, the test results, and the result of the full tool test suite compared with `plans/archive/adopt-ralph/tools-test-baseline.txt` (no new failure).

## Done when

- The gate passes, the list is empty, and with an empty list every existing file applies to the same bytes as before (prove it: run `python3 -I tools/apply.py` in its check mode, or the release check of "working file == PO applied to English", on at least 10 files, and write the result in the record).

## Do not change

- Any Spanish text, any PO file, any file under `lessons/`, `docs/` or `src/`. The `gate` command. The meaning of an existing check for text that is not a declared block.

## Record

Fill the record file. The driver sets the status.
If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
