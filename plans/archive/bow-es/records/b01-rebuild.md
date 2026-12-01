# Record: b01-rebuild

Date: 2026-12-01.

hashes-equal: yes
pdf-lint: pass
workflow-commands-pass: yes

## What changed

- The Mermaid CLI was installed with `npm ci --prefix lessons/book/diagrams`. The install is not tracked.
- The three documents were built two times into two scratch folders outside the repository. The first build was copied to the root.
- `.github/workflows/pdf-release-gate.yml`: the two new tests `python lessons/book/test_outline.py` and `python lessons/book/test_chapter_references.py` now run after the other `lessons/book/test_*.py` files, in the same step and with the same environment. Nothing else changed in the workflow. The English workflow at the new pin was not available in the worktree.
- `lessons/book/book.es.css`: one new rule. It is for the page that points to the English edition.
- `translation/part2/code-inventory.jsonl`: one record refreshed (`src/regex-pcre2/timecards.c`). Step `u01` moved the pin and did not refresh it. I made the file from the pinned English files (a scratch root outside the repository), as the committed file was made.

## Cause and correction: course document of 13 pages

The pointer paragraph has `break-after: page` in `book.css`. In the course document the paragraph sat alone on page 2, and the contents were on page 3. The build limit is 12 pages. The first build had 13 pages and the build stopped with "the limit is 12".

I did not change the limit or the text. The new rule in `book.es.css` removes the page break after the pointer when the Pandoc title block follows at once (this is the case in the three real documents). The pointer now shares the contents page. `book.css` stays identical to the English file. The fixture of `test_pdf_lint.py` has no contents, so it keeps its own page and the test is unchanged.

Result: the course document has 12 pages with 0 warnings. The book lost one sparse page and one warning. The study guides have 0 warnings.

## Commands

Build with the Spanish locale (a Python wrapper sets `BOOK_LANG=es`, then runs the script with `--artifacts-dir`):

- `lessons/book/build.py --release`
- `lessons/guias-de-estudio/build.py --release`
- `lessons/programa-del-curso/build.py --release`

The build runs the PDF lint (`lessons/book/lint_pdf.py` with `BOOK_LANG=es`).

## PDF lint

Result: 0 errors. Warnings (advisory):

- Book: 7 warnings. PDF-009 sparse pages 25, 200, 203, 339 and 370 (the part title pages and one page end). PDF-006 pages 166 and 167 (a vector path 5.43 pt past the right margin, one diagram).
- Study guides: 0 warnings.
- Course document: 0 warnings.

## SHA-256 (build 1 equals build 2)

| File | SHA-256 | Pages |
| --- | --- | ---: |
| `aprende-a-programar-como-un-bicho-raro.pdf` | `6d77ba96fe5bb8977c5d44843720c41cfd325a450e0c817a82d18067580be814` | 420 |
| `aprende-a-programar-como-un-bicho-raro.epub` | `a29ce507598f0bb9226e61db479f16fe05866c9bf65621c8d9176cc1a473aab1` | n/a |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf` | `a7223da1fdd5376d24d191cb5e33b5cb354a9b47eb496b1e07ddf96a5cce4100` | 245 |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.epub` | `155bbd7c4055157302990ea5cede90f1e888824ab6b7e7e34a16bca7c11afb39` | n/a |
| `programa-del-curso.pdf` | `e71bba6e176b1f841cd0d69354b31400b09aa2f09b6793c80a02d2357d23e599` | 12 |
| `programa-del-curso.epub` | `1f5e4bcacf63d3fcf9910112ba55404280ebf4c9edbd5009aade23c520f34dcc` | n/a |

## Tests

- `lessons/book/test_*.py` (the workflow list, with `BOOK_LANG=es`): all pass, with and without the English clone. Skips: `test_cs.py` 6, `test_study_guides.py` 33, `test_curriculum.py` 16 (they need tools that this shell does not have).
- `python3 -m unittest discover -s tools -p 'test_*.py'`: 1634 tests ran. Failures: 3, all in `plans/archive/adopt-ralph/tools-test-baseline.txt` (`test_negative.Cli.test_default_run_is_ok`, `test_negative.RealFixtures.test_run_all_is_clean`, `test_negative.RealFixtures.test_the_control_is_clean`). One more failure was new: `test_code_inventory.RealRepo` (stale record for `timecards.c`). It is corrected, and the test passes now.

## Workflow commands

| Workflow | Command | With clone | With clone hidden |
| --- | --- | --- | --- |
| pdf-release | `build.py --check` (book, guides, course) | pass | pass |
| pdf-release | `test_cs`, `test_study_guides`, `test_curriculum`, `test_editorial`, `test_repo_links`, `test_repo_identity` | pass | pass |
| pdf-release | `test_outline`, `test_chapter_references` (new in this step) | pass | pass |
| pdf-release | `build.py --check-diagrams` | pass (79 diagrams) | not run (does not read the clone) |
| pdf-release | `test_pdf_lint.py` | pass (22 tests) | pass |
| pdf-release | `--release` for the three documents | pass | not run (the build does not read the clone) |
| pdf-release | install step (`apt-get`, `pip`, `npm ci`, browser download) | not run here: root and network | same |
| controls | `python3 -I tools/verify.py --fast` | pass | pass |
| context | `python3 scripts/secret_guard.py --tracked` | pass | not run |
| controls | `deterministic_controls check` | not run here: the package is not installed | same |
| sandbox-gate | all commands | not run here: needs Docker, a pull request and Windows | same |

The clone was hidden with a temporary change of `english_clone_path` in `loop/CONFIG.yaml`. The change is reverted and not committed.

## Exercise verifier

`bash lessons/tools/verify-exercises.sh A1`: 4 passed, 0 failed. The full run was not done in this step.

## Other checks

`edition_checks.py`, `humor_register.py --check`, `lock_code.py --verify`, `pathmap.py --check`, `build_indexes.py --check`, `verify.py --fast` and `secret_guard.py --tracked`: pass.
