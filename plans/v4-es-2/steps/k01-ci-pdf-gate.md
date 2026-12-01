---
id: k01-ci-pdf-gate
status: done
depends_on: []
touches:
  - .github/workflows/pdf-release-gate.yml
  - lessons/book/requirements-pdf-lint.txt
  - translation/tooling-allowlist.txt
  - translation/decisions.md
  - plans/v4-es-2/records/k01-ci-pdf-gate.md
  - plans/v4-es-2/steps/k01-ci-pdf-gate.md
lane: none
gate: grep -qi 'pyyaml' .github/workflows/pdf-release-gate.yml lessons/book/requirements-pdf-lint.txt && grep -q 'BOOK_LANG' .github/workflows/pdf-release-gate.yml && grep -q 'loop/es-v4' .github/workflows/pdf-release-gate.yml && test -s plans/v4-es-2/records/k01-ci-pdf-gate.md && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --staged && git diff --check
agent: claude
tier: light
claimed_by: claude sonnet
claimed_at: "2026-12-01T01:45:00Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Make the CI check "PDF release gate" able to run on the Spanish edition

The check `pdf-release` fails on every pull request of this repository. It failed on the last five runs (branches `plan/v4-es-2`, `plan/v4-es-1b`, `plan/scrub-home-paths`, `rollout/v4-es-1` and one probe branch). The pull requests were merged with the check red. A check that is always red protects nothing, and step `b01` needs it.

## The cause

`.github/workflows/pdf-release-gate.yml` is a copy of the English workflow. Its step "Check book sources and study guides" runs `python lessons/book/build.py --check`. The run stops with:

```text
File ".../lessons/book/locale/catalog.py", line 24, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
```

The Spanish build reads the locale catalog, which needs PyYAML. The workflow installs only `lessons/book/requirements-pdf-lint.txt` and `weasyprint`. Three more things are wrong for this edition:

1. The workflow does not set `BOOK_LANG=es`. Without it the build looks for the English layout (see `memory/build-and-pdf-checks.md`).
2. `on.push.branches` is `[master]`. The default branch here is `loop/es-v4`.
3. The workflow never ran to the end here, so later steps can fail too.

## Authorization

`AGENTS.md` rule 7 says: do not change the workflows to make a task pass. The owner authorized this change on 2026-11-30, for this step only. The change makes the gate run. It does not weaken it. Remove no check and no step from the workflow.

## Change

- Install PyYAML in the workflow: add it to the `pip install` line, with a pinned version (use the version in the project virtualenv: `python3 -c "import yaml; print(yaml.__version__)"`). If `requirements-es.txt` already pins it, install that file in the workflow and do not add a second pin.
- Set `BOOK_LANG: "es"` in the `env` block of the job.
- Change `on.push.branches` to `[loop/es-v4]`.
- `translation/tooling-allowlist.txt` already lists the workflow. Update the comment of its row to name this step.
- `translation/decisions.md`: one dated line: what changed in the workflow and that the owner authorized it.
- Push the branch and look at the run of the check on the pull request (`gh api repos/<owner>/<repo>/commits/<branch>/check-runs`). An agent session cannot push in this repository. If you cannot push, write the three changes, set the step `blocked` and ask the operator to push and to send back the log.
- When the first failure is gone, the check can fail at a later step for a real reason, for example the English block of the AWK lesson (step `c01`) or a test that expects English text. Do not fix book content in this step. Write each new failure in the record with the step of this plan that owns it. If no step owns it, say so: the operator adds a step.
- `plans/v4-es-2/records/k01-ci-pdf-gate.md`: the diff summary, the result of the run after the change (`first-failure-gone: yes|no|not-run`), and the list of the failures that remain with their owners.

## Do not change

- Files outside `touches`. The `gate` command. The list of checks that the workflow runs.

## Done when

- The workflow gets past `import yaml` and builds with the Spanish locale, or the record says exactly where it stops next and which step fixes that.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

The three changes are written (workflow, allowlist comment, decisions line) and the record exists. An agent cannot push, so the run of the check was not seen. The operator must push the branch, then send back the log of the check `pdf-release`. Then add the remaining failures and their owners to the record.
