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
agent: claude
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

Written 2026-12-02.

- The English change is merged (English pull request 66). The new `master` commit is `29a2d0e50ee2ade69de06b8e319b7c73155e2c69`. The old pin is `17b5785d1d43c4e10f8ec55412597ecb57667e19`. The English book is still version 6.
- The English clone is already checked out (detached) at the new commit. The tools read it themselves. Do not run `git -C` on the clone (the sandbox denies it). Use the inputs below.
- Inputs: the folder `translation/work/upstream/` of this worktree (ignored by Git), and the same files at `/home/lehmer/repo-work/aprende-a-programar-como-un-bicho-raro/edition-review-followup/upstream/`: `changed-files.txt` (15 changed English files), `english.diff` (142 lines; without plans, PDF, EPUB and `Cargo.lock`), `tree-old/` and `tree-new/` (the complete English trees at the old and the new pin).
- The 15 changed files have two origins:
  - English pull request 65 (CI and small text): `.github/workflows/pdf-release-gate.yml` (runs the new outline tests), `lessons/book/test_cs.py`, `lessons/book/VERSIONS.md`, `lessons/cs-source/index.md`, `lessons/cs/README.md`, two study guides (`concepts/comparative-machine-design.md`, `languages/regex-engines-and-sed.md`), `src/cmake/README.md` (a stray backtick), and the four English PDF and EPUB files, which this edition does not keep.
  - English pull request 66 (dependencies): `lessons/book/requirements-pdf-lint.txt`, `src/RustChallenge1/Cargo.toml`, `src/RustChallenge1/Cargo.lock`.
- Dependency decisions of the English (all three fixed, none retained). Each was checked for a deliberate pin before the change:
  - Pillow 12.2.0 to 13.0.0. Development-only, for the preview images of `lint_pdf.py`. The lint tests pass on both versions and the English CI built and linted the PDFs with 13.0.0.
  - `rand` 0.8.5 to 0.8.6. One unseeded call in the Rust demo. Tests pass on Rust 1.75.
  - `gtk4` 0.8.2 to 0.9.7, which moves `glib` 0.19.9 to 0.20.12. No source change. `rust-version` stays 1.75. The lock keeps older versions of six transitive crates so that the entry builds on 1.75. The demo was run in its container before and after: same window, same three rows.
- `src/RustChallenge1` is a frozen family: import its two files as they are. The lock lists take the new hashes. `bash sandbox/run.sh src/RustChallenge1` does not cover this entry (it has no `check.sh`, in English too). Do not try to run the Rust container. Write in the record that the evidence for the Rust demo is the English run.
- The workflow `.github/workflows/pdf-release-gate.yml` of this edition differs from the English on purpose (see `translation/tooling-allowlist.txt`). Keep the differences of the edition and take the new test lines if the tests exist here.
- If the Python environment still has Pillow 12.2.0, the plan manager updates it after this step. Say so in the record. Do not run `pip`.

## Resume notes

All work of the step is done. The record is `records/deps.md`.

One gate part could not pass in my sandbox: `python3 -I tools/verify.py --fast --since f780ee9b` reports I23 ("Mermaid CLI is not installed") on every file with a diagram. The sandbox has no `mmdc` and no Chromium. Every other finding was fixed (two waiver ids re-keyed). Run the gate where `mmdc` is on `PATH` (see `plans/v4-es-2/records/c11-verify.md`). Also update the Python environment to Pillow 13.0.0.
