---
id: 14-close
status: done
depends_on: [08-case-study, 09-branch, 13-build, 15-repairs]
touches:
  - "plans/edition-review-followup/records/close.md"
  - "plans/edition-review-followup/steps/14-close.md"
lane: none
gate: test -s plans/edition-review-followup/records/close.md && grep -Eq '^open-blockers:[ ]0$' plans/edition-review-followup/records/close.md && python3 plans/edition-review-followup/check_transcript.py && sha256sum -c plans/edition-review-followup/records/artifacts.sha256 && python3 scripts/check_context.py && python3 scripts/secret_guard.py --tracked && git diff --check
agent: codex
claimed_by: ""
claimed_at: ""
evidence: "2026-12-03: The exact gate passed on the repaired tree with the second build. All six root hashes and the transcript match. See records/close.md."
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

Closed on 2026-12-03 at reviewed revision `0bb79b81`. The notes below describe earlier attempts. The [final check](../records/close.md#final-check-after-the-second-build-2026-12-03) resolves the last build blocker. The exact `gate` above exited 0. The tracked secret scan reported zero findings and 13 unscanned files: 12 binaries and one ledger over 5 MiB. The instructor response remains with the owner in step 11.

Reviewed Spanish commit `3cc81d77`. The [closing record](../records/close.md) covers all eight findings, the invitation, the alert rows and the six publications. The four batch checks passed. The fresh Events lab, oracle, fixed-input capture, transcript check, edition checks and six file hashes passed.

The exact gate above exited 1 on 2026-12-02. The record has six open blockers. Their repairs require files outside this step:

1. Step 07 corrects the definition of a callback in two README PO entries.
2. Steps 01 and 08 count segment occurrences by file and ID.
3. Steps 01 and 08 distinguish the first batch results from the successful retries.
4. Steps 01 and 08 report the scoped cost figures already in Git.
5. Step 09 puts the workflow change on the candidate and verifies both checks at that commit.
6. Step 12c corrects the form link that depends on a missing remote branch.

Plan commit `38c221ea` assigned all six repairs to step 15. At `d169ea4f`, steps 15 and 13 both have status `pending`. The repair record is absent. The Events README still has both timing conditions at lines 147 and 197. The issue form still links to `blob/main/` at line 9.

The transcript check and all six hash checks passed separately for the first build. After step 15 supplies the repairs and step 13 supplies the second build, check each repair against its source, verify the new publications and rerun the exact gate. The instructor response remains an open owner item.

At `71699886`, `git diff --name-only 3cc81d77 HEAD` lists only the plan, the closing record and three step files. The six findings still apply. The local repair branch points to `38c221ea`. The repair record is absent, and both dependencies still show `pending`. The exact gate exited 1 at the zero-blocker check. Separate checks passed for the transcript and all six first-build hashes. Resume when this branch contains the step 15 repairs and the step 13 rebuild from those repairs.

On 2026-12-02 the plan branch and the step 13 branch both pointed to `0d9c956e`. Step 15 is done there. Step 13 is pending. The second check in the closing record verifies each repair from the plan tree. The closing worktree at `e36b4a4a` still lacks that commit. Its exact gate exited 1 at the zero-blocker check. The transcript, four README batches and six first-build hashes passed separately. Resume after the driver supplies the repaired revision and step 13 records its second build. Check the build source, both build passes and the six root products. Then run the exact closing gate on that revision.
