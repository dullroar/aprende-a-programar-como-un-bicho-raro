# Record of step 12b-deps-repin

old-pin: 17b5785d1d43c4e10f8ec55412597ecb57667e19
new-pin: 29a2d0e50ee2ade69de06b8e319b7c73155e2c69
English-book-version: v6 (unchanged)
changed-units: 5
translated-units: 0
reused-units: all other segments (their Spanish stays byte for byte)
fuzzy-left: 0

## What the numbers mean

- A unit is one PO segment. Five segments changed in the English text between the two pins. The edition already had the right Spanish for each of them, so no new translation was needed. The five `msgstr` values stay byte for byte. `tools/translate.py` was not run, because no segment is empty or fuzzy.
- The five changed segments (all are the name of the page "By solution pattern", which the English made singular in English pull request 65):
  - `lessons/book/VERSIONS.md`: one segment (the list of figures).
  - `lessons/cs-source/index.md`: one segment.
  - `lessons/study-guides/concepts/comparative-machine-design.md`: three segments.
- The Spanish of these segments already says "Por patrón de solución" (singular). The glossary and the page title agree. So the Spanish files did not change. `tools/apply.py FILE --write` gives the same text as before for every changed file.
- Two segments of the guide `comparative-machine-design.md` have waivers (EXC-291, I7 on "Límites del alcance"; EXC-295, I12 on a list of link titles). Their segment ids changed with the English text. Both rows were re-keyed to the new ids. EXC-295 now says 33 words (it was 32, the English added the word "By").
- The English changes in `lessons/study-guides/languages/regex-engines-and-sed.md` (`\|` in a table cell) and `src/cmake/README.md` (`\|` in a table cell) change only code spans. The segments keep their ids. The edition files already had the escaped pipe.

## Changed English files (15 files, from `changed-files.txt`)

Taken as they are (frozen family `src/RustChallenge1`, and one requirements file):

- `src/RustChallenge1/Cargo.toml` and `src/RustChallenge1/Cargo.lock`. Both were equal to the English at the old pin. They are now equal to the English at the new pin. `translation/locked-code.sha256` has the new hashes (`lock_code.py --write`, then `--verify` passes).
- `lessons/book/requirements-pdf-lint.txt`: `Pillow==13.0.0`.

Taken through the PO files (see above): `lessons/book/VERSIONS.md`, `lessons/cs-source/index.md`, `lessons/study-guides/concepts/comparative-machine-design.md`, `lessons/study-guides/languages/regex-engines-and-sed.md`, `src/cmake/README.md`. `lessons/cs/README.md` is a generated page (`lessons/informatica/README.md`). `build.py --generate` (language `es`) gives the same file as before.

Tooling and workflow:

- `lessons/book/test_cs.py`: one assertion message changed to "By solution pattern page" (the English change).
- `.github/workflows/pdf-release-gate.yml`: the new line `python lessons/book/test_diagrams.py` is taken. The line `python lessons/book/test_document_links.py` is NOT taken. That test fails in this edition before this step (it looks for the English heading "C2. Make the constraint real" in the Spanish answer key; two errors, the same two as in the record of the last pin move). Adding it would break the workflow of this edition. The other differences of the edition stay (branch, `BOOK_LANG`, `requirements-es.txt`, Spanish folder names). The English edit of `test_outline.py` and `test_chapter_references.py` lines was already in the workflow.

Not taken: the four English PDF and EPUB files (the edition does not keep them).

Not changed: `requirements-es.txt` (it names no version that the English changed).

Rebuilt with the tools: `translation/source.json` and `loop/CONFIG.yaml` (the pin), `translation/manifest.json` and `translation/source-map.jsonl` (`impact.py` functions on the English tree at the new pin without `plans/`, `.agents/`, `.claude/`, `scripts/prit*` and `docs/prit.md`), `translation/anchors.json` (`anchors.py --generate`; no change). `edition_authored.py --check` is OK, so no authored hash needed a refresh. No code patch needed a refresh.

## One row for each alert cause

| Cause | Before | After | Decision | Reason | Evidence |
| --- | --- | --- | --- | --- | --- |
| Pillow | 12.2.0 | 13.0.0 | fixed | Development-only: it writes the preview images of `lint_pdf.py`. No demo of the book needs 12.2.0. The English checked for a deliberate pin before the change. | English commit `29a2d0e50ee2ade69de06b8e319b7c73155e2c69` (English pull request 66). The English CI built and linted the PDFs with 13.0.0. Here: `test_pdf_lint.py` ran 22 tests, 21 pass. The one that fails needs the Mermaid CLI, which this sandbox does not have (see "What I could not run"). The Python environment still has Pillow 12.2.0. |
| rand | 0.8.5 | 0.8.6 | fixed | One unseeded call in the Rust demo. It is not a lesson about a version fault. | Same English commit. The English tests pass on Rust 1.75. The Rust demo has no `check.sh`, so `sandbox/run.sh src/RustChallenge1` does not cover it. The evidence is the English run. |
| glib | 0.19.9 | 0.20.12 | fixed | `gtk4` moves from 0.8.2 to 0.9.7 in `Cargo.toml` and that moves `glib`. No source change. `rust-version` stays 1.75. The lock keeps older versions of six transitive crates so that the entry builds on 1.75. | Same English commit. The English ran the demo in its container before and after: same window, same three rows. This edition did not run the Rust container (the notes of the plan manager say not to). |

No alert is retained. No alert is closed by a local change to a frozen file.

Alerts close on GitHub only when this branch reaches the default branch. Before that, the 58 alerts stay open. Dependabot pull requests 2 and 3 were not closed or merged. The owner closes them.

## What I could not run (sandbox)

- The Mermaid CLI (`mmdc`) and Chromium are not installed in this sandbox. `verify.py --fast --since f780ee9b` therefore reports I23 ("cannot render") on every file that has a diagram. This is not related to this step. Where it could check the text, it reports no other finding: the two real findings (I7 and I12 of `comparative-machine-design.md`) were fixed by the waiver re-key above, and the check of that file then reports only I23. The plan manager must run `verify.py --fast` and `test_pdf_lint.py` where `mmdc` is on `PATH`.
- `weasyprint` is not installed here either, so no PDF was built.
- `bash sandbox/run.sh src/RustChallenge1` was not run (the entry has no `check.sh`).
- `pip` was not run. The Python environment still has Pillow 12.2.0. The plan manager updates it after this step.

## What I ran

- `python3 -I tools/edition_checks.py`: E01 to E20 ok.
- `python3 -I tools/humor_register.py --check`: OK.
- `python3 -I tools/lock_code.py --verify`: 229 frozen files match, and the English clone agrees.
- `python3 tools/pathmap.py --check`: ok.
- `python3 scripts/build_indexes.py --check`: ok.
- `python3 plans/edition-review-followup/check_transcript.py`: the sample matches.
- `python3 -I tools/edition_authored.py --check`: OK.
- `lessons/book/test_cs.py` (language `es`): 51 tests, OK (6 skipped, English layer only). `test_diagrams.py`: 35 tests, OK (8 skipped).

## Commands (order)

Pin in `translation/source.json` and `loop/CONFIG.yaml`; copy the three frozen and requirements files from the English tree at the new pin; `lock_code.py --write`; a scratch script (outside the tracked files) re-keyed the five PO files by the English text and carried each `msgstr` over; `apply.py FILE --write` for the five files (no change in the Spanish text); the two waiver ids; `build.py --generate`; `anchors.py --generate`; the manifest and the source map; then the checks above.
