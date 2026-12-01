---
gist: "Read me when: you work on a step of plan bow-es (follow English v6: outline, rubric, faults; the English pointer paragraph; last polish; rebuild)."
---

# Plan: bow-es

Read `goal.md` first. The owner's decisions are in `records/d01-decisions.md`. The agents read the `dNN-...:` lines.

## How to change Spanish text

The rules of the earlier plan stay in force. Read "How to change Spanish text" in `plans/v4-es-2/plan.md` (rules 1 to 14) before any step. The short form:

1. The Spanish Markdown is the PO file applied to the English text. Edit the `msgstr`, then regenerate. Follow `memory/po-edits-and-waivers.md`.
2. Generated pages (`lessons/informatica/*.md`, `lessons/indice.md`, the blocks between `BEGIN GENERATED` and `END GENERATED`) are regenerated with the Spanish locale (`BOOK_LANG=es`). Follow `memory/build-and-pdf-checks.md`.
3. Fixed labels live in `lessons/book/locale/es.yaml` (change `en.yaml` and `es.yaml` together when you add a key).
4. Text that only the edition has goes in `translation/edition-blocks.yaml` (`memory/edition-only-blocks.md`). The root `README.md` is written by the edition directly (`memory/edition-authored-files.md`). A locked script that the edition must change gets a declared patch (`memory/edition-code-patches.md`).
5. You may extend a tool so that it can carry a correct Spanish form. Add a test for each tool change. Never relax a check for text that is not your target. Never disable a check. List each tool change in your record.
6. Before each commit: `python3 -I tools/verify.py --fast` (it checks the files that you touched), `python3 -I tools/edition_checks.py`, `python3 scripts/secret_guard.py --tracked`, `git diff --check`.
7. If a tool refuses the edit and the memory files do not explain why, stop and write the command and the message in "Resume notes".

## Shared facts

- **Default branch** `loop/es-v4`. The pre-push hook accepts only `plan/*` branches with `RALPH_PUSH=1`. Agents never push.
- **Python.** A linked worktree has no virtualenv. The driver puts the project virtualenv first on `PATH`, so `python3` has `polib`, PyYAML and `pymupdf`.
- **The English clone** is the folder that `translation/source.json` names. It is read-only. The tools (`python3 tools/...`) read it themselves. Do not run `git` on it from your shell: the shell refuses, and that refusal is not a blocker. The plan manager puts the English change list, the diff and both English trees in the ignored folder `translation/work/upstream/` of the step worktree.
- **Card categories.** Spanish words `Reuniones`, `Programación`, `Depuración`, `Aprendizaje`. 30 families print them. 10 families are frozen and print English: `GoChallenge1`, `JavaChallenge1`, `KotlinChallenge1`, `LinqChallenge1`, `LinqChallenge2`, `ModernChallenge1`, `RustChallenge1`, `regex-dotnet`, `regex-pcre2`, `xaml`. The text shows their real output, with the note of decision D11 of plan `v4-es-2`.
- **What your shell cannot run:** network, the PDF tools (`pdftotext`, `pdftoppm`). The driver runs the gate with all tools. Docker and the build tools work.
- **Records** are in Simplified Technical English. Book text is Spanish.

## Steps

| Step | Who | Goal | Depends on |
| --- | --- | --- | --- |
| [d01-decisions](./steps/d01-decisions.md) | operator | The owner's decisions (already filled). | none |
| [u01-repin](./steps/u01-repin.md) | agent | Move the pin to English v6. Import. Translate the difference. The English pointer paragraph. | d01 |
| [a01-outline-es](./steps/a01-outline-es.md) | agent | The outline in Spanish: part titles, chapter numbers, every chapter reference, the test. | u01 |
| [c01-polish](./steps/c01-polish.md) | agent | The last findings of the fourth page check. | a01 |
| [b01-rebuild](./steps/b01-rebuild.md) | agent | Build twice, run every check and every workflow command that can run here. | c01 |
| [c02-polish-2](./steps/c02-polish-2.md) | agent | Correct what the first page check found: diagrams with a line through a label, "oyente", small defects. Build again. | b01 |
| [b02-page-check](./steps/b02-page-check.md) | operator | A reader with the PDF tools looks at the pages. | b01 |
| [z00-reader-package](./steps/z00-reader-package.md) | agent | Bring the package for the native reader up to date. | b02 |

## Risks

- **The English outline lives in build scripts** that this edition imports as tooling, with a Spanish locale. Step `a01` checks that the Spanish build gives the same numbers.
- **Segment ids move** when the English inserts or moves text. Step `u01` re-keys the waivers (as the first repin did; see `plans/v4-es-2/records/u01-repin.md`).
- **Edition corrections that the English now has.** The earlier plan corrected the chapter table of the guides and other places in Spanish only. After the repin the English text has its own correction. Keep one form: the one that agrees with the English v6 outline.
