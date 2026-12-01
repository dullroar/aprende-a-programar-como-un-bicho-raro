---
id: v02-cold-read-fixes
status: done
depends_on: [v01-cold-read]
touches:
  - "**"
  - plans/v4-es-2/steps/v02-cold-read-fixes.md
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - plans/v4-es-2/records/**
  - memory/**
lane: none
gate: test -s plans/v4-es-2/records/v02-fixes.md && grep -q '^open-high: 0$' plans/v4-es-2/records/v02-fixes.md && grep -q '^hashes-equal: yes$' plans/v4-es-2/records/v02-fixes.md && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "gate command run 2026-12-01: record v02-fixes.md (open-high 0, hashes-equal yes), edition_checks E01-E16 ok, verify --fast ok, secret_guard --tracked 0 findings, git diff --check clean. 45 findings fixed, 9 source issues (SI-040 to SI-048), 12 left with a reason."
---
# Fix the accepted findings of the cold read and rebuild

## Change

- For each row of `review/cold-read-<date>.md`: find the quote in the Spanish sources and the PO files (the page number is only a hint; search for the quote). Open the English.
- Decide: `fixed`, `rejected` (say why), `source-issue` (the English is at fault: add a row to `translation/source-issues.md`), or `needs-native` (taste: for step z01).
- Fix every `high` finding that is not rejected. Fix `medium` and `low` findings where the fix is one sentence. A finding that asks for a new rule (a term, a heading form) also gets a row in `translation/edition-terms.yaml`, so that check E06 keeps it fixed.
- Rebuild the three PDFs and EPUBs as in step b01 (two builds, equal hashes, PDF lint) and commit them.
- `plans/v4-es-2/records/v02-fixes.md`: the count of each decision, `open-high: 0`, `hashes-equal: yes`, and the list of `needs-native` items.

## Done when

- No high finding is open and the artifacts are rebuilt.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Notes from the plan manager (2026-12-01)

This step also corrects the findings of the second page check of the PDFs: `plans/v4-es-2/records/b02-pdf-check-second.md` (result: fail). Read it in full. Correct N1 to N11, F13, F15 and F16 with these decisions:

- **N1 (high)**: the seven worksheet questions on the page "La hoja de trabajo" of the study guides print in English. Find their source (a locale key, a generated block or a guide source) and make them Spanish, with the same wording that the guides use elsewhere for the same seven questions.
- **N2**: the three English summary lines in the C# guide are text of the guide, not program output. Translate them. Keep the code names (`q.Sum()`, `q.ToList()`).
- **N3, "callout"**: it is the name of a PCRE2 feature. Keep the word, in italics, and gloss it at the first use in each chapter, lesson and guide: "*callout* (llamada de salida)". In a heading, write it in italics with no gloss. Add the rule to `translation/edition-terms.yaml` and the glossary.
- **N4 and F16, "thunk"**: keep the word, in italics, and gloss it at the first use in each chapter, lesson and guide: "*thunk* (cómputo diferido)". A diagram label says "Crear *thunks*" without the marks (labels do not render Markdown): write "Crear thunks (cómputos diferidos)" there.
- **N5 and F15**: "es conocimiento aprovechado por accidente" becomes "se aprovecha por accidente" where it names the class "accidentally exploited". Use the one Spanish name of that class that the concept chapters define, everywhere.
- **N6**: placeholders in commands that the book wrote are Spanish: `<tu-carpeta>`, `<tu-copia>`, `src/<entrada>`. Do not change a locked file or a command that a script reads.
- **F13**: the frame line that crosses a diagram label. Correct it if the cause is the label length or the diagram source. If it needs a change of the diagram tool, leave it and say so.
- **N7 to N11**: correct each one that is a clear improvement.

Extend the edition checks where one rule can catch a class of these defects (for example an English question sentence in a generated block), with a test.

A third page check (step `b02`) runs after this step.

### The cold read (added 2026-12-01)

The cold read is `review/cold-read-2026-12-01.md` (66 findings: 3 high, 21 medium, 42 low) with the record `plans/v4-es-2/records/v01-cold-read.md`. Rules for this step:

- **A finding where the Spanish is at fault** (the reader says so, or the English does not have the defect): correct it. All high and medium findings of this kind must be closed. Correct each low finding that is a clear improvement.
- **A finding that the English source also has** (the reader marked 7; for example CR-01 the rubric arithmetic, CR-05 the chapter numbers in the guides, CR-11, CR-12 and CR-13 the assurance labels): do not change a fact, a number or a label in the Spanish. Add a row to `translation/source-issues.md` for each one that is not there yet (CR-01 may be SI-040), with the quote and the page. Such a finding is then closed for this edition, and it does not count in `open-high`. Exception: a cross-reference or a chapter number that is wrong only because the Spanish book numbers its chapters differently is a fault of the edition, and you correct it.
- **CR-02 and CR-03 (high)**: `regex-pcre2` is a frozen family. Its pattern and its subject string are English (`Meetings|Coding|Debugging|Learning`). The guides must show the real text of `src/regex-pcre2/timecards.c`, with the note of decision D11. `pcre2grep` is a different family: open its source to see what it reads. Then find every other place where an earlier step put Spanish card names into the code or the output of a frozen family (the 10 families are in "Shared facts" of the plan), and correct each one. Extend check E09 or add a check, with a test: a line that quotes a frozen family must agree with the source of that family.
- **CR-07, CR-06, CR-09, CR-08, CR-10** (meaning changed in translation): compare with the English sentence and correct the Spanish.
- **CR-14 and CR-15** (possible technical errors): you have no network. Compare with the English text and with the program in `src/`. If the Spanish says what the English says, log a source issue with the doubt. Do not guess.
- **CR-16, CR-17** (English left in a table and in the entry index), **CR-21** (the concept index sorts accented words last: use a Spanish collation key in the generator), **CR-23, CR-24** (titles of exercises and cross-references differ between the book, the answer key and the guides: make one form).
- **CR-20**, the frame "Úsalo cuando / Evítalo cuando": read each use. Where the Spanish says the opposite of the English intent, correct it.
- The record `plans/v4-es-2/records/v02-fixes.md` has one row for each finding of the cold read and of the second page check: `fixed`, `source-issue SI-NNN`, or `left` with a reason.

This step is large. Work in this order: the high findings, the medium findings of the cold read, the second page check (N1 to N11), then the low findings. Commit after each group. If you cannot finish in one session, write exact "Resume notes" and commit; the next session continues.

## Resume notes

The step is done. The 12 findings that stay `left` and the items for the native reader are in `plans/v4-es-2/records/v02-fixes.md`. The step b02 (third page check) must look again at: the diagram label "Crear thunks (diferidos)", the callout and thunk glosses, and the guide page that quotes `regex-pcre2`.
