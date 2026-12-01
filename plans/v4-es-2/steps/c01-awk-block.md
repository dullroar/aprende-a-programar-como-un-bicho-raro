---
id: c01-awk-block
status: pending
depends_on: [u01-repin]
touches:
  - lessons/lenguajes/awk.md
  - translation/po/**
  - plans/v4-es-2/steps/c01-awk-block.md
lane: none
gate: ! grep -q 'How each program runs\|Each picture below\|Program flow of' lessons/lenguajes/awk.md && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
tier: light
claimed_by: ""
claimed_at: ""
evidence: ""
---
# Regenerate the English generated block of the AWK lesson in Spanish

Finding F01. Lines 104 to 112 of `lessons/lenguajes/awk.md` (the block `BEGIN GENERATED program-flow:languages/awk.md`) are English. Commit `c57a603` regenerated the block without the Spanish locale.

## Change

- Regenerate the generated blocks with the Spanish locale: `build.py --generate` with `BOOK_LANG=es`. Read `memory/build-and-pdf-checks.md` for the wrapper and for the warning about invariant I13.
- Compare the result with the same block of `lessons/lenguajes/m4.md` (line 95 and after), which is correct Spanish.
- If the generator changes other files, look at each diff. Keep a change only if it replaces English text by Spanish text or is a no-op. If it changes Spanish text, stop and report.

## Done when

- `awk.md` has no English heading or paragraph outside code, and check E01 passes for the whole corpus.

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
