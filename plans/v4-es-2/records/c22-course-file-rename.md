# Record: c22-course-file-rename

Date: 2026-12-01.

hashes-equal: yes
edition-checks: E01 to E14 ok (`python3 -I tools/edition_checks.py`)

## Renamed paths (with `git mv`)

- `docs/plan-de-estudios.md` to `docs/programa-del-curso.md`
- `lessons/plan-de-estudios/` to `lessons/programa-del-curso/` (`build.py`, `metadata.yaml`, `preliminares.md`)
- `plan-de-estudios.pdf` to `programa-del-curso.pdf`
- `plan-de-estudios.epub` to `programa-del-curso.epub`
- Test fixtures `tools/fixtures/edition/E08/{pass,fail}/lessons/plan-de-estudios/` to `.../programa-del-curso/`

The names table `translation/path-names.es.yaml` has the new names. `python3 tools/pathmap.py --write` ran while the files still had the old names (the tool reads the disk through the committed map). The files moved after that. `--check` is ok.

## Files whose text changed

- `.github/workflows/pdf-release-gate.yml` (path names only)
- `README.md`, `lessons/README.md`, `lessons/book/README.md`, `lessons/introduccion.md`
- `lessons/book/locale/es.yaml` (`curriculum_stem`, the comment, the generated `paths` block)
- `lessons/programa-del-curso/build.py` (the usage lines in the docstring only)
- `memory/edition-wording-rules.md` (one path)
- `translation/path-names.es.yaml`, `translation/path-map.yaml`, `translation/path-map-report.md`, `translation/manifest.json`
- `translation/glossary.es.yaml`: the `path_words` entry `plan de estudios` is removed. The words `programa`, `curso` are in the term `programa del curso`, so `glossary_check` accepts the name.
- `tools/inventory.py` (the names of the two Spanish outputs in `SPANISH_OUTPUTS`)
- `tools/test_catalog.py`, `test_enpath.py`, `test_pathcheck.py`, `test_pathmap.py`, `test_tooling_paths.py` (expected paths)
- `tools/fixtures/edition/E08/{pass,fail}/translation/path-map.yaml`
- `tools/apply.py`: see "Latent test failure" below.

The text of the course document did not change.

## Workflow diff (changed lines only)

```
-          python lessons/plan-de-estudios/build.py --check
+          python lessons/programa-del-curso/build.py --check
-          python lessons/plan-de-estudios/build.py --release --artifacts-dir "$artifacts" || status=1
+          python lessons/programa-del-curso/build.py --release --artifacts-dir "$artifacts" || status=1
```

## Rebuild

Two builds with `BOOK_LANG=es` into two scratch folders, with `lessons/programa-del-curso/build.py --artifacts-dir`. The scratch folders were removed afterwards. The PDF lint: 0 errors, 0 warnings, 12 pages.

| File | SHA-256 (build 1 equals build 2) |
| --- | --- |
| `programa-del-curso.pdf` | `2a8a5196e14f57c333ab38d3b6ae032ddee36908e40b64d073830d392932b5d1` |
| `programa-del-curso.epub` | `b6a9072c2e926e8d9b135e8fce6d31f0cf61c97b14c36c9c6547f4f47dd19873` |

The hashes equal those of `b01-rebuild`, so the rename did not change the output. The build 1 files were copied to the root. The old files are gone (`git mv`).

## I7 waivers

`EXC-611` and `EXC-612` stay. They are about the short form "este programa" in running prose, not about the file name. The glossary term did not change, so the reason for them stays.

## Latent test failure (fixed here)

`tools/test_enpath.py` (`ApplyIdentityAtSpanishPaths`) failed before this step. `verify --fast` runs it only when a file in `tools/` changes, so no earlier step saw it. The cause: `identity_check` in `tools/apply.py` applied the declared edition blocks a second time to a finished Spanish file. The anchors of a block are English segment ids, so they did not exist in the Spanish text. The fix: if the file already carries its blocks, apply with no blocks and require an exact round trip. The check on a file without blocks is unchanged.

## Not fixed (outside this step)

- `tools/test_glossary_check.py`: two tests (`test_path_words_do_not_reach_the_term_list`, `test_removing_a_path_word_entry_is_caught`) fail for the path words `informática` and `objetivos`. They do not involve this rename. `verify --fast` does not run them.
- `tools/test_code_inventory.py`: `src/awk/timecards.awk` lock hash differs. Not touched here.
- `lessons/book/diagrams/node_modules` was installed with `npm ci` for the build. It is untracked.

## References that stay

`plan-de-estudios` remains only in archived plans, records and steps under `plans/`, `loop/`, `review/`, the ledger `translation/source-map.jsonl`, the PO file `translation/po/README.md.po` and the old reports under `translation/`.
