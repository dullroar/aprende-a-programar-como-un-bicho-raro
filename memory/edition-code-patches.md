---
gist: "Read me when: a locked tooling script must behave differently from the English one, or the lock says PATCH-FAILS, PATCH-MISSING or CHANGED for a file in translation/edition-code-patches.yaml."
---

# Edition code patches

## Fact

- The lock (`tools/lock_code.py`) keeps locked files equal to the pinned English files. One exception exists: a file listed in `translation/edition-code-patches.yaml`.
- A listed file passes if and only if the pinned English file with the declared patch applied equals the file byte for byte.
- The lock applies the patch in memory. Each hunk must match exactly where it says. There is no fuzz.
- The manifest `translation/locked-code.sha256` keeps the English hashes. The patch changes only what the lock expects for the listed file.
- The rule holds in every mode: `--verify`, `--check-staged` (the pre-commit hook), and `tools/verify.py` (it calls `tree_problems`).
- `tools/code_inventory.py` keeps the English hash of the file. Do not read its hash as the edition hash.

## When to use a patch

- Only for a tooling script of the edition that must behave differently from the English one. Example: `lessons/tools/check-demo.sh` and `lessons/tools/verify-exercises.sh` accept the Spanish category names.
- Never for an entry program under `src/`. Never for text that `tools/loc_apply.py` can change.
- A family in `localizing` status cannot also be patched (`PATCH-LOCALIZED`).

## Format

- Registry: `translation/edition-code-patches.yaml`. One entry has `file`, `patch`, `decision`, `reason`, `english_sha256` and `patched_sha256`.
- `english_sha256` is the hash of the English file at the pin. It must equal the manifest hash (else `PATCH-HASH`). `patched_sha256` is the hash of the file with the patch.
- With an English clone, the lock applies the patch and checks both hashes. With no clone (a CI runner), the file must equal `patched_sha256`. Take both hashes from the file at the pin and from the patched file (`sha256sum`).
- Patch: a git-style unified diff in `translation/edition-code-patches/`. One diff can hold hunks for more than one file. Each entry uses the hunks of its `file`.

## Commands

- Make a patch: edit the file, then run `git diff -- <file> > translation/edition-code-patches/<name>.patch`. Add the entry. Commit the file, the patch and the registry together.
- Check: `python3 -I tools/lock_code.py --verify` and `python3 -I tools/test_lock_code.py`.

## After a new pin

- The lock prints `PATCH-FAILS <file> (... refresh the patch)` if a hunk no longer matches.
- Restore the English file from the new pin. Make the change again. Write the new diff. Run `--verify`.
- Read the decision in the entry before you change what the patch does.

See also [lock-code-and-pyc.md](lock-code-and-pyc.md).
