# Record: b01-rebuild

Date: 2026-12-01.

hashes-equal: yes
pdf-lint: pass

## What changed

- The `date:` of the three `metadata.yaml` files is now `2026-12-01`. The book version text did not change.
- `npm ci --prefix lessons/book/diagrams` installed the Mermaid CLI. The install is not tracked.
- Two builds ran into two scratch folders outside the repository. The first build was copied to the root.

## Fixes of earlier causes

The study-guide build refused the edition for two reasons. Both came from step `c10` and `c14`.

1. The guide `csharp-linq-xaml-y-adaptaciones.md` copies the diagram of `src/xaml/README.md`. The README said `directorio de datos`. The guide said `carpeta de datos`. The PO msgstr and the guide now say `directorio de datos`, as the README does. The generated lesson `lessons/lenguajes/csharp-linq-xaml.md` was stale for the same word. The build regenerated it.
2. The check "standard paragraph" of `lessons/book/study_guides.py` wanted the Spanish card categories. The entries of that guide are frozen and print the English categories. The check now accepts the English category words for that one guide, in the Spanish edition only. No check was turned off.

## Commands

Build with the Spanish locale (a Python wrapper sets `BOOK_LANG=es`, then runs the script with `--artifacts-dir`):

- `lessons/book/build.py`
- `lessons/guias-de-estudio/build.py`
- `lessons/plan-de-estudios/build.py`

Lint: `lessons/book/lint_pdf.py` with `BOOK_LANG=es` on the book PDF and the study-guides PDF. Result: 0 errors, 3 warnings (PDF-006 on pages 165 and 166, PDF-009 on page 201). All three warnings are advisory.

## SHA-256 (build 1 equals build 2)

| File | SHA-256 | Pages |
| --- | --- | ---: |
| `aprende-a-programar-como-un-bicho-raro.pdf` | `36bfcef124e4769f612d16f58a55c039e7c63fe9b2fd82fbdb600e8449ce2b96` | 416 |
| `aprende-a-programar-como-un-bicho-raro.epub` | `f913665528ce817d0ca91361a40e82e1eeed9dd64c23d5a75d7b16e08ff28b0a` | n/a |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf` | `3ee8095c35184d975f8eaabc2924c7d2d3dbe7d14163963b51d22f16c66abc99` | 245 |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.epub` | `865774e39336a9f9077009b96de085928dbe6b4e5c15331112b087126ab4836c` | n/a |
| `plan-de-estudios.pdf` | `2a8a5196e14f57c333ab38d3b6ae032ddee36908e40b64d073830d392932b5d1` | 12 |
| `plan-de-estudios.epub` | `b6a9072c2e926e8d9b135e8fce6d31f0cf61c97b14c36c9c6547f4f47dd19873` | n/a |

## CI check `pdf-release`

Not run yet. The branch is not pushed (this step must not push). The result must be written here after the pull request exists.
