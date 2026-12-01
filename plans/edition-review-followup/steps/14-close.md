---
id: 14-close
status: pending
depends_on: [08-case-study, 09-branch, 13-build]
touches:
  - "plans/edition-review-followup/records/close.md"
  - "plans/edition-review-followup/steps/14-close.md"
lane: none
gate: test -s plans/edition-review-followup/records/close.md && grep -Eq '^open-blockers:[ ]0$' plans/edition-review-followup/records/close.md && python3 plans/edition-review-followup/check_transcript.py && sha256sum -c plans/edition-review-followup/records/artifacts.sha256 && python3 scripts/check_context.py && python3 scripts/secret_guard.py --tracked && git diff --check
agent: codex
claimed_by: ""
claimed_at: ""
evidence: ""
---

# Independently check review coverage, publications and case-study claims

Read the eight findings in the plan. For each, record the outcome and inspect the cited artifact. Check all four batch TSVs against Git with `check_batch.py`. Sample a changed fence and a preserved output line from the rendered books where they appear. Confirm the oracle and fixture compared the right versions. Match the instructor's response to both texts and trace every finding to its disposition. Flag unresolved decisions distinctly from defects.

Trace the case study's measurements and failure examples back to source. Recompute each reported total where records exist, check that overlapping records were counted once and that estimates carry their scope. Verify links, the three artifact pairs and the branch recommendation. Record commands, evidence and any follow-up with an owner. A fabricated result, broken link, missing measurement status, silent deferment or unresolved technical regression blocks closure. Use resume notes for repairs to earlier deliverables. Write `open-blockers: 0` only after the checks pass.

## Resume notes

(none)
