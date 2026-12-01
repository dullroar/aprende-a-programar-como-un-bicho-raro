---
id: k04-edition-code-patches
status: done
depends_on: [c11-exercises-verify]
touches:
  - tools/**
  - translation/**
  - lessons/tools/**
  - memory/lock-code-and-pyc.md
  - memory/edition-code-patches.md
  - memory/AGENTS.md
  - plans/v4-es-2/records/k04-edition-code-patches.md
  - plans/v4-es-2/records/c11-verify.md
  - plans/v4-es-2/steps/k04-edition-code-patches.md
lane: none
gate: python3 -I tools/test_lock_code.py && python3 -I tools/lock_code.py --verify && grep -q 'Reuniones' lessons/tools/check-demo.sh && grep -q 'Reuniones' lessons/tools/verify-exercises.sh && bash lessons/tools/verify-exercises.sh A1 && test -s memory/edition-code-patches.md && test -s plans/v4-es-2/records/k04-edition-code-patches.md && python3 scripts/build_indexes.py --check && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T14:20:57Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Let the code lock accept a declared patch of a locked file (first use: the exercise verifier)

Step `c11` found a defect of this edition: the exercise verifier (`lessons/tools/check-demo.sh`, `lessons/tools/verify-exercises.sh`) matches only the English category names. The 30 localized families print Spanish names, so the verifier fails on them. Step `c11` wrote a correct patch (112 of 112 exercises pass with it) and saved it as `tools/fixtures/edition/c11-verifier-categories.patch`. The code lock refused the commit, because the only editor of a locked file is `tools/loc_apply.py`, and that tool cannot add an alternative to a pattern or add a line. Read "Blocked: the code lock" in `plans/v4-es-2/records/c11-verify.md`.

Decision of the plan manager for the owner (option (a) of that record, in a general form): the lock accepts a locked file that differs from the English file by a declared patch. Nothing else.

## Change

- `translation/edition-code-patches.yaml` (new, tracked). A list. Each entry: `file` (the locked file), `patch` (the path of a unified diff, under `translation/edition-code-patches/`), `decision`, `reason` (one English sentence). Header comment with the format and the rule below.
- The rule, in `tools/lock_code.py` (`--verify`, `--check-staged` and each other mode that compares a locked file): a listed file passes if and only if the pinned English file with the patch applied equals the file byte for byte. Apply the patch in Python, in memory, with a strict applier (each hunk must match exactly; no fuzz). If the patch does not apply (for example after a new pin changed the English file), the check fails with a message that says to refresh the patch. A listed file with any other difference fails. A file that is not listed behaves as before.
- Move the patch of step `c11` to `translation/edition-code-patches/verifier-categories.patch`. Split it by file if that makes the applier simpler. Add the entries. Apply it to the two scripts. Remove the copy under `tools/fixtures/edition/` if nothing else uses it.
- Every other tool that checks locked or frozen files against the English (`tools/verify.py` lock check, `tools/code_inventory.py`, `tools/negative.py`, `tools/release_report.py`, the hash lists `translation/locked-code.sha256` and `translation/localized-code.sha256`, `translation/localization-scope.yaml`): find the places by reading the code and by running the tool tests. Use one function that answers "is this file patched by the edition, and is the patch exact?".
- `tools/test_lock_code.py`: add tests. A listed file with the exact patch passes. The same file with one more changed byte fails. A patch that does not apply fails. A changed locked file that is not listed fails as before (the negative case).
- `memory/edition-code-patches.md` (new, with `gist:` front matter): when to use a code patch (only tooling scripts of the edition that must behave differently from the English, never an entry program under `src/`), the format, the commands, what to do after a new pin. One line in `memory/lock-code-and-pyc.md` that points to it. Run `python3 scripts/build_indexes.py`.
- Run `bash lessons/tools/verify-exercises.sh` (the full run, about 25 minutes, Docker). Write the pass and fail counts in `plans/v4-es-2/records/k04-edition-code-patches.md`, with the design in 10 lines, the files changed and the test results. In `plans/v4-es-2/records/c11-verify.md`, replace the text that says the patch is not committed with one line that points to this step.

## Done when

- The gate passes: the lock verifies, the two scripts accept both languages, and the A1 exercises pass.

## Do not change

- Any program under `src/`. Any Spanish text. The meaning of the lock for a file that is not listed. Never bypass the pre-commit hook.

## Record

Fill the record file. The driver sets the status.
If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
