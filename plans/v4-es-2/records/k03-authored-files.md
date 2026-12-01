# k03-authored-files: record

## Design

1. `translation/edition-authored.yaml` lists the files that the edition writes itself. First entry: `README.md`.
2. Each entry has `file`, `english`, `english_sha256`, `decision` and `reason`.
3. `tools/edition_authored.py` has `--check`, `--accept FILE` and `--list`. `--accept` edits only the hash line.
4. `edition_authored.is_authored(rel, root)` is the one function that answers "does the edition write this file?". It accepts the file path or the English key.
5. A listed file is not compared with the English file or with its PO file. Its PO file stays as a record and the tools ignore it.
6. `verify.py` calls `authored_problems()` for a listed file. It runs the Spanish lints and the hash check.
7. `invariants.check_authored()` holds the lints that need one text only.
8. `apply.py` never writes a listed file. `--write`, `--relink` and `--identity` skip it and say so.
9. `impact.py` reports a change of the English file as "review by hand" and makes no translation unit.
10. `translate.py`, `plan_tasks.py`, `jury_packet.py` and `release_report.py` skip a listed file.

## Files changed

- New: `translation/edition-authored.yaml`, `tools/edition_authored.py`, `tools/test_edition_authored.py`, `tools/fixtures/edition-authored/` (4 files), `memory/edition-authored-files.md`.
- Changed: `tools/verify.py`, `tools/invariants.py`, `tools/apply.py`, `tools/impact.py`, `tools/translate.py`, `tools/plan_tasks.py`, `tools/jury_packet.py`, `tools/release_report.py`.
- Changed: `memory/po-edits-and-waivers.md`, `memory/edition-only-blocks.md` (one line each), `memory/AGENTS.md` (generated).
- Not changed: the text of `README.md`, any PO file, the meaning of a check for a file that is not listed.

## Checks that a listed file skips

- I16: the file equals the PO applied to the English text; orphan, stale, missing, fuzzy and untranslated PO entries; the edition-block orphan check.
- I1 round trip against the English text, I2 (protected tokens against the English), I4 (link destinations), I5 (fences), I6 (front matter), I13 against the English text, I11 (bold spans).
- Every per-segment check (I7 to I15), because there is no PO entry.
- `apply.py` identity check and relink.

## Checks that still run on a listed file

- The file exists.
- I13 card categories (one form, approved spelling).
- I7 banned forms of `translation/edition-terms.yaml` (body lines for scope `prose`, heading lines for scope `heading`) and the banned phrases that need no English trigger. The glossary bans a term only where the English uses it, so the glossary bans are not used here.
- I23 diagram edge labels, I24 one gloss per file, I26 closed fences and table shape.
- The hash of the English file (`I16` message with the `--accept` command).
- `tools/edition_authored.py --check` runs when the list or the tool is touched (`verify.route`).

Note: `python3 -I tools/verify.py --fast --files README.md` passes. The two old terms ("ciencias de la computación", "funciones de devolución de llamada") are not in the present `README.md`, so no text change was needed.

## Test results

- `tools/test_edition_authored.py`: 21 tests, OK. They cover: a listed file with free Spanish text passes; the same file not listed fails (no PO file); a changed English hash fails `--check` and `verify`; `--accept` repairs it; `apply.py` does not write a listed file; `impact.py` says "review by hand"; a file that is not listed behaves as before.
- `test_apply` (55), `test_invariants` (153), `test_verify` (36), `test_edition_blocks` (23): OK.
- Full suite: `python3 -m unittest discover -s tools -p 'test_*.py'` ran 1545 tests (the baseline minimum is 1441). The failing tests are the same as in a clean checkout of the parent commit, which ran 1524 tests. The failing tests are all in `plans/archive/adopt-ralph/tools-test-baseline.txt` or fail the same way at the parent commit (anchors, breakage_pilot, code_inventory, enpath, glossary_check, humor_register, negative, pathcheck, pathmap). No new failure.
