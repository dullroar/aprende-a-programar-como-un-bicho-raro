---
id: u01-repin
status: done
depends_on: [d01-decisions]
touches:
  - lessons/**
  - docs/**
  - src/**
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - SANDBOX-SETUP.md
  - TRANSLATING.md
  - TRADUCTORIO.md
  - GUIA-DEL-REPO.md
  - guia-de-estilo.md
  - translation/**
  - tools/**
  - loop/CONFIG.yaml
  - memory/**
  - review/editors/**
  - plans/bow-es/records/**
  - plans/bow-es/steps/u01-repin.md
lane: none
gate: test -s plans/bow-es/records/u01-repin.md && grep -Eq '^new-pin: [0-9a-f]{40}$' plans/bow-es/records/u01-repin.md && grep -q '^fuzzy-left: 0$' plans/bow-es/records/u01-repin.md && test "$(grep -c 'Prefer to read in English' README.md)" -eq 1 && ! grep -rq 'Prefieres leer en español' README.md lessons docs && grep -q 'cinco dimensiones' docs/programa-del-curso.md && python3 -I tools/edition_checks.py && python3 -I tools/humor_register.py --check && python3 -I tools/lock_code.py --verify && python3 tools/pathmap.py --check && python3 scripts/build_indexes.py --check && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T19:27:45Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Move the pin to English version 6 and translate the difference

The English plan `bow` is merged. This step brings its changes into the Spanish edition. The plan manager writes the new commit in "Notes from the plan manager" below before this step starts, and puts the inputs in `translation/work/upstream/` (ignored folder): `changed-files.txt`, `english.diff`, and the English trees at the old pin and at the new pin.

Read first: `plans/v4-es-2/records/u01-repin.md` (the record of the first repin: it worked, follow its order and its commands), `memory/english-tree-import.md`, `memory/translate-py-workflow.md`, `memory/edition-code-patches.md`, `memory/edition-authored-files.md`, and `TRANSLATING.md` of the new English tree (it has new sections for translators: the pointer paragraph and the outline).

## Change

1. **Pin.** Set `english_commit` in `translation/source.json` and in `loop/CONFIG.yaml` to the new commit. Import the English files that the edition takes (not the English plans, `.agents/`, `.claude/`, `scripts/prit-*`, PDF and EPUB files). Rebuild the manifest, the source map and the lock lists with the tools. Refresh each declared code patch (`translation/edition-code-patches.yaml`) and each authored file hash (`python3 -I tools/edition_authored.py --check`, then compare `README.md` with the changed English README and run `--accept`).
2. **Translate only the changed units**, through `tools/translate.py --drafts` with your own Spanish (no model backend), in the voice of the edition principle (`plans/bow-es/goal.md`), with the glossary and `translation/edition-terms.yaml`. Reuse every unchanged unit. Re-key the waivers whose segment ids moved. No segment may stay fuzzy.
3. **The pointer paragraph** (decision D1 of `plans/bow-es/records/d01-decisions.md`). The English source now has a paragraph in Spanish, "¿Prefieres leer en español? ...", near the front of the README and of the three documents. This edition does not print it. At each of those four places the edition prints the English paragraph of decision D1 (`d01-readme` in the root `README.md`, which the edition writes directly; `d01-book`, `d01-guides`, `d01-course` in the three documents). Choose the mechanism that the tools carry most cleanly and say which in the record: the `msgstr` of that segment is the English paragraph with a recorded waiver for each check that expects Spanish, or the segment is emptied by a declared rule and an edition block carries the paragraph. The edition checks that forbid English in prose must allow exactly these paragraphs, by their text, and nothing more. Add a test.
4. **The outline.** The English build scripts now give parts and new chapter numbers. Import them as the tooling rules say (`translation/tooling-allowlist.txt` lists the files that differ from the English on purpose: keep the edition's differences, take the new logic). The part titles and any new label go in `lessons/book/locale/es.yaml` and `en.yaml` with the Spanish names of decision D2. Step `a01` checks the result in depth: here it is enough that the Spanish build runs and `python3 lessons/book/build.py --outline` (with `BOOK_LANG=es`) prints the outline.
5. **Edition corrections that the English now has.** The earlier plan corrected some places in Spanish only (the chapter table of the guides, cross-reference titles). Where the new English text has its own correction, the Spanish follows the English and keeps one form.
6. **The version.** Decision D3: every place that names the version of the English book says v6 (the credit edition block, the metadata, `VERSIONS.md`, the README).
7. **Source issues.** In `translation/source-issues.md`, set each row that the new English corrects (SI-040 to SI-048, and any older open row that it corrects) to `fixed-upstream` with the commit.
8. `plans/bow-es/records/u01-repin.md`: `old-pin:`, `new-pin: <40 hex digits>` (at line start), the counts of changed and reused segments, the list of changed files, the mechanism of the pointer paragraph, the tool changes, and the line `fuzzy-left: 0`.

This step is large. Commit after each group of files (the pin and the import first, then concepts, lessons, guides, course document, entry READMEs, root documents). If you cannot finish in one session, write exact "Resume notes" and commit.

## Notes from the plan manager

- The English plan `bow` is merged. The new `master` commit is `17b5785d1d43c4e10f8ec55412597ecb57667e19`. The old pin is `b5fd037486b2045c829d3a2bbe414d3c3b352223`. The English book is version 6.
- The English clone is already checked out (detached) at the new commit. The tools read it themselves.
- Inputs in the ignored folder `translation/work/upstream/` of this worktree: `changed-files.txt` (name and status of each changed English file), `english.diff` (the text diff, without plans, PDF and EPUB files), `tree-old/` and `tree-new/` (the complete English trees at the old and the new pin), `outline-en.txt` (the output of `python3 lessons/book/build.py --outline` in the new English tree).
- Read `tree-new/TRANSLATING.md` (sections "The paragraph that points to the other edition" and "The outline") and `tree-new/plans/archive/bow/records/` (what the English steps changed: `a01-outline.md` has the mechanism of the chapter numbers).
- The English changed one comment in `src/regex-pcre2/timecards.c`. That family is frozen here: the file is imported as it is, and the lock lists take its new hash.

## Do not change

- Files outside `touches`. The `gate` command. A locked program. Any fact, number, condition or warning that the English book has at the new pin.

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
