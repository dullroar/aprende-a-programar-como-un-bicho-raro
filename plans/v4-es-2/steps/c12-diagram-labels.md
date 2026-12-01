---
id: c12-diagram-labels
status: done
depends_on: [c11-exercises-verify]
touches:
  - src/*/README.md
  - lessons/**
  - docs/**
  - translation/po/**
  - translation/anchors.json
  - translation/exception-register.jsonl
  - translation/decisions.md
  - plans/v4-es-2/steps/c12-diagram-labels.md
  - translation/edition-blocks.yaml
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
lane: none
gate: python3 -I tools/edition_checks.py --only E10 && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
tier: light
claimed_by: claude sonnet
claimed_at: "2026-12-01T13:51:34Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# One form for decision labels and terms in diagrams

Finding F14.

## Change

- Decision edges: "Sí" and "No" with a capital. Today 47 edges say "sí" or "no", 26 say "true" or "false", 3 say "yes". Keep `true` and `false` only where the node shows a literal value of the code (for example a Forth flag or a C# `bool`), and list each kept label in the allow list of `tools/edition_checks.py` with a reason.
- `lessons/guias-de-estudio/lenguajes/forth.md` and `src/forth-weird/README.md`: "posición de análisis" becomes "posición de lectura" in the diagram labels and the `accDescr` (the glossary term for Forth `>in`).
- In one diagram, node labels use one verb form. The standard is the present indicative with the program as the subject ("extrae las horas, las suma al total"). Fix the Forth diagram that mixes "extraer, sumar, incrementar" with "Imprime".
- "Distancia de vuelta al ancla Y bandera": the operator is the Forth word `and`. Write "Distancia de vuelta al ancla `and` bandera" if the label allows code, or "combinada con la bandera".
- A guide copies its diagrams from the entry README. Change the README first, then run `tools/sync_guide_diagrams.py`. Follow `memory/mermaid-labels.md` and `memory/study-guide-diagrams.md` (render check, 8.4 pt floor, edit labels and `accDescr` together).

## Done when

- Check E10 passes and every changed diagram renders.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
