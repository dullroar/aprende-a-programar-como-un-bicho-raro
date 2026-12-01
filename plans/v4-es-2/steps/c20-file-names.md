---
id: c20-file-names
status: done
depends_on: [c19-openers]
touches:
  - "**"
  - plans/v4-es-2/steps/c20-file-names.md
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
gate: test -s plans/v4-es-2/records/c20-file-names.md && python3 tools/pathmap.py --check && python3 tools/inventory.py --check && python3 -I tools/edition_checks.py --only E14 && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "Gate command passed on 2026-12-01 (record, pathmap --check, inventory --check, E14, verify --fast, secret_guard --tracked, git diff --check). All three candidates kept: a frozen file names each path. E14 skips the generator source lessons/cs-source."
---
# Spanish names for the files that a student sees

Finding F22. Decision D12, part (a). If `d12-renames` is `no` or `b`, write `skipped` in `plans/v4-es-2/records/c20-file-names.md` and finish.

This step renames files, so it touches many files through their links. That is why `touches` is wide. Change only what the rename needs.

## Change

- Candidates: `lessons/exercises.md` to `lessons/ejercicios.md`; `SANDBOX-SETUP.md` to `ENTORNO-AISLADO.md`; `docs/running-with-gradle.md` to `docs/ejecutar-con-gradle.md`.
- For each candidate, read its row in `translation/path-map-report.md`. It says why the English name was kept. The usual reason is that a frozen file (a script or a workflow that the edition must not change) names the path.
  - If a frozen file names the path, do not rename. Write the reason in the record.
  - If no frozen file names it, rename it: add the name to `translation/path-names.es.yaml`, run `python3 tools/pathmap.py --write`, then `--check`, then `python3 -I tools/test_pathmap.py`, then the relink commands of `memory/anchors-and-links.md`, then regenerate the generated pages.
- `README.md`, `LICENSE`, `CONTRIBUTING.md` and `AGENTS.md` keep their names. So do the folders `lessons/`, `src/`, `docs/`, `sandbox/` and `lessons/book/`.
- `plans/v4-es-2/records/c20-file-names.md`: one row for each candidate: renamed or kept, and why.

## Done when

- The record has three rows, and no local link is broken.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
