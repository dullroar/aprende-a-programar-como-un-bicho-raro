---
id: c21-repo-front
status: done
depends_on: [c20-file-names]
touches:
  - "**"
  - plans/v4-es-2/steps/c21-repo-front.md
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - plans/v4-es-2/records/**
  - memory/**
lane: none
gate: test -s plans/v4-es-2/records/c21-repo-front.md && grep -q 'edition_checks' scripts/verify_fast.sh && python3 -I tools/edition_checks.py && python3 scripts/build_indexes.py --check && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
tier: light
claimed_by: ""
claimed_at: ""
evidence: "Gate command of this step: edition_checks E01-E14 exit 0, build_indexes --check ok, verify.py --fast ok (25 checks), secret_guard --tracked ok, git diff --check ok. 2026-12-01. Record: plans/v4-es-2/records/c21-repo-front.md"
---
# Move the translation scaffolding out of the root, and add the edition checks to the fast gate

Finding F19. Decision D12, part (b). This is the last content step. After it, every edition check passes.

## Change

- If `d12-renames` is `yes` or `b`: `git mv` these to `translation/`: `SYNTHESIZED-TRANSLATION-PLAN-es-bicho-raro.md`, `TRANSLATING.md`, `TRADUCTORIO.md`, `ralph-kit-es/`. Before each move, find its users: `grep -rn "<name>" --include=*.py --include=*.sh --include=*.md --include=*.yaml --include=*.yml --include=*.json . | grep -v '^./plans/archive/\|^./loop/\|^./review/'`. Update each user in `AGENTS.md`, `GUIA-DEL-REPO.md`, `tools/`, `scripts/` and `translation/`. `TRANSLATING.md` and `TRADUCTORIO.md` link to each other and are in `translation/path-map.yaml`: use the path tools. If a move breaks a tool test, undo that one move and record it.
- `GUIA-DEL-REPO.md`: add the new places.
- `scripts/verify_fast.sh`: after `verify.py --fast` passes, also run `python3 -I tools/edition_checks.py`. Keep the script's exit code rules. Update its header comment.
- Run all edition checks: `python3 -I tools/edition_checks.py`. If one fails, the step that owns that check missed something. Fix it here if it is a single place. Else set this step `blocked` and name the check.
- `plans/v4-es-2/records/c21-repo-front.md`: what moved, what stayed and why, and the output of the full check run.

## Done when

- The full check run exits 0 and it is part of the fast gate.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
