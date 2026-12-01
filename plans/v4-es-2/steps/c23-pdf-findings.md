---
id: c23-pdf-findings
status: done
depends_on: [c22-course-file-rename]
touches:
  - "*.pdf"
  - "*.epub"
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - translation/**
  - tools/**
  - memory/**
  - plans/v4-es-2/records/**
  - plans/v4-es-2/steps/c23-pdf-findings.md
lane: none
gate: test -s plans/v4-es-2/records/c23-pdf-findings.md && grep -q '^hashes-equal: yes$' plans/v4-es-2/records/c23-pdf-findings.md && grep -q '^open-high: 0$' plans/v4-es-2/records/c23-pdf-findings.md && grep -rq 'solo demostración' lessons/introduccion.md && test "$(pdftotext -layout aprende-a-programar-como-un-bicho-raro.pdf - | grep -c 'la tarjeta Meetings\|category=Meetings\|total=Meetings')" -eq 0 && test "$(pdftotext -layout aprende-a-programar-como-un-bicho-raro.pdf - | grep -c '`LICENSE`')" -eq 0 && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T15:44:39Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Correct what the page check of the PDFs found

A reader looked at the pages of the three PDFs. The record is `plans/v4-es-2/records/b02-pdf-check-first.md`. Its result is `fail`. Read it in full: it has each finding with the PDF, the page and the exact text. The checks of the repository did not catch these defects, because they are in program listings, in table values, in diagram labels and in the print layer. This step corrects them at the source and builds the PDFs again.

You cannot run the PDF tools in your shell. The driver can: the gate of this step searches the text of the book PDF. Work from the sources. To find the source of a printed line, search the Spanish Markdown and the PO files for its text.

## Change

Each item names the finding of the record.

1. **F5, card names in English where the program prints Spanish** (book: the ed, Lisp, Haskell and tar lessons; guides: the first guide, ModernChallenge1 prose). The 30 localized families print `Reuniones`, `Programación`, `Depuración`, `Aprendizaje`. Every listing, sample output, command and sentence that shows what a localized family reads or prints must use those words, and must agree with the program in `src/`. Open the program and its demo data to see the real text. For the 10 frozen families the English words stay, with the note of decision D11. ModernChallenge1 is a frozen family: its prose says the Spanish names and its literal output stays English, with the note. Then find out why check E09 did not see these lines (code spans, fenced blocks, allow list) and extend the check with a test so that it sees them, without false alarms for the frozen families.
2. **F4, table values in English** (book page 78: `eager`, `lazy`, `deferred` in the column "Evaluación"). Use the Spanish terms of the glossary and of `translation/edition-terms.yaml`, with the English term in parentheses and italics on first use if the glossary says so. Search the concept sources for other table values in English prose words and correct them the same way. Identifiers and keywords of a language stay.
3. **F7, the APL quad `⎕` (U+2395) prints as an empty box.** The APL listings cannot be read. Find the font stack of code in the PDF build (the style sheet under `lessons/book/`). Add a fallback font that is installed on this machine and has U+2395 and the other APL glyphs the entries use (check with `python3` and `fontTools`, which the virtualenv has; `DejaVu Sans Mono` is a likely candidate). The CI workflow must have the same font: if the workflow installs fonts by package, write the package name in the record; do not change the workflow here. Check after the build that the glyph is in an embedded font: use `python3` with `pymupdf` (in the virtualenv) to read the fonts and the glyphs of one APL page.
4. **F1, F2, F3, the credit block.** The credit and the license note print raw Markdown (backticks and asterisks), repeat one sentence, and stand on the contents page. The cause is in how an edition block is rendered in the front matter. Make the block render as formatted text. Say the sentence about the binding license once. Put the credit on the copyright page of each document. The course document has no copyright page: give its credit a place before the contents, as the book has.
5. **F6, raw Markdown in diagram labels and captions** (backticks and asterisks printed as characters). Mermaid labels do not render Markdown. Remove the marks in the labels (follow `memory/mermaid-labels.md`). Search all diagrams, not only the pages of the record.
6. **F8, English comments in code that the book wrote.** The record lists pages and examples. Translate the comments of example code that the book wrote for teaching. Do not change a listing that is copied from a locked program of `src/` (those are localized by `tools/loc_apply.py` or are frozen): for those, check whether the family is localized, and if the comment is English in a localized family, say so in the record. Find out why check E13 did not see these lines and extend it with a test.
7. **F9, the gloss of `DEMO ONLY`** (decision D2): each of the three documents says once, at the first use, that `DEMO ONLY` means "solo demostración".
8. **F17, two humor wordings of decision D10** (c: "SQLite es pura plomería."; e: "Pst, oye, tú"). The record says that neither the old nor the new wording is in a PDF. Find where each line is (the root `README.md` has the heading of e) and make it the decided wording.
9. **F10 and the other low findings**: correct each one that is a clear improvement. Leave the others and say why in the record.
10. **F12 is not a defect.** Decision D7 is the subtitle of the book. The study guides and the course document keep their own subtitle lines. Write that in the record.
11. **F11** is done by step `c22`. Check that the README links are right now.
12. Build the three documents again with the Spanish locale, two times into two scratch folders, and compare the hashes (the method of `plans/v4-es-2/records/b01-rebuild.md`). Copy the results to the root.

`plans/v4-es-2/records/c23-pdf-findings.md`: one row for each finding F1 to F17 (what you changed, where, or why not), the tool and check changes with their tests, `hashes-equal: yes|no`, and `open-high: N` (the number of high findings F4, F5, F7 that are not corrected).

## Done when

- The gate passes, every high finding is corrected, and each medium finding is corrected or has a reason.

## Do not change

- Any fact, number, condition or warning. A locked program. The workflow.

## Record

Fill the record file. The driver sets the status.
If you cannot finish, write "Resume notes" below and commit. This step is large: commit after each item.

## Resume notes

(none)
