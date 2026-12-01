---
id: c03-readme
status: done
depends_on: [c02-identity, k03-authored-files]
touches:
  - README.md
  - translation/po/README.md.po
  - plans/v4-es-2/steps/c03-readme.md
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
lane: none
gate: ! grep -q 'curriculum\.pdf\|curriculum\.epub\|weirder\|docs/curriculum.md\|stacked-bar-charts.md\|tarjetas de tiempo' README.md && python3 -I tools/edition_checks.py --only E02 && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
tier: light
claimed_by: ""
claimed_at: ""
evidence: "2026-12-01: the gate command passes (no old terms in README.md; E02 ok; verify --fast OK; secret_guard 0 findings; git diff --check clean). README.md links to the Spanish files, has the edition sentence, 'ed, más raro', 'tarjetas de horas', and a Spanish repository map with real paths."
---
# README: links to the Spanish files, the results table, the repository map

Findings F02, F13 (b, c), F09 (a).

## Change

- The course-plan links `([PDF](curriculum.pdf), [EPUB](curriculum.epub))` go to the Spanish files: `plan-de-estudios.pdf` and `plan-de-estudios.epub`. (Step c15 renames them if decision D4 says so.)
- Add links to the Spanish book and study-guide files next to the mention of the lessons: `aprende-a-programar-como-un-bicho-raro.pdf`, `.epub`, `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf`, `.epub`. Check how the English README links its own files and use the same place.
- Results table: "ed, weirder" becomes "ed, más raro", like the other rows.
- Section "Estructura del repositorio": translate every comment after `#` into Spanish. Correct every path to the path that exists in this repository (`docs/plan-de-estudios.md`, `docs/graficos-de-barras-apiladas.md`, `RETO.md`). Check each path with `test -e`.
- "tarjetas de tiempo" becomes "tarjetas de horas".
- Add one sentence near the top, after the first paragraph: "Esta es la edición en español de [*Learn Programming the Weird Way!*](https://github.com/dullroar/learn-programming-the-weird-way)."

## Done when

- Every local link of the README has a target, and the README has no English sentence outside code and output.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Notes from the plan manager (2026-11-30)

- The root `README.md` is now a file that the edition writes itself (step `k03-authored-files`). Read `memory/edition-authored-files.md`. Edit `README.md` directly, in Spanish. The PO file of the README is no longer used. Items 1 to 4 of the earlier resume notes are solved by this: write the correct links, the sentence that says what this edition is (with the credit to the English book and a link to it), and a Spanish repository map with the real paths.
- Keep every fact, command and warning that the English README has. Keep the structure where it helps the reader. Correct the old terms ("informática", "retrollamada") while you are there.
- The voice: a Spanish speaker wrote this. Keep the humor.

## Resume notes

(none)
