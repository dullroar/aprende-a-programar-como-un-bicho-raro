---
id: v02-cold-read-fixes
status: pending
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
evidence: ""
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

## Resume notes

(none)
