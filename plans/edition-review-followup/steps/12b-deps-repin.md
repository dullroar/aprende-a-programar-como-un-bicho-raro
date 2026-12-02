---
id: 12b-deps-repin
status: pending
depends_on: [12c-invitation]
touches:
  - "lessons/**"
  - "docs/**"
  - "src/**"
  - "README.md"
  - "RETO.md"
  - "CONTRIBUTING.md"
  - "SANDBOX-SETUP.md"
  - "TRANSLATING.md"
  - "TRADUCTORIO.md"
  - "GUIA-DEL-REPO.md"
  - "guia-de-estilo.md"
  - "requirements-es.txt"
  - ".github/workflows/*.yml"
  - "translation/**"
  - "tools/**"
  - "loop/CONFIG.yaml"
  - "memory/**"
  - "plans/edition-review-followup/records/deps.md"
  - "plans/edition-review-followup/steps/12b-deps-repin.md"
lane: none
gate: test -s plans/edition-review-followup/records/deps.md && grep -Eq '^new-pin:[ ][0-9a-f]{40}$' plans/edition-review-followup/records/deps.md && grep -q '^fuzzy-left:[ ]0$' plans/edition-review-followup/records/deps.md && grep -Fq 'Pillow' plans/edition-review-followup/records/deps.md && grep -Fq 'rand' plans/edition-review-followup/records/deps.md && grep -Fq 'glib' plans/edition-review-followup/records/deps.md && python3 -I tools/edition_checks.py && python3 -I tools/humor_register.py --check && python3 -I tools/lock_code.py --verify && python3 tools/pathmap.py --check && python3 scripts/build_indexes.py --check && python3 plans/edition-review-followup/check_transcript.py && python3 -I tools/verify.py --fast --since f780ee9b && python3 scripts/secret_guard.py --tracked && git diff --check
agent: operator
claimed_by: ""
claimed_at: ""
evidence: ""
---

# Take the dependency fixes from the English book by moving the pin

GitHub reports 58 Dependabot alerts on this repository. They have two causes, and both files are copies of the English files: `Pillow==12.2.0` in `lessons/book/requirements-pdf-lint.txt` (56 alerts), and `rand` 0.8.5 and `glib` 0.19.9 in `src/RustChallenge1/Cargo.lock` (2 alerts). The Rust files are frozen: the code lock requires them to equal the English files at the pin. The owner decided on 2026-12-02 that the English book is fixed first and that this edition takes the fix by moving the pin.

This step is `agent: operator` until the English change is merged. The plan manager then writes the new commit and the decisions in "Notes from the plan manager", puts the inputs in place, and changes the agent to `claude`.

## The owner's caution (it governs this step)

Some demos of this book need one exact language version or runtime to work. Some demos look like bugs or security holes on purpose, because the lesson shows the fault. Never accept a dependency change that the notes below do not list. Never "fix" an alert here by a local change to a frozen file. If the English kept a version on purpose, this edition keeps it too, and the record says why.

## Change

Read first: `plans/archive/bow-es/records/u01-repin.md` (the record of the last pin move: follow its order and commands), `memory/english-tree-import.md`, `memory/translate-py-workflow.md`, `memory/edition-code-patches.md`, `memory/edition-authored-files.md`, `memory/lock-code-and-pyc.md`.

1. **Pin.** Set `english_commit` in `translation/source.json` and in `loop/CONFIG.yaml` to the new commit. Import the English files that the edition takes. Rebuild the manifest, the source map and the lock lists with the tools. Refresh each declared code patch and each authored file hash (`python3 -I tools/edition_authored.py --check`, compare, then `--accept`).
2. **Translate only the changed units**, through `tools/translate.py --drafts` with your own Spanish, in the voice of the edition. Reuse every unchanged unit. No segment may stay fuzzy. The changes of the English since the old pin are small (the notes below list them).
3. **Requirements of the edition.** If `requirements-es.txt` or a workflow in `.github/workflows/` names a version that the English changed, make it agree.
4. **Run what the change touches.** `bash sandbox/run.sh src/RustChallenge1` if the notes say that a Rust file changed. The PDF lint fixture tests with the commands of `.github/workflows/pdf-release-gate.yml` if the Pillow version changed. If a tool is not available in your sandbox, say so in the record. The plan manager runs it.
5. **Record** `plans/edition-review-followup/records/deps.md`: `old-pin:`, `new-pin: <40 hex digits>` (at line start), `fuzzy-left: 0`, the changed files, and one row for each alert cause (Pillow, rand, glib): the version before and after, `fixed` or `retained`, the reason, and the evidence (the English commit, the test that ran). For a retained alert, copy the reason from the notes for the owner, who dismisses the alert on GitHub.

Alerts close on GitHub only when this branch reaches the default branch. Say that in the record. Do not close or merge the Dependabot pull requests 2 and 3. The owner closes them.

## Do not change

- Files outside `touches`. The `gate` command. A locked program by hand. Any fact, number, condition or warning that the English book has at the new pin.

## Notes from the plan manager

(The plan manager fills this in when the English change is merged.)

## Resume notes

(none)
