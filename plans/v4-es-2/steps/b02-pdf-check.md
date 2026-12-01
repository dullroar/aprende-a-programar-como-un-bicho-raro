---
id: b02-pdf-check
status: done
depends_on: [c24-last-findings]
touches:
  - plans/v4-es-2/records/b02-pdf-check.md
  - plans/v4-es-2/steps/b02-pdf-check.md
lane: none
gate: test -s plans/v4-es-2/records/b02-pdf-check.md && grep -q '^result: pass$' plans/v4-es-2/records/b02-pdf-check.md
agent: operator
claimed_by: operator
claimed_at: "2026-12-01T17:15:39Z"
evidence: gate passed 2026-12-01 (operator step, driver-verified)
---
# Look at the title pages, the contents and 12 sample pages of each PDF

A build that passes can still print a wrong page. This step looks at the pages.

## Change

- For each of the three PDFs: convert the title page, the copyright page, the contents pages and 12 body pages to images (`pdftoppm -r 60 -png`). Choose the body pages so that they include: one page with a diagram, one with a wide table, one with a long code block, the first page of a lesson, a page of the index (book), a trace table (guides), the week table and the rubric (course document).
- Look at each image. Check: the title and subtitle are the decided ones; the credit to the English book is there; the contents use one form for each recurring heading; no English heading or label; no text outside the page; no table column cut; diagram labels readable.
- Convert each PDF to text (`pdftotext -layout`) and search it: `grep -c "Meetings"` (only the allowed frozen-family places), `grep -n "How each program\|Regular expressions\|Each picture"` (none), `grep -c "Learn Programming the Weird Way"` (at least 1 in each).
- Do not fix anything in this step. If a check fails, write `result: fail` and the list, and set the step `blocked` with the name of the step that owns the defect.
- `plans/v4-es-2/records/b02-pdf-check.md`: the pages you looked at, each check and its result, and `result: pass|fail`.

## Notes from the plan manager (2026-12-01)

- The loop agents cannot run the PDF tools, so this is now an operator step: the plan manager starts a reader with those tools and puts the record on the plan branch. The driver runs the gate.
- The first check is `plans/v4-es-2/records/b02-pdf-check-first.md` (result: fail). Step `c23-pdf-findings` corrects it. This step then checks the new PDFs, and checks each finding of the first record again.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

Blocked, no work done on the checks. This session runs in "don't ask" mode and denied every Bash call, even a single `pdfinfo`. The step needs `pdftoppm` and `pdftotext`, and no other tool can render or search the PDFs.

Second attempt: `git status` and `ls` ran, but `pdfinfo` and `pdftotext` were denied (don't ask mode). The three PDFs exist in the repository root. Still no check done.

What remains: run the whole step (images of the pages, the text checks, the record file `plans/v4-es-2/records/b02-pdf-check.md`) in a session where Bash is allowed. The three PDFs are in the repository root (rebuilt by b01).
