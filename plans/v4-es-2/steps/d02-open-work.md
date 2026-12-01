---
id: d02-open-work
status: done
depends_on: []
touches:
  - plans/v4-es-2/records/d02-open-work.md
  - plans/v4-es-2/steps/d02-open-work.md
lane: none
gate: test -s plans/v4-es-2/records/d02-open-work.md && grep -q '^approved-on: ' plans/v4-es-2/records/d02-open-work.md && grep -q '^review-branch: ' plans/v4-es-2/records/d02-open-work.md && grep -q '^upstream-first: ' plans/v4-es-2/records/d02-open-work.md
agent: operator
claimed_by: operator
claimed_at: "2026-12-01T01:44:09Z"
evidence: gate passed 2026-12-01 (operator step, driver-verified)
---
# Operator: merge the review branch and decide what happens to the old plan branches

Operator step. It takes about 5 minutes. Three pieces of work are open outside the default branch `loop/es-v4`.

1. **Branch `review/openai-batch-2026-11-24`** (local only). It holds 7 corrected Spanish lines, the imported OpenAI replies and the decision record `translation/review-decisions-2026-11-24-openai-batch.md`. Recommended: rename it `plan/openai-batch-review`, push it and merge it with `/prit` before any `c*` step starts. If it is not merged, the 7 fixes are lost and step `h01` has nothing to read.
2. **Branch `plan/v4-es-1b`** (134 local commits: the batch tools, the Jury prompts, the pilot records). No step of this plan needs it. Recommended: keep the branch, do not merge it, and tag nothing. A later plan can take the batch tools from it.
3. **Branch `scratch/duplicate-submitter`**. Recommended: delete it.

Also decide the order with the English repository. Recommended: `upstream-first: yes`. Then step `u01` waits until the plan `es-review-upstream` of the English repository is merged, and it moves the pin.

## Change

- Do the three actions, or decide not to.
- Write `plans/v4-es-2/records/d02-open-work.md` with these lines: `review-branch: merged|not-merged`, `old-plan-branch: kept|merged|deleted`, `scratch-branch: deleted|kept`, `upstream-first: yes|no`, `approved-on: <date>`.
