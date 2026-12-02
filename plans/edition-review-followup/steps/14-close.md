---
id: 14-close
status: pending
depends_on: [08-case-study, 09-branch, 13-build, 15-repairs]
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

Read the eight findings in the plan. For each, record the outcome and inspect the cited artifact. Check all four batch TSVs against Git with `check_batch.py`. Sample a changed fence and a preserved output line from the rendered books where they appear. Confirm the oracle and fixture compared the right versions. If steps 11 and 12 are done, match the instructor's response to both texts and trace every finding to its disposition. If they are still pending, read the note from the plan manager below. Flag unresolved decisions distinctly from defects.

Trace the case study's measurements and failure examples back to source. Recompute each reported total where records exist, check that overlapping records were counted once and that estimates carry their scope. Verify links, the three artifact pairs and the branch recommendation. Record commands, evidence and any follow-up with an owner. A fabricated result, broken link, missing measurement status, silent deferment or unresolved technical regression blocks closure. Use resume notes for repairs to earlier deliverables. Write `open-blockers: 0` only after the checks pass.

## Notes from the plan manager (2026-12-02)

- The owner sent the instructor assignment on 2026-12-02 (`records/instructor-sent.md`). The response may take days or longer. The owner decided that the plan continues without it. Steps 11 and 12 stay pending. This is an open owner item and is not a blocker for this step. Record it in `records/close.md` under a heading for open owner items, with the words "instructor review: pending". Never write that an instructor reviewed the text. Check that no file in the repository claims a human review of this sample.
- Dependabot alerts: step `12b-deps-repin` and its record `records/deps.md` account for each alert cause (fixed by the new English pin, or retained with a reason). Check each row against the files. An alert that the record marks as retained is an owner item (the owner dismisses it on GitHub). An alert cause with no row is a blocker.
- The open invitation: step `12c-invitation` added `AYUDANOS-A-MEJORAR.md`, an issue form and `review/inbox/README.md`. Check that the invitation states that no native speaker has reviewed the edition, that its links work, and that its index agrees with `review/editors/pendientes.md` (the edition check).
- Second check (2026-12-02): your first check found six defects and recorded them in `records/close.md` (commit `c9c97ac4` on this step branch). Step `15-repairs` repaired them and recorded each in `records/repairs.md`. Step 13 built the publications again. Check each repair against the files with your own commands, not from the repair record. Then repeat the checks that the repairs can affect (the transcript, the artifacts, the case-study numbers, the links). Update `records/close.md`: keep the history of the six findings and give each its result.

## Resume notes

(none)
