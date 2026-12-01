---
id: c11-exercises-verify
status: done
depends_on: [c10-categories-guides]
touches:
  - lessons/exercises.md
  - lessons/respuestas.md
  - lessons/tools/**
  - lessons/solutions/**
  - translation/category-english-allow.txt
  - translation/localization-scope.yaml
  - plans/v4-es-2/records/c11-verify.md
  - translation/po/**
  - translation/anchors.json
  - translation/exception-register.jsonl
  - translation/decisions.md
  - plans/v4-es-2/steps/c11-exercises-verify.md
  - translation/edition-blocks.yaml
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
  - src/*/README.md
lane: none
gate: test -s plans/v4-es-2/records/c11-verify.md && grep -q '^verifier: ' plans/v4-es-2/records/c11-verify.md && python3 -I tools/edition_checks.py --only E09 && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T13:46:26Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Exercises and answer key agree with the programs; run the exercise verifier

Finding F03. `lessons/exercises.md` has 12 and `lessons/respuestas.md` has 16 lines with `Meetings`. The expected outputs in the answer key must be what a student sees.

## Change

- For each exercise that shows output, find its entry and its family status. Use the rule of step c09: localized family, Spanish words copied from the program; frozen family, English output kept and allowed.
- `lessons/tools/verify-exercises.sh` and `lessons/tools/check-demo.sh` test real output. Read them. If a pattern in them names an English category for a localized family, that is a defect of the verifier in this edition: report it in the record. Change the script only if `translation/localization-scope.yaml` lists `lessons/tools` as localizable. Today it is `frozen`. If it is frozen, do not change it and write the mismatch in the record.
- Run the verifier in the sandbox for the exercises of the localized families: `bash lessons/tools/verify-exercises.sh <ids>`. A full run takes about 25 minutes. If Docker is not available in your session, write `verifier: not run (no Docker)` in the record and set the step `blocked` for the operator.
- `plans/v4-es-2/records/c11-verify.md`: `verifier: <command and result>`, then one row for each exercise with output: entry, family status, what changed.

## Done when

- Check E09 passes for the whole corpus, and the record has the verifier result.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Notes from the plan manager (2026-12-01)

Decisions for the three open items of the record:

1. `src/*/README.md` is now in `touches`. Correct `src/find-posix/README.md:139` through its PO file.
2. The verifier must work in this edition. Change `lessons/tools/check-demo.sh` and `lessons/tools/verify-exercises.sh` so that each pattern accepts the English names and the Spanish names (`Reuniones`, `Programación`, `Depuración`, `Aprendizaje`). The 10 frozen families print English and the 30 localized families print Spanish, so both must match. Do not copy the pattern many times: put the alternation in one variable if the script allows it. `lessons/tools` stops being frozen for these two files: update `translation/localization-scope.yaml` and the lock list with the tools (`tools/lock_code.py`; read `memory/lock-code-and-pyc.md`), and write the reason in the record.
3. Then do the entry-by-entry work of this step, and run the full verifier once. Write the pass and fail counts in the record. A failure that is a real defect of an exercise or an answer is corrected. A failure that you cannot explain is listed in the record with its output; it does not block the step.

## Resume notes

BLOCKED for the operator on decision 2 only. Details are in `plans/v4-es-2/records/c11-verify.md`.

- Done: decision 1 (find-posix README), decision 3 entry work (`lessons/exercises.md` uses the Spanish words). E09 passes.
- Blocked: the verifier patch (`tools/fixtures/edition/c11-verifier-categories.patch`, 112 of 112 pass) is rejected by the pre-commit code lock, because `tools/loc_apply.py` cannot express it. The operator must choose option (a), (b) or (c) in the record. After that, run `git apply tools/fixtures/edition/c11-verifier-categories.patch` (or the chosen path), and set the step `done`.

Note for the driver: `verify.py --fast` renders the Mermaid diagrams of `src/find-posix/README.md`. It needs `mmdc` on `PATH`. Do not install `node_modules` inside `lessons/book/diagrams`: `tools/test_apply.py` then fails.
