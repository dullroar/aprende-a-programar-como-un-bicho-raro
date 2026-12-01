---
id: u01-repin
status: pending
depends_on: [d02-open-work, r02-edition-checks]
touches:
  - translation/source.json
  - translation/po/**
  - translation/source-issues.md
  - translation/anchors.json
  - translation/path-map.yaml
  - translation/manifest.json
  - translation/locked-code.sha256
  - translation/localized-code.sha256
  - translation/ledger/**
  - plans/v4-es-2/records/u01-repin.md
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - SANDBOX-SETUP.md
  - src/**
  - plans/v4-es-2/steps/u01-repin.md
  - translation/exception-register.jsonl
  - translation/source-map.jsonl
  - loop/CONFIG.yaml
lane: none
gate: test -s plans/v4-es-2/records/u01-repin.md && grep -Eq '^(new-pin: [0-9a-f]{40}|skipped: upstream-first is no)$' plans/v4-es-2/records/u01-repin.md && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: ""
---
# Move the pin to the fixed English text and translate the difference

The owner wants the English fixes first. The plan `es-review-upstream` of the English repository corrects the English text (39 logged source issues and some additions). This step brings those changes into the Spanish edition before the editing steps start, so that the edits are made once.

## Before you start

- Read `plans/v4-es-2/records/d02-open-work.md`. If it says `upstream-first: no`, write `skipped: upstream-first is no` in `plans/v4-es-2/records/u01-repin.md` and finish.
- In the English clone (`english_clone_path` of `translation/source.json`), run `git fetch` and read `plans/archive/es-review-upstream/` or `plans/es-review-upstream/`. If its last step is not `done` on the default branch `master`, set this step to `blocked` with the reason "upstream plan not merged". Do not continue.

## Change

- This step is the only step that may change the pin. The owner authorized it for this plan (`AGENTS.md` rule 6: user instructions come first).
- Follow the cookbook that the archived plan rehearsed: `tools/impact.py` lists the Spanish units that a change of the English touches. Read `memory/english-tree-import.md` and `memory/translate-py-workflow.md` first. Read `plans/archive/v4-es-1b/steps/c01-synthetic-delta.md` to `c04-assert-reuse.md` for the commands.
- Move `english_commit` in `translation/source.json` to the new `master` commit. Import the changed English files. Translate only the changed units. Reuse every unchanged unit.
- Translate in the voice of the edition principle (`plans/v4-es-2/plan.md`). Use the glossary of step `r01`.
- For each row of `translation/source-issues.md` that the new English fixes, set its status to `fixed-upstream` with the commit.
- `plans/v4-es-2/records/u01-repin.md`: `old-pin:`, `new-pin:`, the number of changed units, the number of reused units, and the list of changed files.

## Done when

- The pin names the new commit, the changed units are Spanish, and `verify --fast` passes.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Notes from the plan manager (2026-11-30)

- The English plan is merged. The new `master` commit is `b5fd037`. Its plan is in `plans/archive/es-review-upstream/`, and all its steps are `done`.
- The English book is now v5 (it was v4). Where the Spanish edition names the version of the English book, it must say v5 after this step. Follow the rules of the edition for its own label.
- The English change is large: 104 files, with new outcome lists in 10 chapters and 15 lessons, a new part of the introduction, and a graduate track in the curriculum. If you cannot finish in one session, commit what is complete and write the rest in "Resume notes". The next session continues.

## Resume notes

(none)
