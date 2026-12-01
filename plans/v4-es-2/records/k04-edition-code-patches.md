# k04-edition-code-patches record

## Result

- `bash lessons/tools/verify-exercises.sh` (full run, Docker, 2026-12-01): **112 passed, 0 failed**.
- `bash lessons/tools/verify-exercises.sh A1`: 4 passed, 0 failed.
- `python3 -I tools/test_lock_code.py`: 40 tests, all pass (7 are new).
- `python3 -I tools/lock_code.py --verify`: ok, 229 frozen files.

## Design (10 lines)

1. `translation/edition-code-patches.yaml` lists each patched locked file: `file`, `patch`, `decision`, `reason`.
2. A patch is a git-style unified diff in `translation/edition-code-patches/`. One diff may hold hunks for many files.
3. `tools/lock_code.py` function `patched_expectations()` is the one answer to "is this file patched, and is the patch exact?".
4. It reads the English file at the pin from the English clone, applies the patch in memory, and hashes the result.
5. The applier (`apply_patch_strict`) needs each hunk to match at the declared line. There is no fuzz and no shifting.
6. `effective_entries()` uses the result, so `--verify` and `tools/verify.py` (I13, through `tree_problems`) use it.
7. `staged_violations()` (the pre-commit hook) accepts a staged blob with the English hash or the patched hash.
8. If a patch does not apply, the lock prints `PATCH-FAILS ... refresh the patch`. A missing patch, a file that is not locked, and a file in a localizing family also fail.
9. The manifest keeps the English hashes. `clone_problems` is unchanged. A file that is not listed behaves as before.
10. `tools/code_inventory.py` and `tools/negative.py` need no change: the inventory keeps English hashes, and the negative control uses a mini repo without a registry.

## Files changed

- `tools/lock_code.py`, `tools/test_lock_code.py`
- `translation/edition-code-patches.yaml` (new), `translation/edition-code-patches/verifier-categories.patch` (moved from `tools/fixtures/edition/c11-verifier-categories.patch`; nothing else used the old copy)
- `lessons/tools/check-demo.sh`, `lessons/tools/verify-exercises.sh` (the patch applied)
- `memory/edition-code-patches.md` (new), `memory/lock-code-and-pyc.md`, `memory/AGENTS.md`
- `plans/v4-es-2/records/c11-verify.md`, this record, the step file

## Tests

New tests in `tools/test_lock_code.py` (`EditionPatchTests`): the exact patch passes; the unpatched English file fails; one more changed byte fails; a patch that does not apply fails with `PATCH-FAILS`; a changed locked file that is not listed fails as before; the pre-commit hook accepts the exact patch and rejects a further edit; the applier does not shift a hunk.

## Known failures that this step did not cause

- `tools/test_negative.py` (3 tests) fails with I23: `mmdc` is not installed in this session.
- `tools/test_code_inventory.py` (1 test) fails: the `.pyc` file of `lessons/book` and `src/awk/timecards.awk` (already noted in the record of `c11`).
