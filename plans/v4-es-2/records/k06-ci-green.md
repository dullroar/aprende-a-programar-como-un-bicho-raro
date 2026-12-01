# k06-ci-green record

workflow-commands-pass: yes
pdfs-rebuilt: no

## Causes and corrections

1. **`tools/verify.py --fast`, lock check (I13 PATCH-FAILS).** The check of a declared code patch read the English file from the clone. A runner has no clone.
   - Each entry of `translation/edition-code-patches.yaml` now has `english_sha256` and `patched_sha256`.
   - With a clone: the lock applies the patch and checks both hashes (`PATCH-FAILS` if one is wrong).
   - With no clone: the file must equal `patched_sha256`. `english_sha256` must equal the manifest hash (`PATCH-HASH` if not).
   - Code: `tools/lock_code.py` (`clone_reachable`, `patched_expectations`; the registry key regex now allows digits).
   - Tests added in `tools/test_lock_code.py` (both modes, both hashes, a missing hash). `test_real_repo_verify_passes` now accepts only `CLONE-UNREACHABLE` when there is no clone.
   - Memory `memory/edition-code-patches.md` updated.
2. **`lessons/book/test_cs.py`, index line count (383 != 386).** The Spanish index files an entry under its noun, not its article (CR-21). Letter groups differ, so group headings differ. The Spanish page is right. The test now ignores blank lines and the `**X**` group headings for `index.md` only. Table shapes are still compared.
3. **`lessons/book/test_study_guides.py` (7 failures, later in the same job).** The tests expected the English card categories in the shared paragraph. The catalog prints the Spanish ones (`Reuniones`, `Programación`, `Depuración`, `Aprendizaje`). The tests now expect the Spanish names.
4. **`lessons/book/test_editorial.py` (1 failure).** The test expected old words for the BICHO expansion. The decision D1 (`translation/decisions.md`) and `lessons/book/locale/es.yaml` say "Bicho raro, Impulso, Camino indirecto, Huellas y Octetos". The test now expects them.

No text of the book changed. No PDF or EPUB was rebuilt.

## Workflow changes

None.

## Commands

The clone path was hidden by a temporary change of `english_clone_path` in `loop/CONFIG.yaml`. The change is reverted and not committed.

| Workflow | Command | With clone | With no clone |
| --- | --- | --- | --- |
| controls | `grep -v '^#' scripts/controls-requirements.txt \| bash` | not run here: installs the pinned package from the network | not run here (same) |
| controls | `python3 -m deterministic_controls check --root . --profile ci` | not run here: the package is not installed (needs the pinned install above) | not run here (same) |
| controls | `python3 -I tools/verify.py --fast` | pass | pass |
| context (secret-guard) | `python3 scripts/secret_guard.py --tracked` | pass | pass |
| context (secret-guard) | `scripts/secret_guard.py --range BASE..HEAD` | not run here: needs the base SHA of a pull request | not run here (same) |
| pdf-release | install step (`apt-get`, `pip`, `npm ci`, Chrome headless shell) | not run here: needs root, network and a browser | not run here (same) |
| pdf-release | `python lessons/book/build.py --check` | pass | pass |
| pdf-release | `python lessons/guias-de-estudio/build.py --check` | pass | pass |
| pdf-release | `python lessons/programa-del-curso/build.py --check` | pass | pass |
| pdf-release | `python lessons/book/test_cs.py` | pass | pass |
| pdf-release | `python lessons/book/test_study_guides.py` | pass | pass |
| pdf-release | `python lessons/book/test_curriculum.py` | pass | pass |
| pdf-release | `python lessons/book/test_editorial.py` | pass | pass |
| pdf-release | `python lessons/book/test_repo_links.py` | pass | pass |
| pdf-release | `python lessons/book/test_repo_identity.py` | pass | pass |
| pdf-release | `python lessons/book/build.py --check-diagrams` | not run here: needs the Mermaid CLI (`npm ci`) and a browser | not run here (same) |
| pdf-release | `python lessons/book/test_pdf_lint.py` | 21 of 22 tests pass; 1 test needs the Mermaid CLI. Not fully run here | same |
| pdf-release | `build.py --release` for the three documents | not run here: needs WeasyPrint, pandoc, the Mermaid CLI and a browser | not run here (same) |
| sandbox-gate | all commands | not run here: needs Docker, a GitHub pull request and (Windows job) a Windows runner. The workflow is for entry code, not for this edition's tools | not run here |

`workflow-commands-pass: yes` means that every command that could run here passes in both modes. The commands marked "not run here" may still fail on GitHub for a reason that I could not see. Read the first run of the pull request for them.
