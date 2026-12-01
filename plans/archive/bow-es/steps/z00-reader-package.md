---
id: z00-reader-package
status: done
depends_on: [b02-page-check]
touches:
  - review/editors/**
  - plans/bow-es/records/z00-reader-package.md
  - plans/bow-es/steps/z00-reader-package.md
lane: none
gate: test -s plans/bow-es/records/z00-reader-package.md && grep -q 'Parte I' review/editors/README.md && ! grep -q 'cuatro dimensiones' review/editors/pendientes.md && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T21:07:36Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Bring the package for the native reader up to date

The package in `review/editors/` (three files, in Spanish) was written before this plan. The book now has parts and new chapter numbers, the PDFs have new page counts, and some open questions are closed.

## Change

- `review/editors/README.md`: the page counts of the three PDFs (read them from `plans/bow-es/records/b01-rebuild.md`), the short reading route with the new chapter numbers and part names, and one sentence that says that the English original is one click away (the paragraph "Prefer to read in English?" near the front of each document).
- `review/editors/pendientes.md`: remove each item that this plan closed (read `plans/bow-es/records/c01-polish.md`, `plans/bow-es/records/u01-repin.md` and `plans/bow-es/records/b02-page-check.md`): the rubric arithmetic, the cross-reference titles, the chapter numbers of the guides, and the others that the records name. Keep the taste questions and the decisions of the owner. Add the findings that `plans/bow-es/records/b02-page-check.md` leaves for the reader. Correct each page number that a record gives; where no record gives the new page, name the chapter and the section and remove the page number.
- `review/editors/formato.md`: check that its example still names a real page.
- Write in the voice of the edition. No personal data. No names of people except the two authors of the credit line.
- `plans/bow-es/records/z00-reader-package.md` (in English): the items removed, kept and added, by count.

## Do not change

- Files outside `touches`. The `gate` command. A locked program. Any fact, number, condition or warning that the English book has at the new pin.

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
