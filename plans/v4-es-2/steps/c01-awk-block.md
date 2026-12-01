---
id: c01-awk-block
status: done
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
evidence: "2026-11-30: gate with new scope passes (grep finds 0 English strings in awk.md; verify.py --fast OK; secret_guard 0 findings; git diff --check clean). awk.md was already Spanish from commit d76dc72."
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

2026-11-30: F01 is already fixed in `lessons/lenguajes/awk.md`. Commit `d76dc72` (u01-repin) regenerated the block in Spanish. The grep part of the gate passes. No file change was needed.

The gate still fails at `edition_checks.py --only E01`. It reports 9 failures, all outside `touches`:
- `CONTRIBUTING.md` lines 83, 94, 99, 110, 112 (English headings and lead-ins).
- `README.md` line 4 ("Index of languages").
- `lessons/guias-de-estudio/conceptos/diseno-comparativo-de-maquinas.md` lines 29, 30, 32 (lead-ins).

`r02-baseline.md` assigns these to step c21. Fix them there, then run the gate here again. Status stays `in_progress`.

2026-11-30 (second run): I checked again. The result is the same: 9 E01 failures, all outside `touches`. No change to `awk.md` is needed. This step is blocked until c21 fixes those files.

2026-11-30 (third run): Same result. 9 E01 failures, all in `CONTRIBUTING.md`, `README.md` and `diseno-comparativo-de-maquinas.md`. They are outside `touches`. `awk.md` is correct. Blocked on c21. Do not guess.
