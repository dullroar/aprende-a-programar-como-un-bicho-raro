# Record: k01-ci-pdf-gate

## Diff summary

- `.github/workflows/pdf-release-gate.yml`:
  - The install step now installs `requirements-es.txt` (it pins PyYAML 6.0.3) with the lint requirements. This fixes `import yaml`.
  - The job `env` sets `BOOK_LANG: "es"`.
  - `on.push.branches` is now `[loop/es-v4]`.
  - No check and no step was removed.
- `translation/tooling-allowlist.txt`: the comment of the workflow row names this step.
- `translation/decisions.md`: one dated entry.

## Result of the run after the change

`first-failure-gone: not-run`

An agent session cannot push in this repository. The operator must push the branch and send back the log of the check `pdf-release`.

## Remaining failures and owners

Unknown until the run. Expected risks: the English block of the AWK lesson (step `c01`) and tests that expect English text. The operator records each new failure here with its owner step.
