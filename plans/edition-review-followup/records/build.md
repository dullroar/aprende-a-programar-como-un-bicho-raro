# Record of step 13-build

Date: 2026-12-02. Edition: v6 (¡Aprende a programar como un bicho raro! v6).

This is the second build. The first build passed, then the closing check found six defects. Step `15-repairs` fixed the Events README and its copies. This build starts from the repaired text. It replaces the first record.

This build runs before the instructor review (step 12). The owner decided that the plan continues while the instructor response is pending. If step 12 changes text, the plan manager schedules a new build.

## Versions

- Python 3.12.3, Node v24.15.0, WeasyPrint 70.0, PyMuPDF (used by the PDF lint).
- mermaid-cli 12.2.0, Google Chrome for Testing (chrome-headless-shell) 147.0.7727.15 (the pin in the workflow).
- Pandoc from the system package.

## Set-up

- `npm ci --ignore-scripts` in `lessons/book/diagrams` (no change to `package.json`).
- The pinned browser from the first build was reused from a scratch folder outside the repository. `MERMAID_CHROME` points to it and `MERMAID_NO_SANDBOX=1` is set, as in the workflow.
- All commands ran with `BOOK_LANG=es` and `PYTHONDONTWRITEBYTECODE=1`.
- A first run of the source checks without `MERMAID_CHROME` used a different Chrome (159). Those results were discarded. All checks were run again with the pinned browser.

## Commands and results

Same commands as `.github/workflows/pdf-release-gate.yml`. All passed.

1. Source checks: `python3 lessons/book/build.py --check`, `python3 lessons/guias-de-estudio/build.py --check`, `python3 lessons/programa-del-curso/build.py --check`. Metadata ok, generated files up to date, links ok. The root README note ("says nothing; update it to 40 challenges in 29 languages") is an existing informational note. It is not an error.
2. Editorial tests (each run as a script): `test_cs.py` (51 ok, 6 skipped), `test_study_guides.py` (70 ok, 33 skipped), `test_curriculum.py` (38 ok, 16 skipped), `test_editorial.py` (39 ok), `test_repo_links.py` (25 ok), `test_repo_identity.py` (4 ok), `test_outline.py` (9 ok), `test_chapter_references.py` (3 ok), `test_diagrams.py` (35 ok). The skipped tests run in the English layer by design.
3. Mermaid render gate: `python3 lessons/book/build.py --check-diagrams`. Passed: 79 diagrams, all fit a page at 70% scale or more.
4. PDF lint fixtures: `python3 lessons/book/test_pdf_lint.py`. 22 tests ok. The "MuPDF error: cannot find XObject resource" lines are expected output from a fixture.
5. Release builds with `--release --artifacts-dir`, once for each builder, in two distinct empty scratch folders (`lessons/book/out/pdf-lint/run2-a` and `run2-b`, untracked).

## PDF lint results (identical in both passes)

- Book PDF: 420 pages scanned, 10/10 content sentinels, 0 errors, 7 warnings. The warnings are PDF-009 sparse pages 25, 200, 203, 339 and 370 (part openers and a section end) and PDF-006 on pages 166 and 167 (one vector path 5.43 pt past the right margin). None is an error.
- Guides PDF: 245 pages, 6/6 sentinels, 0 errors, 0 warnings.
- Course PDF: 12 pages, 0 errors, 0 warnings.

## Two-pass comparison (SHA-256)

Each pair has the same hash in pass A and pass B.

| File | Pass A = pass B |
| --- | --- |
| aprende-a-programar-como-un-bicho-raro.pdf | match |
| aprende-a-programar-como-un-bicho-raro.epub | match |
| aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf | match |
| aprende-a-programar-como-un-bicho-raro-guias-de-estudio.epub | match |
| programa-del-curso.pdf | match |
| programa-del-curso.epub | match |

two-builds-match: yes

Pass A products were copied to the repository root. The six root hashes are in `artifacts.sha256`. No generated Markdown source was stale, so no content step needed a repair.

## Visual check

Pages were rendered from the final PDFs and read.

- Changed chapter: book page 386 (JavaScript Events lab, steps 3 and 4 and the acceptance criteria). The Spanish text reads well. The commands wrap with continuation arrows. No overflow.
- Chapter transcript: book page 187 (section 10.3, "Lee una traza"). The turn markers and the Spanish notes show in full. The page ends early because the next figure moves to the next page. This is normal layout.
- Guide: guide page 120 (section 10.5, "Traza una ejecución"). The table and the script-log blocks render in full. The log text stays in English on purpose, and the guide says so.

## Not done

No upload, no tag and no release. The English repository is unchanged.
