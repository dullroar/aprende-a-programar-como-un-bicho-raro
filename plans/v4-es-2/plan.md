---
gist: "Read me when: you fix the Spanish edition after the review of 2026-11-30: native voice, one term for one thing, text that agrees with the programs, humor, the upstream credit, a rebuild of the three PDFs, a cold read and the hand-off to a native reader. It replaces v4-es-1b."
---

# Plan `v4-es-2`: make the Spanish edition read as a Spanish book

This file is the high-level plan. The detail is in `steps/`. The evidence is in [`review-2026-11-30.md`](./review-2026-11-30.md).

## Why a new plan

The archived plan `v4-es-1b` built a batch Jury: 13 lenses, calibration, adjudication and seven waves. Its pilot wave is collected. It has not reviewed the book yet.

The owner asked for a direct review in place of the Jury. One model read the edition on 2026-11-30 and wrote 23 findings. The findings are mostly systemic: one rule or one term that is wrong in many places. A systemic finding needs a rule, a check and an edit. It does not need 630 batch requests. This plan does that work.

The old plans are in `plans/archive/`. Their tools stay in `tools/`. Nothing in this plan needs them.

## The edition principle (new, binding)

> The edition names its English source, and then it reads as if a Spanish-speaking author wrote it. English appears only where it is required.

English is required for: the file names `README.md`, `LICENSE`, `CONTRIBUTING.md`, `AGENTS.md`; keywords, identifiers and API names of a programming language; the literal output of a program; the names of tools and products; the binding text of `LICENSE`.

English is not required for: a heading, a table label, a link text, a diagram label, a comment in an example that the book wrote, a card category, a file name that a student sees, or the target of a link when a Spanish page exists.

This principle is above the older rule "translate what the English says, segment by segment". Where they conflict, the principle wins and the step records the difference in `translation/decisions.md`. Three limits stay:

1. Never change a fact, a number, a condition or a warning.
2. Never add a guarantee that the English does not make.
3. Never change code, except the comments and category words that `tools/loc_apply.py` manages.

## Approach

- **Upstream first.** The English repository has its own plan, `plans/es-review-upstream/`. It fixes the English text. The owner wants that plan to run first. Steps `d01`, `d02`, `r01` and `r02` of this plan can run at the same time as the upstream plan. Step `u01` then waits for the upstream merge, moves the pin and translates the difference. Every `c*` step comes after `u01`, so each sentence is edited once.
- **Decide first.** Step `d01` is the owner's. The record `records/d01-decisions.md` is already filled with the recommended answers. The owner changes what he does not want and adds the date. Each wording has an English back-translation, because the owner does not read Spanish.
- **Rule, check, then edit.** Step `r01` writes the decisions into the style guide and the glossary. Step `r02` adds deterministic checks that fail today. Each content step makes some of them pass. The last content step leaves none failing.
- **Small content steps, one at a time.** Each `c*` step fixes one kind of finding. Many of them touch the same PO files, so they run one after another (`jobs: 1` in `loop.yaml`).
- **Rebuild, then read cold.** Step `b01` rebuilds the three PDFs and the three EPUBs. Step `v01` gives the PDFs to a model that did not translate, review or fix the text. Step `z01` gives them to a native reader.
- **No batch job, no API key.** Every agent step is an interactive agent step on the subscription.

## How to change Spanish text (read this before any `c*` step)

The Spanish Markdown is not edited directly. The source of each translated file is a PO file under `translation/po/`. Tools apply the PO to the Markdown. The reviewer of 2026-11-30 did not run this workflow. The facts below come from `memory/`. Read the memory file named for each fact before you use it.

1. **Find the text.** `grep -rn "the Spanish text" translation/po/` finds the PO entry. The key of a PO file is the English path plus `.po`, for example `translation/po/lessons/intro.md.po` for `lessons/introduccion.md`. The map is `translation/path-map.yaml`.
2. **Edit the msgstr, then regenerate the Markdown.** Follow `memory/po-edits-and-waivers.md`, section "Edit a PO of an applied file". Use a scratch script with polib (`wrapwidth` 78). Keep every placeholder of the msgid once in the msgstr.
3. **A heading change** needs the anchors and the links: follow the four numbered commands in `memory/anchors-and-links.md`.
4. **A generated page** (`lessons/informatica/*.md`, the blocks between `BEGIN GENERATED` and `END GENERATED`, `lessons/indice.md`) is never edited by hand. Edit its source (`lessons/cs-source/`, an entry README, `lessons/book/locale/es.yaml`) and regenerate with the Spanish locale. Follow `memory/build-and-pdf-checks.md`. The Spanish locale needs `BOOK_LANG=es`. If the shell refuses a variable prefix, use the Python wrapper that the memory file describes.
5. **A fixed label** (a recurring heading, a bold lead-in, the acronym, a phase name) lives in `lessons/book/locale/es.yaml`. Follow `memory/edition-wording-rules.md`. Change `en.yaml` and `es.yaml` together when you add a key.
6. **A lint that now forbids the right Spanish** (for example I3 on a number format, or a do-not-translate token on a category word) is changed in step `r01` or `r02`, or it gets a waiver with `tools/waive_po.py`. Never edit around a lint in silence. Record each waiver.
7. **Before each commit**: `python3 -I tools/verify.py --fast`, `python3 -I tools/edition_checks.py --only <the check ids of your step>`, `python3 scripts/secret_guard.py`, `git diff --check`.
8. **If a tool refuses the edit** and the memory files do not explain why, stop. Set `status: blocked` and write the command and the message. Do not hand-edit the Markdown to pass.
9. **Text that only the Spanish edition has** (the credit to the English source, the house-word sentence, a note that an entry prints English words) has no English segment. Do not put it inside a `msgstr`. Declare it in `translation/edition-blocks.yaml`. Follow `memory/edition-only-blocks.md` (step `k02`).
10. **An old finding in a file that you change.** `verify.py --fast` checks every file that you touch. If it reports a finding in a segment that you did not change, and the finding is a term that step `r01` changed (check I7, for example `callback` or `computer-science`), correct that term in that file now with `translation/edition-terms.yaml`. This is inside your scope, because the file is. Write it in your record. For any other old finding, use a recorded waiver or stop.
11. **A file that the edition writes itself.** `translation/edition-authored.yaml` lists the few front-door files that are written in Spanish directly (first: the root `README.md`). Edit such a file directly. Follow `memory/edition-authored-files.md` (step `k03`). Do not add a file to the list without a decision of the owner or the plan manager.
12. **Files under `translation/`** (the path map, the waiver register, the anchors, the edition blocks) are in the scope of every content step. Change them only with the tools and the rules of the memory files.
13. **A tool that cannot do the edit.** The files under `tools/` are in the scope of every content step. You may extend a tool so that it can carry a correct Spanish form (for example a new row shape in `apply.py`, a Spanish word in a glossary rule, a new option). Rules: add or change a test for each tool change; never relax a check for text that is not the target of your step; never disable a check; run the tests of each tool that you change (`python3 -I tools/test_<tool>.py`); list each tool change and its reason in your record. If the right change is large or you are not sure that it is safe, stop and write it in "Resume notes".
14. **Scope of a content step.** From step `c14` on, each content step has the whole book in `touches` (`lessons/**`, `docs/**`, the entry READMEs, the root documents, `translation/**`, `tools/**`, the records folder). The reason: a change in one PO file or one tool often regenerates files in other folders. This is not a licence to change other text. Change only what your step names, plus the files that the tools regenerate because of it.

## Steps

| Step | Who | Goal | Depends on |
| --- | --- | --- | --- |
| [d01-decisions](./steps/d01-decisions.md) | operator | The owner approves or changes 12 decisions. | none |
| [d02-open-work](./steps/d02-open-work.md) | operator | Merge the review branch with the 7 fixed lines. Decide what happens to the old plan branch. | none |
| [k01-ci-pdf-gate](./steps/k01-ci-pdf-gate.md) | agent, light | Make the CI check `pdf-release` able to run: PyYAML, the Spanish locale, the default branch. | none |
| [r01-rules](./steps/r01-rules.md) | agent | Write the principle and the decisions into the style guide, the glossary and `decisions.md`. | d01 |
| [r02-edition-checks](./steps/r02-edition-checks.md) | agent | `tools/edition_checks.py`: deterministic checks for the systemic findings, with tests. | r01 |
| [u01-repin](./steps/u01-repin.md) | agent | After the English fixes merge upstream: move the pin and translate the difference. | d02, r02 |
| [c01-awk-block](./steps/c01-awk-block.md) | agent, light | Regenerate the English block of the AWK lesson in Spanish. | u01 |
| [k02-edition-blocks](./steps/k02-edition-blocks.md) | agent | Tools: a declared, checked list of blocks that only the Spanish edition has. | c01 |
| [c02-identity](./steps/c02-identity.md) | agent | Title pages, one subtitle, the credit to the English source, the license note. | r02 |
| [k03-authored-files](./steps/k03-authored-files.md) | agent | Tools: a declared, checked list of files that the edition writes itself. First file: the root README. | c02 |
| [c03-readme](./steps/c03-readme.md) | agent, light | README: links to the Spanish files, the table, the repository map. | c02 |
| [c04-english-artifacts](./steps/c04-english-artifacts.md) | agent, light | Remove the English PDFs and EPUBs from the root. | c03 |
| [c05-style-guide-file](./steps/c05-style-guide-file.md) | agent, light | `guia-de-estilo.md` becomes the real Spanish style guide. | r01 |
| [c06-intro](./steps/c06-intro.md) | agent | The introduction: step names, cross-references, link texts, the acronym, the house word. | c02, c05 |
| [c07-lesson-headings](./steps/c07-lesson-headings.md) | agent | One form for each recurring heading in the 15 lessons. | c06 |
| [c08-terms](./steps/c08-terms.md) | agent | One term for one thing across the corpus. | c07 |
| [c09-categories-book](./steps/c09-categories-book.md) | agent | Spanish card categories in the book prose. | c08 |
| [c10-categories-guides](./steps/c10-categories-guides.md) | agent | Spanish card categories in the study guides and their traces. | c09 |
| [c11-exercises-verify](./steps/c11-exercises-verify.md) | agent | Exercises and answer key agree with the programs. Run the verifier. | c10 |
| [k04-edition-code-patches](./steps/k04-edition-code-patches.md) | agent | Tools: the code lock accepts a declared patch of a locked file. First use: the exercise verifier accepts both languages. | c11 |
| [c12-diagram-labels](./steps/c12-diagram-labels.md) | agent, light | One form for decision labels and for terms in diagrams. | c11 |
| [c13-labels-and-vocabulary](./steps/c13-labels-and-vocabulary.md) | agent, light | "Lee más:", the language names, the index order. | c12 |
| [c14-wikipedia-links](./steps/c14-wikipedia-links.md) | agent | Spanish link targets where a Spanish page exists. A mark where it does not. | c13 |
| [c15-course-plan](./steps/c15-course-plan.md) | agent | The course plan: name, rubric letters, table glosses, small calques. | c14 |
| [c16-calques-and-numbers](./steps/c16-calques-and-numbers.md) | agent, light | Regional words, calques, number format. | c15 |
| [c17-example-comments](./steps/c17-example-comments.md) | agent, light | Spanish comments in example code that the book wrote. | c16 |
| [c18-humor](./steps/c18-humor.md) | agent | The approved humor wordings. A reviewed humor register. | c17 |
| [c19-openers](./steps/c19-openers.md) | agent | A voice pass on the opening paragraphs of each chapter. | c18 |
| [c20-file-names](./steps/c20-file-names.md) | agent | Spanish names for the files that a student sees. | c19 |
| [c21-repo-front](./steps/c21-repo-front.md) | agent, light | Move the translation scaffolding out of the root. | c20 |
| [h01-harvest](./steps/h01-harvest.md) | agent, light | Triage the findings of the paid batch pilot that are still open. | d02, c19 |
| [b01-rebuild](./steps/b01-rebuild.md) | script | Build the three PDFs and EPUBs twice. Compare the hashes. Commit. | c21, h01, k01 |
| [b02-pdf-check](./steps/b02-pdf-check.md) | agent, light | Look at the title pages, the contents and 12 sample pages of each PDF. | b01 |
| [c22-course-file-rename](./steps/c22-course-file-rename.md) | agent | Rename the files of the course document to `programa-del-curso` (decision D4), with the workflow paths. | b02 |
| [c23-pdf-findings](./steps/c23-pdf-findings.md) | agent | Correct what the first page check of the PDFs found (17 findings), and build again. | c22 |
| [v01-cold-read](./steps/v01-cold-read.md) | agent | A model that did not work on the text reads the three PDFs. | b02 |
| [v02-cold-read-fixes](./steps/v02-cold-read-fixes.md) | agent | Fix the accepted findings of the cold read. Rebuild. | v01 |
| [k05-audit-fixes](./steps/k05-audit-fixes.md) | agent | Close what the audit of the tool changes found: red checks, lost coverage, weak waivers. | v02 |
| [c24-last-findings](./steps/c24-last-findings.md) | agent | Correct the last findings of the third page check, and build again. | k05 |
| [z00-reader-package](./steps/z00-reader-package.md) | agent | Write the package for the native reader (what to read, what to mark, the open questions). | b02 |
| [k06-ci-green](./steps/k06-ci-green.md) | agent | Make the two workflows of the pull request pass (no English clone on the runner; one generated-page test). | z00 |
| [z01-native-reader](./steps/z01-native-reader.md) | operator | The owner sends the package to a native reader. | v02 |

## Operator touchpoints

The owner does three things.

1. `d01`: read 12 decisions in English, change what is wrong, add the date. About 20 minutes.
2. `d02`: say what to do with three branches. About 5 minutes.
3. `z01`: send the package to a native reader and record it.

## Parallelism

- `d01` and `d02` can be done at the same time.
- `k01` can run at once. It touches only the workflow and its records.
- `d01`, `d02`, `r01` and `r02` do not wait for the upstream plan.
- All `c*` steps run one after another. Many of them change the same PO files and the same generated pages.
- `h01` can run next to `c20` and `c21`. It touches other files.
- `loop.yaml` sets `jobs: 1`.

## Shared facts

- **Default branch.** `loop/es-v4`. The pre-push hook accepts only branches named `plan/*` or `rollout/*`, and only with `RALPH_PUSH=1`.
- **English source.** `translation/source.json` names the clone and the pinned commit `48a4429`. This plan does not change the pin.
- **Private files.** Never track `review/packets/`, `review/repo-bundle.zip`, `review/canaries.key.json`, `review/units.index.jsonl`, `loop/driver.out*`, `translation/work/`.
- **The old loop.** `loop/STOP` stays. Do not run `loop/ralph.sh`.
- **Runtime output** goes to `~/repo-work/aprende-a-programar-como-un-bicho-raro/v4-es-2/`. Never track it.
- **Card categories.** The Spanish words are `Reuniones`, `Programación`, `Depuración`, `Aprendizaje`. 30 entry families print them. 10 families are frozen and print the English words: `GoChallenge1`, `JavaChallenge1`, `KotlinChallenge1`, `LinqChallenge1`, `LinqChallenge2`, `ModernChallenge1`, `RustChallenge1`, `regex-dotnet`, `regex-pcre2`, `xaml` (`translation/localization-scope.yaml`).
- **A linked worktree is not complete.** It has no `translation/work/` folder and no virtualenv. Use the Python of the project virtualenv of the main checkout (it has `polib` and PyYAML; see `memory/old-loop-queue-and-tools.md`). Run `python3 tools/inventory.py` once before `python3 tools/inventory.py --check`.
- **A failure that exists before this plan.** `python3 tools/inventory.py --check` reports three files as `not in English tree and not owned`: `.github/workflows/context.yml`, `TRADUCTORIO.md` and `TRANSLATING.md`. Step `c04` is the first step whose gate runs that check. It fixes the ownership of the three files in `tools/inventory.py` (the file is in its `touches`).
- **Known test failures** of the tool suite are listed in `plans/archive/adopt-ralph/tools-test-baseline.txt`. A step must add no new failure.

## Risks

- **The PO workflow refuses an edit.** The tools were built for translation, not for editing. A step that cannot apply an edit stops and reports (rule 8 above). The owner or a stronger model then fixes the tool in a small extra step.
- **A lint protects the old wording.** Steps `r01` and `r02` change the rules first. A content step that still meets a lint uses a recorded waiver.
- **A fix changes the meaning.** Each content step compares the changed sentence with the English. Step `v01` reads the result cold. Step `z01` is the last check.
- **A model decides humor.** Every humor wording is in `d01` with a back-translation, and the native reader sees all of them in `z01`.
- **A rename breaks links.** Steps `c15` and `c20` use `tools/pathmap.py` and the anchor tools. `r02` checks that every local link has a target.
- **The CI check `pdf-release` is red on every pull request.** It stops at a missing Python module before it checks anything. Step `k01` fixes that early. Until then, a red `pdf-release` on a pull request of this plan is expected, and `controls` and `secret-guard` are the checks that count.
- **The reviewer missed errors.** The review read about 15 % closely. Steps `h01`, `v01` and `z01` exist for that reason.
- **The upstream plan is late.** Step `u01` blocks the content steps until the upstream plan merges. If the owner does not want to wait, he writes `upstream-first: no` in the `d02` record. Then `u01` is skipped and a later plan moves the pin.
