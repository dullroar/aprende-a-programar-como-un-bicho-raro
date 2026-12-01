---
id: c08-terms
status: pending
depends_on: [c07-lesson-headings]
touches:
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - SANDBOX-SETUP.md
  - translation/po/**
  - translation/anchors.json
  - translation/exception-register.jsonl
  - translation/decisions.md
  - lessons/book/chapters.txt
  - lessons/guias-de-estudio/chapters.txt
  - lessons/book/locale/es.yaml
  - lessons/book/locale/en.yaml
  - translation/path-map.yaml
  - translation/path-names.es.yaml
  - plans/v4-es-2/steps/c08-terms.md
  - translation/edition-blocks.yaml
  - translation/**
lane: none
gate: python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: ""
---
# One term for one thing across the corpus

Finding F09. The approved and banned forms are in `translation/edition-terms.yaml` (step r01).

## Change

- For each banned form, list its places: `python3 -I tools/edition_checks.py --only E06`.
- Replace each one through its PO file. Read the sentence first. Fix the article, the gender and the number around the new term ("la función de devolución de llamada" to "la retrollamada"; "las funciones de devolución de llamada" to "las retrollamadas").
- Work in this order, one commit for each term: (1) tarjeta de horas, (2) bitácora de predicciones, (3) solucionario, (4) sistema real de registro de horas, (5) the callback term, (6) the name of the discipline, (7) objetivos.
- The callback term (decision D3): on the first use in each chapter write the term followed by "(*callback*)". Later uses have no gloss. The heading of section 13.10 and the chapter title of chapter 13 use the short term. If D3 keeps "función de devolución de llamada", then the three file names with "retrollamadas" change instead; do that with `translation/path-names.es.yaml` and `tools/pathmap.py --write` as `memory/anchors-and-links.md` says.
- The name of the discipline (decision D9): "ciencias de la computación" becomes "informática", including the chapter title "Por concepto de ciencias de la computación" (catalog key `opener_title`) and the README. Keep "cómputo" where it means the act of computing ("modelos de cómputo").
- "Clave de respuestas" is the title of a chapter: change the heading in `lessons/respuestas.md` to "Solucionario" and migrate its anchor.
- Do not replace inside code, output, identifiers, URLs or file names.

## Done when

- Check E06 passes.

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
