---
id: z01-native-reader
status: pending
depends_on: [b02-pdf-check, z00-reader-package]
touches:
  - review/editors/**
  - plans/v4-es-2/records/z01-sent.md
  - lessons/preliminares.md
  - lessons/guias-de-estudio/preliminares.md
  - lessons/plan-de-estudios/preliminares.md
  - lessons/programa-del-curso/preliminares.md
  - plans/v4-es-2/steps/z01-native-reader.md
lane: none
gate: test -s review/editors/README.md && test -s plans/v4-es-2/records/z01-sent.md && grep -q '^sent-on: ' plans/v4-es-2/records/z01-sent.md
agent: operator
claimed_by: ""
claimed_at: ""
evidence: ""
---
# Operator: send the package to a native reader

Operator step, with a small agent part first. A model cannot certify that Spanish is natural or that a joke is funny. A native reader with a programming background must read the result.

## Agent part (do this, then stop and leave the step `in_progress` for the operator)

- `review/editors/README.md`, in Spanish, one page: what the book is, who it is for (advanced undergraduate and graduate students, self-taught programmers), what to read first (the course document, then the introduction, two lessons, two guides), and what to mark (the six kinds of step v01).
- `review/editors/pendientes.md`, in Spanish: every item marked `needs-native` in `plans/v4-es-2/records/c18-humor.md`, `h01-harvest.md` and `v02-fixes.md`, each with the sentence, the place, the options and one question. Include the 12 decisions of `d01` with the chosen Spanish wording, so that the reader can object.
- `review/editors/formato.md`: how to send feedback (the quote, the page, the problem, a proposal).

Note of the plan manager (2026-12-01): step `z00-reader-package` does this agent part.

## Operator part

- Send the three PDFs and the `review/editors/` folder to the reader.
- Write `plans/v4-es-2/records/z01-sent.md`: `sent-on: <date>`, `reader: <role only, no name>`.
- When the reader has finished and the feedback is applied by a later plan, add "y revisadas por personas" to the credit line on the three copyright pages (decision D6).

## Done when

- The package exists and the record says it was sent.
