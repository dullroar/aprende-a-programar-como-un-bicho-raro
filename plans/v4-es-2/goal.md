# Goal: v4-es-2

## Ralph loop prompt

Use this prompt for each loop iteration. It has no chat history, so keep it complete.

> You work on plan `v4-es-2` in this repository. It fixes the Spanish edition of a programming book after a review.
> Read `AGENTS.md`, then `plans/v4-es-2/goal.md` and `plan.md`. Read the section "How to change Spanish text" of `plan.md` before you edit any Spanish file.
> Open the step file you were given. Work only in the worktree you were given, on its branch.
> Do only that step. Change only the files in `touches`.
> The step names findings such as F03. Read those rows in `plans/v4-es-2/review-2026-11-30.md`. Check each finding against the current file before you fix it. If the text is already correct, say so in the evidence.
> Read `plans/v4-es-2/records/d01-decisions.md` for the wording that the owner approved. Never invent a different wording for a decided item.
> Run the `gate` command. If it fails, find the cause and fix it. Do not weaken or delete the gate.
> When the gate passes, set `status: done` and write `evidence` (command, result, date). Commit.
> If you cannot finish, keep `status: in_progress`, write what remains under "Resume notes" in the step file, and commit.
> If you are blocked, set `status: blocked` and write the reason. Do not guess. A Spanish wording that you are not sure of is a reason to stop and list the options.
> Never write secrets or personal data in any file. Write plans, records and commit messages in Simplified Technical English. Write the book text in natural Spanish (see the edition principle in `plan.md`).

## Goal

The Spanish edition reads as if a Spanish-speaking author wrote it. It names its English source on the title pages. English stays only where it is required: `README.md`, `LICENSE`, `CONTRIBUTING.md`, `AGENTS.md`, programming-language keywords, identifiers, program output and tool names. The book, the study guides and the course plan use one term for one thing, agree with what the programs print, keep the humor, and are rebuilt from the fixed sources. A second model and then a native reader check the result.

## Done when

- `python3 -I tools/edition_checks.py` exits 0 (the checks that step `r02` adds).
- `python3 -I tools/verify.py --fast` exits 0.
- The three PDFs and three EPUBs in the root are rebuilt from the fixed sources, and two builds give the same hashes.
- No English PDF or EPUB is tracked in the root.
- `review/cold-read-*.md` has no open finding of severity high.
- `review/editors/` holds the package for the native reader, and `plans/v4-es-2/records/z01-sent.md` says that the owner sent it.

## Out of scope

- A new translation of any file. This plan edits the existing translation.
- A change to the English repository. The upstream changes are in `plans/es-review-upstream/` of that repository.
- The batch Jury of the archived plan `v4-es-1b`. This plan needs no batch job and no API key.
- Publication (a release tag, a release upload). That needs the owner to say "publish".
- A change to the code of an entry, except the comments and category words that the localization tools already manage.
