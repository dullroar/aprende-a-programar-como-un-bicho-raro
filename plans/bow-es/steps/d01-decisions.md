---
id: d01-decisions
status: pending
depends_on: []
touches:
  - plans/bow-es/records/d01-decisions.md
  - plans/bow-es/steps/d01-decisions.md
lane: none
gate: grep -Eq '^approved-on: 20[0-9]{2}-[0-9]{2}-[0-9]{2}' plans/bow-es/records/d01-decisions.md && test "$(grep -c '^d0[0-9]-[a-z0-9-]*: .' plans/bow-es/records/d01-decisions.md)" -ge 10
agent: operator
claimed_by: ""
claimed_at: ""
evidence: ""
---
# Operator: the decisions of the owner

The owner gave the decisions on 2026-12-01. They are in `plans/bow-es/records/d01-decisions.md`. The driver checks the file.

## Do not change

- Files outside `touches`. The `gate` command. A locked program. Any fact, number, condition or warning that the English book has at the new pin.

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
