---
id: 09-branch
status: pending
depends_on: []
touches:
  - "plans/edition-review-followup/records/branch.md"
  - "plans/edition-review-followup/steps/09-branch.md"
lane: none
gate: test -s plans/edition-review-followup/records/branch.md && grep -Fq 'pdf-release-gate.yml' plans/edition-review-followup/records/branch.md && grep -Fq 'context.yml' plans/edition-review-followup/records/branch.md && grep -iq 'rollback' plans/edition-review-followup/records/branch.md && git diff --check
tier: light
claimed_by: ""
claimed_at: ""
evidence: "records/branch.md written 2026-12-02. Remote HEAD read with git ls-remote: loop/es-v4, no main on remote. gh queries were denied, so protection, PR bases and required checks are marked unverified with commands. Gate passed."
---

# Give the owner an actionable default-branch decision

Record local HEAD, tracking ref, and the advertised remote HEAD from a read-only query if accessible. If offline, show the precise read-only command for the owner and label the remote state unverified. Search tracked files for current branch references. Separate active consumers from historical URLs. Inventory CI triggers, protection and required checks, open PR bases, badges, source links, clone guidance and the special backup script and hook. Mark remote settings that still need inspection.

Recommend keeping the branch or moving the default to a stable branch such as `main`. Give reasons, prerequisites, ordered owner actions, verification and rollback. Account for open PRs and existing links. Include the order for updating workflow triggers, preserving required checks, proving both workflows at the candidate commit, and handling the old backup target before retiring any ref. If GitHub already has a stable default, record the evidence and only the remaining stale references. The task produces `records/branch.md`. A remote mutation, permission change, push or branch deletion requires its own owner action.

## Resume notes

(none)
