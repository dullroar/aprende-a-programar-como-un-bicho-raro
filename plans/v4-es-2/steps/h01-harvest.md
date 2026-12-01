---
id: h01-harvest
status: done
depends_on: [d02-open-work, c19-openers]
touches:
  - review/**
  - translation/reviews/**
  - translation/source-issues.md
  - plans/v4-es-2/records/h01-harvest.md
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - SANDBOX-SETUP.md
  - translation/po/**
  - translation/anchors.json
  - translation/exception-register.jsonl
  - translation/decisions.md
  - plans/v4-es-2/steps/h01-harvest.md
  - translation/**
  - tools/**
  - plans/v4-es-2/records/**
  - memory/**
lane: none
gate: test -s plans/v4-es-2/records/h01-harvest.md && grep -q '^open-after-triage: 0$' plans/v4-es-2/records/h01-harvest.md && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
tier: light
claimed_by: ""
claimed_at: ""
evidence: "gate (record, open-after-triage: 0, verify.py --fast OK 25 checks, secret_guard --tracked, git diff --check) passed 2026-12-01; 46 findings decided: 6 fixed, 9 stale, 19 rejected, 12 needs-native"
---
# Triage the findings of the paid batch pilot that are still open

The archived plan paid for batch reviews. Some of their findings were never decided. This step uses them as leads. It needs no batch job.

## Inputs

- `review/findings-2026-11-24.jsonl` and `translation/review-decisions-2026-11-24-openai-batch.md` (present only if step d02 merged the review branch): 45 minor findings and 1 suggestion from `gpt-6.1-terra` are not triaged.
- The 226 collected results of pilot wave W0 are outside the repository, in `~/repo-work/aprende-a-programar-como-un-bicho-raro/v4-es-1b/batch/`. They include replies of a second OpenAI model. Most of the pilot packets hold planted faults, so a reply mostly finds the plants. If the folder exists and `tools/jury_ingest.py` can read the replies, ingest them as the earlier session did for the first model. If not, skip this input and say so.
- If neither input exists, write `open-after-triage: 0` and `inputs: none` in the record and finish.

## Change

- For each open finding: open the current Spanish file and the English source. The packets are older than the text, so a finding can be stale.
- Decide: `fixed` (correct it now through the PO file), `stale` (the text already differs), `rejected` (the Spanish is right; say why), `source-issue` (the English is wrong; add a row to `translation/source-issues.md`), or `needs-native` (taste; list it for step z01).
- A finding that only found a planted fault is `rejected` with the reason "canary".
- `plans/v4-es-2/records/h01-harvest.md`: the count of each decision, the line `open-after-triage: 0`, and the list of `needs-native` items.

## Done when

- No finding is undecided.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
