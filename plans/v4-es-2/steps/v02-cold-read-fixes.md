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

## Resume notes

(none)
