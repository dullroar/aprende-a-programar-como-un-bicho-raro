---
id: c15-course-plan
status: pending
depends_on: [c14-wikipedia-links]
touches:
  - docs/**
  - lessons/plan-de-estudios/**
  - plan-de-estudios.pdf
  - plan-de-estudios.epub
  - README.md
  - lessons/**
  - translation/path-map.yaml
  - translation/path-names.es.yaml
  - lessons/book/locale/es.yaml
  - lessons/book/locale/en.yaml
  - translation/manifest.json
  - translation/anchors.json
  - translation/po/**
  - translation/exception-register.jsonl
  - translation/decisions.md
  - plans/v4-es-2/steps/c15-course-plan.md
  - translation/edition-blocks.yaml
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
  - src/*/README.md
  - RETO.md
  - CONTRIBUTING.md
  - plans/v4-es-2/records/**
  - memory/**
lane: none
gate: ! grep -q 'L es el registro\|Uno de \[D\]\|Ejecutar cosas con seguridad' docs/*.md && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: ""
---
# The course plan: its name, the rubric letters, the table glosses and small calques

Finding F10. Decision D4.

## Change in the course document (`docs/plan-de-estudios.md` today)

- Rubric letters. "L es el registro de predicciones, C es el proyecto final y P es la revisión por pares" uses letters of English words. Use B (bitácora), F (proyecto final) and P (pares): "B es la bitácora de predicciones, F es el proyecto final y P es la revisión por pares." Change the column "Se usa en" and the paragraph after the table in the same way. Check that the counts in that paragraph still hold (four dimensions with B, seven with F).
- Weeks 9 and 10: the table cells carry a full definition in parentheses. Keep the cell short ("¿Qué recuerda una clausura? JavaScript."; "¿De quién es el siguiente turno? Eventos y retrollamadas."). Put the two definitions in one sentence under the table: "Una clausura es ... Una retrollamada es ...".
- "Uno de [D] o [F1]" becomes "[D] o [F1], a elección".
- The diagram label says "demuestra" and the `accDescr` says "prueba" for the fifth verb of the weekly cycle. Use "demuestra" in both.
- The link text "Ejecutar cosas con seguridad" becomes "Ejecutar con seguridad", the heading it points to.
- "lo que puede causar" stays as the fixed phrase of the course (it is the question of phase B), but outcome 2 reads better as "hacer una lista de los efectos que puede causar antes de ejecutarlo".
- Run `env BOOK_LANG=es python3 lessons/plan-de-estudios/build.py --check` after the edits (see `memory/edition-wording-rules.md`).

## Change of name (only if `d04-course-name` is not `keep`)

- The title "Plan de estudios" becomes the value of `d04-course-name` in the document, on its title page, in `metadata.yaml`, in the README and in every link text.
- Rename the files with `translation/path-names.es.yaml` and `python3 tools/pathmap.py --write`, as `memory/anchors-and-links.md` says: `docs/programa-del-curso.md`, `lessons/programa-del-curso/`, `programa-del-curso.pdf`, `programa-del-curso.epub`. The artifact stems are part of the edition identity: follow `memory/edition-wording-rules.md` (catalog block `identity.*`, recompute the metadata identifiers in the same commit, run `test_repo_links.py`).
- The phrase "plan de estudios" in running prose ("este plan de estudios convierte el repositorio en un semestre") becomes "este programa".

## Done when

- The rubric letters are Spanish, the build check of the course document passes, and no link is broken.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Notes from the plan manager (2026-11-30)

- The gate of this step was changed. A check of `tools/edition_checks.py` that covers the whole repository can pass only after the last step that owns it. The gate now names only the checks that can pass when this step ends.
- Still run `python3 -I tools/edition_checks.py --only <the checks in the step text>` while you work, and clear every failure that is in the files of this step. Failures in files of later steps stay.

## Resume notes

(none)
