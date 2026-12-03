# Default-branch assessment

Date: 2026-12-02. Step: 09-branch. This record changes nothing on the remote.

## Recommendation

Move the GitHub default branch to a stable branch named `main`. Do it in the order below.

Reasons:

- The built book links point to `/blob/main/` and `/tree/main/` (`lessons/book/locale/es.yaml`, key `branch`). The remote has no `main`. Every such link in the PDF and EPUB is dead until `main` exists.
- `loop/es-v4` is a working branch of the old loop. The backup script pushes to it with each new commit. A default branch must not move that often.
- The `prit` scripts and the pre-push hook want a default branch that is not a work branch.

Keep `loop/es-v4` as the backup target until the owner retires it. Do not delete it in this plan.

## Evidence (read-only)

| Item | Result |
| --- | --- |
| Local branch | `step/edition-review-followup/09-branch` at `c5ced1eb` |
| Local `loop/es-v4` | `f780ee9b`, tracks `origin/loop/es-v4` |
| Advertised remote HEAD (`git ls-remote --symref origin HEAD`) | `ref: refs/heads/loop/es-v4`, `f780ee9b` (verified, 2026-12-02) |
| Remote heads | `loop/es-v4`, `plan/v4-es-1b`, two `dependabot/*` branches. No `main`, no `master`. |

## Current references in tracked files

Active consumers (these break or misbehave if the branch name changes):

| File | Reference | Effect |
| --- | --- | --- |
| `.github/workflows/context.yml` | `on.push.branches: [loop/es-v4]` | `context` runs on push only for this branch. It also runs on every `pull_request`. |
| `.github/workflows/pdf-release-gate.yml` | `on.push.branches: [loop/es-v4]` | `PDF release gate` runs on push only for this branch. It also runs on `pull_request` and by hand. |
| `loop/push-backup.sh` | Refuses to run unless the current branch is `loop/es-v4`. Pushes it to `origin`. | The only authorized pusher (AGENTS.md, Authorization limits). |
| `loop/pusher.sh` | Calls the backup push for `loop/es-v4`. | Loop helper. |
| Pre-push hook (in the shared Git directory, not tracked) | Allows `plan/*` and `rollout/*` with `RALPH_PUSH=1`, and the backup script for `loop/es-v4`. | Not read in this step. Inspect it before any change. |
| `lessons/book/locale/es.yaml` | `branch: "main"` | Links in the built book use `main`. Already correct for the recommendation. |
| `.github/workflows/sandbox-gate.yml` | Names `master`, `origin/master` and `refs/heads/master`. | Stale. `master` does not exist on the remote. This workflow runs by hand only. See "Remaining stale references". |
| `AGENTS.md` | Names `loop/es-v4` as the backup target. | Policy text. Change it only when the backup target changes. |

Historical (no action; they record the past):

- `loop/END-REVIEW.md`, `loop/PUSH.md`, `loop/decisions-provisional.md`
- `plans/archive/**`, `plans/v4-es-2/**`
- `translation/decisions.md`, `translation/releases/*`, `translation/SYNTHESIZED-TRANSLATION-PLAN-es-bicho-raro.md`
- `review/inbox/*`
- `translation/tooling-allowlist.txt` (a comment only)

Other places checked:

- Badges: no badge URL found in `README.md`.
- Clone guidance: no `git clone` line found in `README.md` or `GUIA-DEL-REPO.md`. `docs/prit.md` describes the default branch in general terms and has no fixed name.
- Source links: `lessons/book/test_repo_links.py` tests `master` for the English default. That is the English repository. Leave it.
- Remote is private. External readers do not hold links to it yet.

## Remote state not verified

`gh` was not available to this agent (the commands were denied). The owner must read these. Mark each answer in this file when known.

| Item | Read-only command | Status |
| --- | --- | --- |
| Default branch name | `gh api repos/dullroar/aprende-a-programar-como-un-bicho-raro --jq .default_branch` | unverified (git shows HEAD = `loop/es-v4`) |
| Open PRs and their bases | `gh pr list --repo dullroar/aprende-a-programar-como-un-bicho-raro --state open --json number,baseRefName,headRefName` | unverified |
| Branch protection and rulesets | `gh api repos/dullroar/aprende-a-programar-como-un-bicho-raro/rulesets` and `gh api repos/dullroar/aprende-a-programar-como-un-bicho-raro/branches/loop/es-v4/protection` | unverified |
| Required status checks | In the ruleset output, find `required_status_checks`. `.github/CODEOWNERS` says a ruleset requires code-owner review. | unverified |
| Workflow names as check names | `gh api repos/dullroar/aprende-a-programar-como-un-bicho-raro/actions/workflows --jq '.workflows[].name'` | unverified |

Note: `context.yml` marks its `controls` job as advisory, not required.

## Prerequisites

1. The owner records the answers in the table above.
2. No open PR has `loop/es-v4` as its base, or the owner accepts that GitHub retargets it (see step 4).
3. The candidate commit is chosen. The final candidate commit is the one that holds the workflow change (action 1). Both workflows must pass on that exact SHA before the default branch changes.
4. The old ref `loop/es-v4` and its protection stay in place during the whole sequence. They are the rollback path until action 7.

## Ordered owner actions

Each action is a remote change. Each needs its own owner decision. An agent does none of them.

1. **Build the candidate commit with the workflow change in it.** Start from the chosen candidate. In a PR that targets `loop/es-v4`, set `on.push.branches` to `[main]` in `context.yml` and `pdf-release-gate.yml`. Keep the `pull_request` and `workflow_dispatch` triggers. Keep the job names, so the check names stay the same. Merge the PR. The new tip of `loop/es-v4` is the final candidate commit. Write its full SHA in this file. From now on, the candidate commit is this SHA and no other.
2. **Create `main` at the final candidate commit.** Push that exact SHA to `refs/heads/main`. This is a new branch, so nothing is lost. Use `RALPH_PUSH=1` if the hook asks, and check that the hook allows the name `main`. If the hook refuses, the owner updates the hook by hand. Agents do not change it. Check that `git rev-parse origin/main` equals the SHA of step 1.
3. **Prove both workflows at that SHA, before the switch.** The push in step 2 starts `context` and `PDF release gate` on `main`, because the workflow files now name `main`. Also run `PDF release gate` by hand (`workflow_dispatch`) with the ref `main`. For each run, read `headSha` (`gh run view RUN --json headSha`) and check that it equals the SHA of step 1. A run on another commit or on another PR is not proof. Both must pass. Record the run links and the SHA in this file. If one fails, do not go on: fix it in a new PR, and start again at step 1 with the new SHA.
4. **Re-create protection for `main`.** Copy the ruleset of `loop/es-v4` to `main`. Keep every required check and the code-owner review. Do this before the default changes.
5. **Change the default branch to `main`** (Settings, Branches, Default branch). GitHub retargets open PRs only when their base branch is deleted or renamed. For an open PR with base `loop/es-v4`, change its base by hand.
6. **Handle the backup target.** `loop/push-backup.sh` stops on any branch other than `loop/es-v4`. Choose one:
   - Keep `loop/es-v4` as a backup branch for now. Nothing changes. `main` moves only by PR.
   - Or change the script, `loop/pusher.sh`, the hook and the `AGENTS.md` text to name the new backup branch, in one owner-run change. Prove it with one backup push before step 7.
7. **Retire the old ref last.** Delete `origin/loop/es-v4` only after steps 1 to 6 pass, no open PR uses it, and a backup push to the new target works. Keep a local copy and a tag at its tip first.

## Verification

After step 5, run these read-only checks:

- `git ls-remote --symref origin HEAD` shows `ref: refs/heads/main`.
- `gh api repos/dullroar/aprende-a-programar-como-un-bicho-raro --jq .default_branch` prints `main`.
- A new push to `main` starts `context` and `PDF release gate` and both pass.
- A test PR shows the same required checks as before.
- A link built by the book, for example `https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro/blob/main/README.md`, opens.
- `python3 scripts/build_indexes.py --check` and `scripts/verify_fast.sh` pass on `main`.

## Rollback

Each action has a way back:

- Default branch: set it back to `loop/es-v4` in Settings. The branch still exists until step 7.
- Workflow triggers: revert the PR of step 1. Or add `loop/es-v4` back to `on.push.branches`.
- Protection: restore the saved copy of the old ruleset (save the JSON output of the ruleset command before step 4).
- `main`: it is an added branch. Delete it only if no PR uses it. Deleting it needs its own owner action.
- Backup target: restore the old script and hook text from Git history, and push `loop/es-v4` again.
- Step 7 is the only action that is hard to undo. A remote branch can be pushed again from the local copy or tag. Do not do step 7 until the owner has run the new setup for a full cycle.

## Remaining stale references

- `.github/workflows/sandbox-gate.yml` still says `master` in its comments, its `refs/heads/master` check and its `origin/master` scope call. No `master` branch exists. When this workflow is used, it fails at the "Only judge pull requests with master's scripts" step. Decide in a later change: change those names to `main`, or keep the workflow unused. This step does not edit it, because the workflow is outside `touches` and the controls forbid weakening workflows.
- `.github/CODEOWNERS` says "master ruleset". This is wording for the ruleset name. Check the real ruleset name when the owner reads the rulesets.
