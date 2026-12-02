# Case study: localizing an executable programming curriculum with LLM agents

This document is for a technical reader who has never seen this project. It describes how a Spanish edition of an English programming book was produced in about 13 days with LLM agents. It also says what we cannot measure.

Every number and example has a source link. The main source is the [production history register](./plans/edition-review-followup/records/history.md). It lists each measurement, its method and its status. This case study does not repeat that method. It uses the register's wording: *measured*, *unavailable* or *open question*.

The owner of the repository decides on publication and external sharing. This file is a local document.

## 1. The project

The book teaches programming through many small projects. The Spanish edition is a translation of a pinned English commit. The pin is in [`translation/source.json`](./translation/source.json). The edition follows the template and loop contract in [`AGENTS.md`](./AGENTS.md).

Scope of the work in the measured window:

- Window: 2026-11-19 to 2026-12-01. Elapsed time is about 13 calendar days. Commits exist on 11-19 to 11-24, 11-30 and 12-01. There are none on 11-25 to 11-29. The reason is an open question. (Source: [history register, window and scope](./plans/edition-review-followup/records/history.md).)
- The register counts 584 commits from the bootstrap commit `570a7d9b` to `62eb8dfc`. Commit count measures activity. It does not measure effort.
- The translation work is in [`translation/`](./translation/). The plans that drive the later work are in [`plans/`](./plans/AGENTS.md).

## 2. Why localizing an executable curriculum is hard

A novel can be translated page by page. This book cannot. Each chapter is a bundle of parts that depend on each other:

| Part | What it contains | Dependency it creates |
| --- | --- | --- |
| Prose | Lessons and guides | Terms must agree across chapters. The glossary is [`translation/glossary.es.yaml`](./translation/glossary.es.yaml). |
| Programs | Example code in several languages | Code comments are text to translate. Identifiers, event names and output strings are behavior. A change can break a test. |
| Terminal output | Transcripts in the lessons | A transcript must match what the program prints. The program may print English labels next to Spanish data. |
| Databases and data files | Sample data used by the programs | Data values appear in prose and in program output. |
| Diagrams | Mermaid figures | Labels are text, and they refer to names in the code. |
| Publication builds | PDF and EPUB files | A build fails or drifts if any of the parts above change alone. |

So a change in one part can invalidate another part. The consequence for the method: the work needs checks that run code and compare files. A reviewer who reads the text is not enough. The edition keeps those checks in [`tools/verify.py`](./tools/verify.py). Locked code is protected by [`tools/lock_code.py`](./tools/lock_code.py).

A recent example is the JavaScript Events chapter. The review found English comments in code, English output mixed with Spanish data, and a term (*oyentes de eventos*) that repeats. The follow-up plan treats these as linked: a comment fix must keep the behavior check passing, and the transcript must agree with a run. (Source: [plan table](./plans/edition-review-followup/plan.md).)

## 3. Who decided and who did the work

The method splits the roles. Role names only are used here.

- **Operator (the owner).** Sets goals and limits. Chooses routing. Authorizes push, release and publication. Example: on 2026-11-23 the owner decided not to use the local model for plan steps (see failure 1). The authorization limits are in [`AGENTS.md`](./AGENTS.md).
- **Planner.** A capable model writes the plan, the steps and the gates. Routing rules are in [`translation/routing.md`](./translation/routing.md).
- **Bounded workers.** Each agent does one step of a plan. It has no chat history. It reads the step file, edits only the files listed in `touches`, runs the gate and commits. Template: [`plans/for-each-plan/`](./plans/for-each-plan/steps/00-step-template.md).
- **Reviewers.** A different model or tool checks the work. The follow-up plan selects a different reviewer from the writer for its final check. (Source: [plan work order](./plans/edition-review-followup/plan.md).)
- **Human reviewer.** A native Spanish-speaking instructor reviews one chapter and its guide. That step is pending at the time of writing.

### How a fresh worker resumes

All state is in files. A step file holds `status`, `depends_on`, `touches`, `gate`, `evidence` and "Resume notes". A worker that starts cold reads the contract, the plan and its step. It checks `git status` and `git log`, continues earlier work and, if it cannot finish, writes resume notes and commits. The driver, not the worker, decides that a step is done. It runs the gate again and checks that no file outside `touches` changed. (Source: [step template](./plans/for-each-plan/steps/00-step-template.md) and the step file format in [`AGENTS.md`](./AGENTS.md).)

### What a gate measures

A gate is a command with an exit code. Examples: a fast edition check (`scripts/verify_fast.sh`), tool tests, a secret scan and a check that a set of files match. A gate shows that a stated property holds. It does not show that a translation reads well. For that the project uses reviewers and a native reader. The seeded-defect test in failure 3 shows the limit of the deterministic checks.

## 4. Measurements

All rows come from the [history register](./plans/edition-review-followup/records/history.md). Scope is the window 2026-11-19 to 2026-12-01 unless a row says otherwise.

| Quantity | Value | Status | Note |
| --- | --- | --- | --- |
| Elapsed time | about 13 calendar days | measured | From first and last commit dates. |
| Commits | 584 | measured | Activity bound, not effort. |
| Human hours | not known | unavailable | No timesheet is tracked. The owner can estimate. |
| Segment ledger rows | 10172 | measured | [`translation/ledger/v4-es.0-rc1.jsonl`](./translation/ledger/v4-es.0-rc1.jsonl). |
| Segment units | 9039 `(file, segment_id)` pairs | measured | The translator selects a PO by file and an entry by ID, so the pair is the unit. 1133 rows are repeat attempts. 8519 distinct ID strings exist, but 191 IDs occur in more than one file, so 8519 is not a count of segments. |
| Rows by status | 8398 `accepted`, 1774 `needs-revision` | measured | All rows. A retry is a new row for the same unit. |
| Latest row for each unit | 8343 `accepted`, 696 `needs-revision` | measured | Ledger states at the last row (latest `ts`). They are not evidence about the finished text. |
| Rows by tier | T2 6239, T1 3534, T3 399 | measured | Same ledger. |
| Tokens | input 6904, output 2040444 | measured for one label only | Only the `anthropic/sonnet` rows carry tokens. The input count is too small to be a billing count. Cache tokens are not recorded. |
| Batch use | 1 batch, 56 requests, all status 200 | measured | The OpenAI review batch of 2026-11-24. 17 empty replies were sent again by hand as separate requests. All 17 retries returned text. (Source: [batch decision record](./translation/review-decisions-2026-11-24-openai-batch.md).) |
| Batch cost | not known | unavailable | Billing is private. The owner can read it from the provider page. |
| Driver-reported spend | USD 112.6405 of a USD 150 budget, through iteration 274 | measured, partial | From [`loop/STATE.md`](./loop/STATE.md). The [release report](./translation/releases/v4-es.0-rc1-report.md) rounds the same figure to USD 112.64. Counted once. Codex session cost is not in it. |
| Pilot iterations 416 to 419 | USD 0.9722 and 131 seconds, 4 iterations | measured, narrow scope | From [`translation/part2/pilot-measurements.md`](./translation/part2/pilot-measurements.md). Classification, checks and review only. No localization ran. Not a cost per family. |
| Seeded-recall runs | USD 1.87 (pilot) and USD 3.53 (Part II) | measured, scoped | From [`translation/reviews/pilot-recall.md`](./translation/reviews/pilot-recall.md) and [`translation/reviews/part2-recall.md`](./translation/reviews/part2-recall.md). Each is one review run. They may overlap the two rows above. We do not add them. |
| Full bill | not known | unknown | The figures above are not additive. The checkpoint ends at iteration 274 and has no Codex cost. Later Claude spend is in an untracked log. |
| Subscription share | not known | unavailable | Needs plan price and usage share. |
| Billed charges | not known | unavailable | The owner can give totals. |
| Cost by executor | not known here | unavailable here | Needs the untracked usage log and `python3 tools/model_report.py` on the operator machine. ([`translation/routing.md`](./translation/routing.md)) |
| Spanish to English length ratio | 1.160 (9422 to 10927 words, N = 29) | measured | Five pilot files. ([`translation/pilot-calibration.md`](./translation/pilot-calibration.md)) |

### Model roles and versions

The ledger records the label that each worker reported. It does not record the model that was requested. The labels include `anthropic/sonnet` (3595 rows), `openai/codex-agent` (2401), `anthropic/claude-sonnet-5-5` (2365), `github-copilot/agent` (1475) and the `gpt-6.1-terra` family (about 200 rows). Some labels may name the same family. We name versions only where the ledger or a decision record states them. The requested model for each task is an open question. (Source: [history register](./plans/edition-review-followup/records/history.md).)

### Limits on totals

- Do not add ledger rows and commit counts. They are two views of one activity.
- Do not add gate counts from the stage reports to the ledger totals.
- Compare totals only over the same scope. This case study covers the 13-day production window. The follow-up plan starts after that window, and no number here includes it.
- The 9039 segment units and the 584 commits are not a cost. The USD figures in the table have different scopes and may overlap. We do not add them. The full bill is unknown, and we do not estimate it.

## 5. Two failures

### Failure 1: local model on plan steps

- **What happened.** Three parallel plan steps ran on a local model on an 8 GB GPU. The report says none made a file edit in more than 70 minutes.
- **Evidence.** [`translation/routing.md`](./translation/routing.md). The run logs are untracked. The 70 minutes comes from the report, not from a log.
- **What the gate showed.** The step gates never passed, because no edit landed.
- **Outcome.** On 2026-11-23 the owner decided not to use the local model for plan steps. Plan steps went to cloud agents and scripts.
- **Limit.** This is one data point on one hardware setup. It is not a general claim about local models.

### Failure 2: empty replies in the review batch

- **What happened.** 17 of 56 batch replies were empty. Hidden reasoning used the whole 6000-token output limit.
- **Evidence.** [`translation/review-decisions-2026-11-24-openai-batch.md`](./translation/review-decisions-2026-11-24-openai-batch.md).
- **What the gate showed.** The ingest tool counts an empty or cut reply as a failed request.
- **Outcome.** The 17 requests were sent again with a 32000-token limit and low reasoning effort. All 17 then had text, the ingest tool dropped none of the new findings, and canary recall rose to 70 % to 100 %.
- **First run.** About 300 findings were dropped because their quotes did not match one unit. Canary recall was 0 % for most replies, so the project rated that run as unreliable (weight 0.25). The decision record does not say that the weight changed after the resubmission.
- **Limit.** The weak result belongs to the first run only. The result is about review work. It says nothing about translation quality.

### Another finding: seeded defects

A third record shows what deterministic gates miss. The project made 20 broken copies of a pilot. This found three real defects in the pilot or the checks. A paraphrase that flips a boundary, with no banned phrase or sign, still passes all deterministic checks. A reviewer caught it in 10 of 10 seeded cases. (Source: [`translation/reviews/pilot-breakage.md`](./translation/reviews/pilot-breakage.md).)

## 6. Model tier fit, and a loop that did not converge

The records support two statements:

- The local model did not complete plan steps (failure 1). The batch juror was weak in its first review run and recovered after the 17 empty requests were sent again (failure 2).
- The ledger has `needs-revision` rates by label: `anthropic/sonnet` 632 of 3595, `openai/codex-agent` 211 of 2401, `anthropic/claude-sonnet-5-5` 507 of 2365 and `github-copilot/agent` 381 of 1475. These ratios mix tiers and dates. We do **not** claim that one model is better. A fair comparison needs the same segments, tier and checks. (Source: [history register](./plans/edition-review-followup/records/history.md).)

Of 9039 segment units, the latest ledger row is `needs-revision` for 696 and `accepted` for 8343. These are ledger states. They do not show whether the finished text still has a defect in those 696 units. That is an open question.

The old loop (`loop/ralph.sh`) is stopped at an owner checkpoint. The agent contract tells agents not to run or resume it. ([`AGENTS.md`](./AGENTS.md).) This case study does not say why it stopped beyond that record.

## 7. How another team could repeat the method

1. Pin the source text by commit, as in [`translation/source.json`](./translation/source.json).
2. Write a glossary with decisions and the reasons for them.
3. Split the work into steps. Give each step a `touches` list and a gate command that runs code or compares files.
4. Let a driver, not the worker, run the gate and check scope. Do not let a step change its own gate.
5. Store state in files so a fresh worker can resume.
6. Record a ledger row for each translated segment: the segment ID, tier, status and the reported model label. Also record the requested model and the full token usage. This project did not record those two, and it cannot get them back now.
7. Keep a human reviewer for what gates cannot check.
8. Keep authorization for push and publication with the owner.

### Costs we cannot reconstruct

- Human hours. No timesheet exists.
- The full dollar bill. The batch cost, the subscription share, the Codex cost and the Claude spend after iteration 274 are private or not tracked here.
- Cache token use, and the requested model per task.
- Why there were no commits on 11-25 to 11-29.

Each of these has a named resolution in the [open-question table](./plans/edition-review-followup/records/history.md). The owner can fill them in from private records, and should give aggregates only.

## 8. What this study does not claim

- It does not claim that the method is cheaper than a human translation. No cost total exists.
- It does not rank models.
- It does not show that the Spanish text is good. The native instructor review is pending. See [`plans/edition-review-followup/`](./plans/edition-review-followup/plan.md).
