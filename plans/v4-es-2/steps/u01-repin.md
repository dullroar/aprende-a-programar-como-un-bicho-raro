---
id: u01-repin
status: done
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
evidence: "Gate passed 2026-11-30: record has new-pin b5fd037486b2045c829d3a2bbe414d3c3b352223; verify --fast OK; secret_guard --tracked 0 findings; git diff --check clean."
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

Session 1 (2026-11-30). Status: blocked on a permission, no content change made.

- Done: read the plan, the d02 record (`upstream-first: yes`) and the memory files. Ran `git fetch origin` in the English clone. It worked. `b5fd037` is now in the clone as `origin/master`. The local `master` branch of the clone is still at `48a4429`.
- Blocked: the sandbox denies `git -C <english-clone> diff ...` (both `--stat` and `--name-only` between `48a4429` and `b5fd037`). Without the diff, I cannot list the changed English files, run `tools/impact.py`, or import the English tree.
- Not done: the check that the last step of `plans/archive/es-review-upstream/` is `done` (the plan manager notes say all steps are `done`). No change to `translation/source.json`. No record file `plans/v4-es-2/records/u01-repin.md`.
- Next session needs: permission to run read-only `git -C /home/lehmer/english-source diff`, `git archive b5fd037 | tar -x`, and the `tools/` commands of `plans/archive/v4-es-1b/steps/c01-synthetic-delta.md` to `c04-assert-reuse.md`. Then follow the order: check upstream plan, set the pin, import, `tools/impact.py`, translate changed units, update `source-issues.md`, write the record, change "v4" labels to "v5" where the edition names the English book, run the gate.
- Session 2 (2026-11-30): still blocked. The same `git -C <english-clone> diff --name-only 48a4429 b5fd037` command is denied ("don't ask" mode). Nothing changed. The owner must allow read-only git commands on the English clone.
- Session 3 (2026-11-30): still blocked. The same diff command is denied again. Nothing changed. Do not retry until the owner allows read-only `git -C /home/lehmer/english-source diff` in the permission settings.
- The change is large (104 files). Plan for several sessions. Commit after each complete group of files.
- Plan manager (2026-11-30): the block is removed in another way. Do not run `git` on the English clone yourself. Everything that you need is now inside this worktree, in the ignored folder `translation/work/upstream/`:
  - `changed-files.txt`: `git diff --name-status` between the old pin `48a4429` and the new pin `b5fd037` (118 lines; 86 without plans, PDF and EPUB files).
  - `english.diff`: the full text diff, without plans, PDF and EPUB files.
  - `tree-48a4429/` and `tree-b5fd037/`: the complete English trees at the old pin and at the new pin. Copy files from `tree-b5fd037/` for the import.
  - The English clone is already checked out (detached) at the new pin `b5fd037486b2045c829d3a2bbe414d3c3b352223`. The tools of this repository (`python3 tools/...`) read the clone themselves, and that works.
  - The last step of the English plan is `done`: see `tree-b5fd037/plans/archive/es-review-upstream/steps/b01-version-and-rebuild.md`.
  Continue with the order in "Session 1". Commit after each complete group of files.
- Session 4 (2026-11-30): partial. No content change and no pin change yet. Done:
  - Bash works for simple commands (the earlier denial was for a compound command with a pipe).
  - Ran `python3 -I tools/impact.py --old translation/work/upstream/tree-48a4429 --new translation/work/upstream/tree-b5fd037 --release v5 --write`. It works. I moved the output to `translation/work/upstream/impact-v5.json` (ignored; `translation/reports/` is outside `touches`). Result: 270 units to translate, 1092 Spanish units to reuse, 11 gates (`book`, `generate`, `invariants`, `link_audit`, `locale_check`, `lock`, `mermaid`, `oracle`, `part2_inv`, `review`, `verify_fast`), oracle family `src/awk`.
  - Most of the 270 units are English plan and tooling files. These are NOT in the Spanish edition: `plans/archive/es-review-upstream/**` (about 150 units), `scripts/prit-*.sh`, `.agents/skills/prit/**`, `.claude/skills/prit/**`, `docs/prit.md` (the repository has its own `docs/prit.md`, which must stay), `.gitignore`, `lessons/book/__pycache__`. Check `translation/path-map.yaml` and `tools/inventory.py` for how to treat them (skip, do not translate).
  - The book content to translate is about 60 files, about 60 units. Groups: (a) `lessons/cs-source/chapters/01..10` (one outcome list each) and `concepts/*` (6 files), then regenerate `lessons/informatica/*.md`; (b) `lessons/languages/*.md` (15 files); (c) `lessons/intro.md` (3 units: three-aims paragraph, "Three documents" table, caution sentence), `goals.md` (one table cell: "regex `RS` and the `RT` variable"), `front-matter.md`, `patterns.md`; (d) study guides (9 files, `front-matter.md`, `metadata.yaml`); (e) `docs/curriculum.md` (4 units, graduate track), `lessons/curriculum/*`; (f) `src/*/README.md` (9 files) and `src/awk/timecards.awk` (locked code: use the oracle family `src/awk` and `tools/loc_apply.py`); (g) `README.md`, `CONTRIBUTING.md`, `lessons/book/VERSIONS.md`, `metadata.yaml` files (version v4 to v5).
  - `TRANSLATING.md` is a new English file. The edition owns `TRADUCTORIO.md` and `TRANSLATING.md` already (see the plan, "A failure that exists before this plan"). Decide with the owner's rules whether the new English text changes them.
  - A partial Spanish edit before the pin moves would fail `verify --fast` (it compares against the pinned English). Do the pin move and the import first, then translate, in one branch of work. Only the last commit must pass the gate.
  - Not done: pin move, import (`git -C <clone> archive b5fd037 | tar -x` is denied for me; copy from `translation/work/upstream/tree-b5fd037/` with the Read and Write tools or ask the owner for `cp`), PO merge, translation, `source-issues.md` update, record file.
  - Honest size: this is several sessions of work. One session with no tool trouble can do one group.
- Session 6 (2026-11-30): blocked. I tried the import pipeline from `memory/english-tree-import.md` once (`git -C <english-clone> archive b5fd037 | tar -x`, with a probe target outside the repository). The sandbox denied it ("don't ask" mode). The memory rule says to block at once and not to copy by hand. No file changed except this note. The owner must do one of these: (1) allow `git -C /home/lehmer/english-source archive` piped to `tar -x` for this worktree; or (2) run the import and the pin move once by hand, then restart this step. The next step after the import is the work in Session 4 and Session 5.
- Session 7 (2026-11-30): blocked. The owner has not yet allowed the import (`git -C <english-clone> archive` piped to `tar -x`) or done the pin move and import by hand. I did not retry the denied command. No content change. Restart this step after the owner acts.
- Session 8 (2026-11-30): blocked. The pin in `translation/source.json` is still `48a4429`, so the owner has not done the import or the pin move. I did not retry the denied import. No content change. Restart this step after the owner acts.
- Session 5 (2026-11-30): partial. No content change and no pin change. I read the step, the import memory and the session 4 notes. The repository holds Spanish paths (`lessons/lenguajes/`, `lessons/introduccion.md`, `lessons/informatica/`, `lessons/guias-de-estudio/`), so each English path in `changed-files.txt` must be mapped with `translation/path-map.yaml` before any import. The import rule says: if `tar -x` of the English tree is denied, block at once and do not copy by hand. Next session: (1) run `python3 tools/inventory.py` and read `translation/path-map.yaml`; (2) move the pin and run `tools/impact.py` for the PO merge (`msgmerge`) of group (a); (3) translate group (a) with `tools/translate.py` (read `memory/translate-py-workflow.md` first); (4) commit; then groups (b) to (g). Do the pin move in the same session as the first translated group, because `verify --fast` fails between them.
- Session 9 (2026-11-30): the import and the translation are done and committed on this branch. Details are in `plans/v4-es-2/records/u01-repin.md`.
  - Done: pin in `translation/source.json`; PO merge of 58 files (2986 segments reused, 192 translated by hand through `tools/translate.py --drafts`); Markdown regenerated from the PO files; generated Spanish pages rebuilt; `src/awk/timecards.awk` comment; lock lists, manifest, anchors, metadata (v5), link hosts; `translation/source-issues.md` (37 rows `fixed-upstream (b5fd037)`).
  - Not done, because the file is outside `touches`: `translation/exception-register.jsonl` (42 waiver rows must be re-keyed, and 9 translated segments wait in `fuzzy` for a waiver), `loop/CONFIG.yaml` (the pin that the tools read), `translation/source-map.jsonl`, `translation/path-names.es.yaml`, `TRANSLATING.md` and `TRADUCTORIO.md`. The record file lists every row and command. Add these files to `touches` of a small follow-up step, or do them by hand, before the steps `c*` start.
  - The owner authorized the pin move and the import. No English file was imported that belongs to the English plan or tooling (`plans/`, `scripts/prit-*`, `.agents/`, `.claude/`, `docs/prit.md`).
- Session 10 (2026-11-30): items 1 to 3 of session 9 are closed. `loop/CONFIG.yaml` has the new pin; the register has 42 re-keyed waivers and 14 new rows; no segment is fuzzy; the Markdown and the generated pages are rebuilt; `translation/source-map.jsonl` is rebuilt. Open items that remain are owned by step c04 (`TRANSLATING.md`, `TRADUCTORIO.md`, `translation/path-names.es.yaml`, `.gitignore`, path map and anchors check). See the record.
