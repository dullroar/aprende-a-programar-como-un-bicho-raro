---
id: b02-page-check
status: done
depends_on: [c02-polish-2]
touches:
  - plans/bow-es/records/b02-page-check.md
  - plans/bow-es/steps/b02-page-check.md
lane: none
gate: test -s plans/bow-es/records/b02-page-check.md && grep -q '^result: pass$' plans/bow-es/records/b02-page-check.md
agent: operator
claimed_by: operator
claimed_at: "2026-12-01T21:04:29Z"
evidence: gate passed 2026-12-01 (operator step, driver-verified)
---
# Operator: a reader with the PDF tools looks at the pages

The loop agents cannot run the PDF tools. The plan manager starts a reader that can. The reader fixes nothing and writes `plans/bow-es/records/b02-page-check.md`.

- The contents of the book: the four parts with their Spanish names, the introduction and the four maps with no number, concept chapters 1 to 10, lessons 11 to 25, chapters 26 to 29; the same numbers at the chapter headings and in the running heads.
- 20 references to a chapter number across the three PDFs, and all rows of the table "Capítulos del libro" of the guides: each opens the chapter that it names.
- The English paragraph "Prefer to read in English?": once in each PDF, near the front, formatted, with a link to the matching English document. No Spanish pointer paragraph "¿Prefieres leer en español?" in this edition.
- The rubric: the text and the table agree (five dimensions, 10 points).
- The credit: the English title in italics, "(v6)", once.
- Each item of step `c01-polish`.
- The checklist of step `b02-pdf-check` of plan `v4-es-2` (title, subtitle, no English heading or label, no text outside the page, no cut table column, readable diagram labels, the text searches).
- A fresh sample: 12 body pages of the book and 8 of the guides, all pages of the course document.
- `result: pass` or `result: fail`. It is `fail` for a wrong number in the outline, a reference that opens the wrong chapter, a missing or raw pointer paragraph, a rubric that does not add up, a checklist defect, any high finding, or an item of `c01` that is not corrected.

## Do not change

- Files outside `touches`. The `gate` command. A locked program. Any fact, number, condition or warning that the English book has at the new pin.

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
