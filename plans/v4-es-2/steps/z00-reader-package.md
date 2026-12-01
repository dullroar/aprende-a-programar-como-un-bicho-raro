---
id: z00-reader-package
status: done
depends_on: [b02-pdf-check]
touches:
  - review/editors/**
  - plans/v4-es-2/records/z00-reader-package.md
  - plans/v4-es-2/steps/z00-reader-package.md
lane: none
gate: test -s review/editors/README.md && test -s review/editors/pendientes.md && test -s review/editors/formato.md && test -s plans/v4-es-2/records/z00-reader-package.md && grep -q 'Programa del curso' review/editors/README.md && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T17:18:11Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Write the package for the native reader

This is the agent part of step `z01-native-reader` (read that step file). `z01` is an operator step, so no agent runs it. This step writes the three files. The owner then sends them with the three PDFs.

## Change

Write in Spanish, in the voice of the edition (clear, direct, a little dry humor is welcome, no personal data, no names of people except the two authors that the credit line of the book names).

- `review/editors/README.md`, one page: what the book is; who it is for (advanced undergraduate and graduate students, self-taught programmers); the three documents and their file names (`aprende-a-programar-como-un-bicho-raro.pdf`, `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf`, `programa-del-curso.pdf`); what to read first (the "Programa del curso", then the introduction, two lessons, two guides); what to mark (the six kinds of the brief in `plans/v4-es-2/steps/v01-cold-read.md`); that the text was translated and adapted with language models and that the reader is the first person to read it whole; about how long a first pass takes.
- `review/editors/pendientes.md`: the open questions for the reader. Each item has the sentence, the place (document and section; a page number if a record gives it), the options and one question. Sources:
  - every item marked `needs-native` in `plans/v4-es-2/records/c18-humor.md`, `plans/v4-es-2/records/h01-harvest.md` and `plans/v4-es-2/records/v02-fixes.md`;
  - the section "Left for the native reader" and the medium findings of `plans/v4-es-2/records/b02-pdf-check.md` (the cross-reference titles X1, the taste items such as "escuchador", "ticks" and "tics", "tiradas", "ansioso (eager)");
  - the low findings of `review/cold-read-2026-12-01.md` that `plans/v4-es-2/records/v02-fixes.md` marks `left`;
  - the 12 decisions of `plans/v4-es-2/records/d01-decisions.md`, each with the chosen Spanish wording and one sentence that says what it replaced, so that the reader can object. Include the loanword rules for *callout* and *thunk* (the notes of the plan manager in `plans/v4-es-2/steps/v02-cold-read-fixes.md`).
  - one item for the frame "Úsalo cuando / Evítalo cuando" and one for the runs of very short sentences (the "Overall" section of `plans/v4-es-2/records/v01-cold-read.md`).
- `review/editors/formato.md`: how to send feedback: the quote, the document and the page, the problem (one of the six kinds), a proposal. Give one filled example. Say that a plain text file or a marked PDF are both fine.
- `plans/v4-es-2/records/z00-reader-package.md` (in English): the count of items in `pendientes.md` by source.

## Do not change

- Files outside `touches`. Any text of the book.

## Record

Fill the record file. The driver sets the status.

## Resume notes

(none)
