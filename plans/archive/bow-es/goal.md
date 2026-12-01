# Goal: bow-es

## Ralph loop prompt

> You work on plan `bow-es` in this repository, the Spanish edition *¡Aprende a programar como un bicho raro!* of the English book *Learn Programming the Weird Way!*.
> Read `AGENTS.md`, then `plans/bow-es/goal.md` and `plans/bow-es/plan.md`.
> Open the step file that you were given. Work on the branch that you were given, never on `loop/es-v4`.
> Do only that step. Change only the files in `touches`.
> Read `plans/bow-es/records/d01-decisions.md` for what the owner decided.
> Run the `gate` command. If it fails, find the cause and correct it. Do not weaken or delete the gate.
> Commit your work. If you cannot finish, write what remains under "Resume notes" in the step file and commit.
> Never write secrets or personal data in any file.

## Goal

The Spanish edition follows the English book at version 6 and is ready for its first native reader.

1. **The edition follows the new English text.** The English plan `bow` gave the book an outline (parts, concept chapters 1 to 10, maps with no number), made every chapter reference agree with the printed book, corrected the rubric and seven faults that the cold read of this edition found, and added a paragraph that points to this edition. This plan moves the pin and brings all of that into Spanish.
2. **Each edition names the other, in the other language.** The README and the three documents of this edition each have one short paragraph in English, near the front, that points to the same English document: README to README, book to book, guides to guides, course document to curriculum.
3. **The last polish of the page checks is done**, so that the reader meets no defect that a model could have removed.
4. **The package for the native reader names the right pages.**

## Edition principle (from the owner)

The edition acknowledges its English source. After that it reads as if a Spanish speaker wrote it. English stays only where it is required: the file name `README.md`, keywords of programming languages, program output of the 10 frozen families, titles of cited works, and the one pointer paragraph. Keep the humor. The level is senior and graduate: a survey of computer science through old and new languages, with security (read a program as an adversary would) and thinking without the usual constraints.

## Done when

- Every step is `done`, the three documents are built again with equal hashes on two builds, a reader has looked at the pages (step `b02`), and the checks of the pull request pass.

## Not in this plan

- The read by a native speaker (step `z01-native-reader` of plan `v4-es-2` stays open for the owner).
