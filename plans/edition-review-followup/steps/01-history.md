---
id: 01-history
status: done
depends_on: []
touches:
  - "plans/edition-review-followup/records/history.md"
  - "plans/edition-review-followup/steps/01-history.md"
lane: none
gate: test -s plans/edition-review-followup/records/history.md && grep -Fq 'translation/' plans/edition-review-followup/records/history.md && grep -iq 'human hours' plans/edition-review-followup/records/history.md && grep -iq 'batch' plans/edition-review-followup/records/history.md && git diff --check
claimed_by: ""
claimed_at: ""
evidence: "records/history.md written; ledger aggregated with a throwaway script; gate run below"
---

# Capture the production evidence while it is available

Create `records/history.md` for the case-study writer. Set the time window and commits covered. Start with Git history, `translation/ledger/`, `translation/routing.md`, `translation/pilot-calibration.md`, `translation/reviews/pilot-breakage.md`, `translation/part2/reports/` and `plans/v4-es-2/records/`. Distinguish production, later polish and plans that never ran.

Give each measurement a unit, coverage period, source, aggregation command or method, and status (measured, estimated, unavailable). Cover elapsed calendar time, human hours, requested and reported models, tokens by kind, batch requests and cost, subscription estimates and known billed charges. Commit time is a bound on activity. It cannot establish human hours. Deduplicate retries by attempt and billing records by request ID before aggregation. List overlapping sources and exclude duplicate totals.

Use project-local aggregate ledgers if available. Raw prompts, account histories, invoices and raw logs stay private. Record unknowns with the source checked and what would resolve them. Locate at least two real failures or non-converging attempts, their symptom, gate and resolution or remaining limit. Record any evidence for cheaper or more capable models succeeding or failing. An unsupported comparison is an open question.

## Resume notes

(none)
