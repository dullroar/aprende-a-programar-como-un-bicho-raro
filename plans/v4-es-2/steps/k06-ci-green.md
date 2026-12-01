---
id: k06-ci-green
status: done
depends_on: [z00-reader-package]
touches:
  - tools/**
  - translation/**
  - lessons/**
  - docs/**
  - scripts/verify_fast.sh
  - .github/workflows/**
  - "*.pdf"
  - "*.epub"
  - memory/**
  - plans/v4-es-2/records/**
  - plans/v4-es-2/steps/k06-ci-green.md
lane: none
gate: test -s plans/v4-es-2/records/k06-ci-green.md && grep -q '^workflow-commands-pass: yes$' plans/v4-es-2/records/k06-ci-green.md && grep -Eq '^pdfs-rebuilt: (yes|no)$' plans/v4-es-2/records/k06-ci-green.md && BOOK_LANG=es PYTHONDONTWRITEBYTECODE=1 python3 -B lessons/book/test_cs.py && python3 -I tools/test_lock_code.py && python3 -I tools/lock_code.py --verify && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T17:30:58Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Make the checks of the pull request pass

The pull request of this plan ran the two workflows on GitHub for the first time with the corrected PDF gate. Two checks failed. Both are real.

## The two failures

1. **Workflow `controls`, command `python3 -I tools/verify.py --fast`:**

   ```text
   FAIL lock
     I13 CHANGED  lessons/tools/check-demo.sh
     I13 PATCH-FAILS  lessons/tools/check-demo.sh (English clone not reachable (needed for the patch of lessons/tools/check-demo.sh); refresh the patch)
     I13 CHANGED  lessons/tools/verify-exercises.sh
     I13 PATCH-FAILS  lessons/tools/verify-exercises.sh (English clone not reachable ...)
   ```

   The runner has no clone of the English repository. The check of a declared code patch (step `k04`) reads the English file from the clone. Correct the design so that it works with no clone and stays strict: each entry of `translation/edition-code-patches.yaml` also records `english_sha256` (the hash of the English file at the pin) and `patched_sha256` (the hash of the file with the patch). With a clone, the check does all that it does today and also checks both hashes. With no clone, the check passes only if the hash of the file in the repository equals `patched_sha256`. Look at how the other lock checks work with no clone (they use `translation/locked-code.sha256`), and do the same. Add tests for both cases. Find every other check that needs the clone and that a workflow runs, and make it work with no clone in the same way, or see how the workflow is meant to get the English text.

2. **Workflow `pdf-release` (file `.github/workflows/pdf-release-gate.yml`), a test of `lessons/book/test_cs.py`:**

   ```text
   FAIL: test_same_files_same_line_counts_same_table_shapes (__main__.TestSpanishWords...)
     File "lessons/book/test_cs.py", line 281
       self.assertEqual(len(a), len(b), rel)
   AssertionError: 383 != 386 : index.md
   ```

   The test compares the Spanish generated pages with the English ones. Three lines differ in the index. Find the cause (an edition block, the Spanish collation of the index, a new row). If the Spanish page is right, teach the test the declared difference in a narrow way (for example: the lines of declared edition blocks are not counted). Do not delete the test. If the Spanish page is wrong, correct the page.

## Change

- Read both workflow files. Make a list of every command that they run, in order. Run each command here, with the same environment variables that the workflow sets (for example `BOOK_LANG=es`, `PYTHONDONTWRITEBYTECODE=1`). To act like the runner for the commands of `controls`, run them one more time with the English clone hidden: see how the tools find the clone (`loop/CONFIG.yaml`, `translation/source.json`, an environment variable) and point them to a folder that does not exist, by an environment variable or a temporary copy of the setting. Do not commit a changed clone path.
- Correct every failure at its cause. The workflow steps that failed stopped the job, so later commands of the same job have never run on GitHub: expect more failures after the two above, and correct them too.
- A change of a workflow file is allowed only if a command is wrong for this edition (a path, a missing package, a missing environment variable). Do not remove a command, do not add `continue-on-error`, do not change what a check proves. List each workflow change in the record with the reason.
- Some commands need tools that your shell does not have (the Mermaid CLI, a browser, the PDF tools, Docker). For each such command, write in the record that you could not run it, and what it needs.
- If a correction changes any text that the three documents print, build them again (two builds, equal hashes, the method of `plans/v4-es-2/records/b01-rebuild.md`) and write `pdfs-rebuilt: yes`. Else write `pdfs-rebuilt: no`.

`plans/v4-es-2/records/k06-ci-green.md`: the table of commands (workflow, command, result with clone, result with no clone, or "not run here" with the reason), each cause and correction, each workflow change, `workflow-commands-pass: yes` only if every command that you could run passes in both modes, and `pdfs-rebuilt: yes|no`.

## Do not change

- Any fact, number, condition or warning of the book. A locked program. The strength of a check.

## Record

Fill the record file. The driver sets the status.
If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
