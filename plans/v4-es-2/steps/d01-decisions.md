---
id: d01-decisions
status: done
depends_on: []
touches:
  - plans/v4-es-2/records/d01-decisions.md
  - plans/v4-es-2/steps/d01-decisions.md
lane: none
gate: grep -Eq '^approved-on: 20[0-9]{2}-[0-9]{2}-[0-9]{2}' plans/v4-es-2/records/d01-decisions.md && test "$(grep -c '^d[0-9][0-9]-[a-z-]*: .' plans/v4-es-2/records/d01-decisions.md)" -ge 13
agent: operator
claimed_by: operator
claimed_at: "2026-12-01T01:44:09Z"
evidence: gate passed 2026-12-01 (operator step, driver-verified)
---
# Operator: approve or change the 12 decisions on Spanish wording

Operator step. The driver checks the gate and does not start an agent. It takes about 20 minutes.

The record `plans/v4-es-2/records/d01-decisions.md` is already filled with the recommended answers. Each Spanish wording has an English back-translation.

## Change

- Read each decision. Change a `dNN-...:` line if you want another answer.
- Write the date on the line `approved-on:`.
- Commit the file.

## Done when

- The record has 13 answer lines and a date.
