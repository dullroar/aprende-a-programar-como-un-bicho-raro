# Production history register for the case study

Written by step 01-history for the writer of `CASE-STUDY.md`. This file lists sources and measurements. It does not draw conclusions. Role names only. No raw prompts, invoices or account data are copied here.

## Window and scope

- Window: 2026-11-19 to 2026-12-01 (calendar days, local time of the commits).
- Commits covered: `570a7d9b` (bootstrap, 2026-11-19) to `62eb8dfc` (plan for this follow-up, 2026-12-01). The count is 584 commits on the branch at the start of this step.
- Elapsed calendar time: about 13 days (status: measured, from the first and last commit dates).
- Production: translation of the pinned English source (ledger, parts 2 and 3, audits, PDF gates). Evidence: `translation/`, `loop/queue/` history.
- Later polish: plan `v4-es-2` (`plans/v4-es-2/records/`) and the English v6 follow-up commit `f780ee9b` (PR #11).
- Plans that never ran: this plan (`edition-review-followup`) starts after the window. Plan `v4-es-1b` is named in `translation/review-decisions-2026-11-24-openai-batch.md` as the owner of a batch tool. This step did not find that tool run. `loop/ralph.sh` is the old loop and stays stopped (`loop/STOP`).

## Measurement register

| Measurement | Unit | Coverage | Source | Method | Status |
| --- | --- | --- | --- | --- | --- |
| Elapsed calendar time | days | 2026-11-19 to 2026-12-01 | Git history | `git log --reverse --format='%h %cI %s'`, first and last lines | measured |
| Commit count | commits | same | Git history | `git rev-list --count HEAD` (584) | measured |
| Active days | days | same | Git history | `git log --format=%cs`, then count the distinct dates. Commits exist on 11-19 to 11-24, 11-30 and 12-01. | measured (bound only) |
| Human hours | hours | whole window | none | Commit time bounds activity. It cannot give human hours. No timesheet or session log is tracked. The owner can estimate hours from memory or from local editor and terminal history. | unavailable |
| Segment ledger rows | rows | 2026-11-20 to 2026-12-01 | `translation/ledger/v4-es.0-rc1.jsonl` | One JSON object per line. 10172 rows, all `kind` = `segment`. The translator picks a PO by file and an entry by ID, so the unit is the pair `(file, segment_id)`. There are 9039 such units, so 1133 rows are repeat attempts of a unit. There are 8519 distinct ID strings, but 191 IDs occur in more than one file (for example `s-bc9ccbb685ed-0000` in both Forth READMEs). The old figure of 1653 (10172 minus 8519) counts 520 first occurrences in other files as repeats. Do not use 8519 or 1653 as a count of segments or retries. Command: see `records/repairs.md`, R2. | measured (ledger rows; these are ledger states, not proof about the finished text) |
| Rows by day | rows | same | same | Group by the first 10 characters of `ts`: 11-20 1002, 11-21 7176, 11-22 1744, 12-01 250 | measured |
| Rows by tier | rows | same | same | T2 6239, T1 3534, T3 399 | measured |
| Rows by status | rows | same | same | All 10172 rows: `accepted` 8398, `needs-revision` 1774. Latest row for each `(file, segment_id)` (latest `ts`): `accepted` 8343, `needs-revision` 696, total 9039. No unit has two statuses at its latest `ts`. The `round` field is 0 on every row, so a retry shows as a new row for the same unit, not as a higher round. These are ledger states at the last row, not a check of the finished text. | measured |
| Models recorded (ledger `translator_model`) | rows | same | same | `anthropic/sonnet` 3595, `openai/codex-agent` 2401, `anthropic/claude-sonnet-5-5` 2365, `github-copilot/agent` 1475, `openai/gpt-6.1-terra` 173, `claude/sonnet-5-5` 134, `codex/gpt-6.1-terra` 23, `openai/codex-gpt-6.1-terra` 6 | measured (these are reported labels) |
| Requested model | label | whole window | `loop.yaml`, `loop/queue/**/*.jsonl`, step files | The ledger holds the reported label only. Compare it with the request in the queue records. Several labels name one family (`claude/sonnet-5-5`, `anthropic/claude-sonnet-5-5`). Do not add them as different models without a check. | unavailable in the ledger; open question |
| Tokens by kind | tokens | rows with a `tokens` field | ledger `tokens` field | Sum `input` and `output` per `translator_model`. Only `anthropic/sonnet` rows carry tokens: input 6904, output 2040444. The tiny input count suggests the field is not a full billing count (cache and prompt tokens are absent). Cache read and write tokens are not recorded. | measured for one label; otherwise unavailable |
| Batch requests (OpenAI review) | requests | 2026-11-24 | `translation/review-decisions-2026-11-24-openai-batch.md` | One batch, 56 requests, all status 200, model `gpt-6.1-terra`. 17 replies were empty and were sent again by hand (32000 output tokens, low reasoning effort). The 17 retries are separate requests. Count them apart from the 56 to avoid a double count. | measured (count); retry count measured |
| Batch cost | currency | 2026-11-24 | provider billing page (private) | Not tracked. Deduplicate by request ID before a sum. Hidden reasoning tokens on the 17 empty replies were billed as output. | unavailable; owner can read it from the provider usage page |
| Subscription estimate | currency | whole window | none tracked | Seat fees are flat. A per-run share is an estimate that needs the plan price, the usage share and the window. No input in the repository. | unavailable (estimate not made) |
| Known billed charges | currency | whole window | none tracked | Invoices stay private. The owner can give totals for the case study. | unavailable |
| Driver-reported spend (checkpoint) | USD | iterations up to 274 | `loop/STATE.md` (line "Budget") | USD 112.6405 of a USD 150 budget. Codex session cost is not in it. The release report `translation/releases/v4-es.0-rc1-report.md` rounds the same figure to USD 112.64 and says Codex cost is unavailable. Count this figure once. | measured (driver-reported; partial: no Codex) |
| Pilot iterations 416 to 419 (S4) | USD, seconds | iterations 416 to 419 | `translation/part2/pilot-measurements.md` | Four iterations: 0.2397, 0.1981, 0.2816 and 0.2528 USD, total USD 0.9722 and 131 seconds. The work was classification, checks and review. No localization ran. Not a cost per family. | measured (driver-reported; narrow scope) |
| Scoped reviewer spend | USD | one review run each | `translation/reviews/pilot-recall.md` (USD 1.87, 50 seeded faults), `translation/reviews/part2-recall.md` (USD 3.53, 24 seeded faults) | Each is the spend of one seeded-recall run. These runs may overlap the iterations above and the checkpoint (for example the S4-004 review is iteration 419). Do not add them to any other figure. | measured (scoped; overlap not ruled out) |
| Full bill | USD | whole window | none | The checkpoint ends at iteration 274 and has no Codex cost. Later Claude spend is in the untracked `loop/ledger/usage.jsonl`. The figures above are not additive. | unknown |
| Cost history by executor | currency, seconds, retry rate | whole window | `loop/ledger/usage.jsonl` | Not present in this worktree. It is untracked. `translation/routing.md` says to run `python3 tools/model_report.py` on the operator machine. | unavailable here; resolve on the operator machine |
| Sentence-length calibration | words | 5 pilot files | `translation/pilot-calibration.md` | `tools/pilot_measure.py`: Spanish to English word ratio 1.160 (9422 to 10927 words), N = 29 | measured |

## Overlapping sources and duplicates

- The ledger rows and `translation/ledger/v4-es.0-rc1.notes.jsonl` (2726 lines) describe the same segments. The notes file holds findings and ambiguities for a segment. Do not add its lines to the ledger count.
- Several reports restate the same work: `translation/part2/reports/` (36 category reports), the stage gates `s0` to `s8`, and `plans/v4-es-2/records/`. Use the ledger for counts and the reports for narrative. Do not add the numbers from a gate to the ledger totals.
- `translation/routing.md` repeats the 2026-11-23 owner decision that is also in the plan record. Count it once.
- Model labels repeat across the two families named above. Merge by family only after a check against the queue records.
- Commit time and ledger time are two views of the same activity. Do not add them.

## Failures and non-converging attempts

1. **Local model on plan steps (bootstrap wave).** Symptom: three parallel local-model steps on an 8 GB GPU made no file edit in more than 70 minutes. Gate: the step gates never passed because no edit landed. Resolution: the owner decided on 2026-11-23 not to use the local model for plan steps. Routes moved to cloud agents and scripts. Source: `translation/routing.md`. Limit: the run logs are untracked, so the wall time of 70 minutes comes from the report, not from a log.
2. **Empty replies in the OpenAI review batch.** Symptom: 17 of 56 replies were empty because hidden reasoning used the whole 6000-token output limit. Gate: the ingest tool counts an empty or cut reply as a failed request. Resolution: the 17 requests were sent again by hand with 32000 output tokens and low reasoning effort. All 17 returned text, the ingest tool dropped none of the new findings, and canary recall rose to 70 % to 100 %. Scope of the weak result: the first run only. About 300 findings were dropped, and canary recall was 0 % for most replies, so that run was rated unreliable (weight 0.25). The source record does not say that the weight was changed after the resubmission. Do not describe the juror as weak without saying that the first run was weak and that the resubmission recovered. Source: `translation/review-decisions-2026-11-24-openai-batch.md` (sections "Quality of the run" and "Resubmission of the 17 empty requests").
3. **Pilot breakage copies found real defects.** Symptom: 20 broken copies were made. Three real defects in the committed pilot or the checks were found (a bare English phase letter, an unlisted verb for the stop rule, an unchecked comparison sign). Gate: `python3 -I tools/breakage_pilot.py` through `verify.py --release`. Resolution: new I14 rule, longer banned list, new I3 rule. Remaining limit: a paraphrase that flips a boundary with no banned phrase or sign passes all deterministic checks. A reviewer catches it (10 of 10 in the seeded recall test). Source: `translation/reviews/pilot-breakage.md`.
4. **Segments returned to revision.** Symptom: 1774 ledger rows have status `needs-revision`. Early example: the first row of `src/forth/README.md` came back as English text unchanged, which the check flagged. Gate: the translation checks of the ledger. Resolution: repeat rows for the same `(file, segment_id)`. The final state of each unit is its latest row: 8343 `accepted` and 696 `needs-revision` of 9039 units (see `records/repairs.md`, R2). Remaining limit: these are ledger states. They do not show that the 696 units are still unresolved in the finished text, and they do not prove that the 8343 are correct.

## Evidence on cheaper or more capable models

- Observed: the local 8 GB model produced no edit in the bootstrap wave (failure 1). One data point, one hardware setup.
- Observed: in its first run the OpenAI `gpt-6.1-terra` review juror had low canary recall and 17 empty replies at the first token limit. After the resubmission of the 17 requests, all had text and canary recall was 70 % to 100 % (failure 2). This is a result for review work, not for translation.
- The ledger has `needs-revision` rates by model label. A fair comparison needs the same segments, the same tier and the same checks. Example for the writer: for each label, divide `needs-revision` rows by all rows (`anthropic/sonnet` 632 of 3595, `openai/codex-agent` 211 of 2401, `anthropic/claude-sonnet-5-5` 507 of 2365, `github-copilot/agent` 381 of 1475). These ratios mix tiers and dates. Treat any claim that one model is better than another as an open question until the comparison is controlled.

## Open questions and what would resolve them

| Question | Source checked | What would resolve it |
| --- | --- | --- |
| Human hours for the whole window | Git history, plans, memory | Owner estimate, or local editor and terminal history |
| Which model was requested for each task | ledger (reports labels only) | `loop/queue/**/*.jsonl` and `loop.yaml` on the operator machine |
| Cache read and write tokens, and cost | ledger `tokens` field | `loop/ledger/usage.jsonl`, then `python3 tools/model_report.py` |
| Batch cost and request IDs | review decision record | Provider usage export, kept private; give only aggregates |
| Subscription cost share | none in repository | Owner gives the plan price and the usage share |
| Are the 696 latest `needs-revision` units fixed in the finished text? | ledger (states only) | A check of the finished files against these units |
| Why 11-25 to 11-29 have no commits | Git history | Owner note: pause or work elsewhere |
