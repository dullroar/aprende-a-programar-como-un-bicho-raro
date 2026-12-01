---
id: c09-categories-book
status: done
depends_on: [c08-terms]
touches:
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - SANDBOX-SETUP.md
  - translation/po/**
  - translation/anchors.json
  - translation/exception-register.jsonl
  - translation/decisions.md
  - translation/glossary.es.yaml
  - translation/dnt.txt
  - translation/category-english-allow.txt
  - plans/v4-es-2/steps/c09-categories-book.md
  - translation/edition-blocks.yaml
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
lane: none
gate: python3 -I tools/edition_checks.py --only E09 --paths 'lessons/*.md' 'lessons/lenguajes' 'lessons/informatica' 'lessons/cs-source' 'docs' README.md RETO.md && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T06:30:19Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Spanish card categories in the book prose

Finding F03. Decision D11. The programs of 30 families print `Reuniones`, `Programación`, `Depuración`, `Aprendizaje`. The prose still says `Meetings`, `Coding`, `Debugging`, `Learning`.

Scope of this step: `README.md`, `RETO.md`, `docs/`, and under `lessons/`: the root chapters except `exercises.md` and `respuestas.md`, `lenguajes/`, `cs-source/` and the generated `informatica/`. The study guides are step c10. The exercises and the answer key are step c11.

## Change

- Add `--paths` to `tools/edition_checks.py` if step r02 did not: it limits a run to the given files or folders.
- In prose that states the shared challenge ("recorre en ciclo ..."), write the four Spanish words. The frozen challenge sentence in `translation/glossary.es.yaml` (`timecard_rule.es`) changes too.
- The do-not-translate rule protects the four English words (`translation/dnt.txt`, and placeholders in PO entries). Read `memory/po-edits-and-waivers.md` ("A DNT Debugging cannot become Depuración"). Change the rule so that a category word is translatable in prose. If the tool cannot do that, use recorded waivers.
- Where a paragraph, a table row or a block shows the literal output or the literal code of one entry, look at that entry's family in `translation/localization-scope.yaml`:
  - `localizing`: the text must show what the program prints now. Copy the words from the program file.
  - `frozen` (10 families): keep the English output. Add the line to `translation/category-english-allow.txt`. At the first such place in each chapter add the sentence of decision D11.
- Diagram labels and `accDescr` text follow the same rule.

## Done when

- Check E09 passes for the paths of this step.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

BLOCKED (2026-11-30). No content was edited.

Reason: the `gate` uses `tools/edition_checks.py --paths ...`. That option does not exist. Step r02 did not add it. The step text says to add it. But `tools/` is not in `touches`, so a change to `tools/edition_checks.py` would fail the scope check of the driver.

Facts found:
- `python3 -I tools/edition_checks.py --only E09 --summary` reports 160 failures today.
- `--list` shows E09 as "No English card category outside the allowed output lines". The check is in `tools/edition_checks.py` (`check_e09`). It reads the allow list `translation/category-english-allow.txt`.

Options for the owner or plan manager:
1. Add `tools/edition_checks.py` (and its test) to `touches` of this step. Then an agent adds `--paths` and does the edits.
2. Add `--paths` in a small extra step before c09.

Work that remains after that: edit the 160 places through the PO workflow (see plan.md), change `timecard_rule.es` in the glossary, change the DNT rule for category words, and add frozen-family lines to the allow list with the D11 sentence.

PARTIAL (2026-11-30, second run). Status stays `in_progress`. The gate does not pass yet: E09 reports 23 failures (`lessons/patrones.md` 2, `lessons/respuestas.md` 21).

Done in this run:
- `tools/edition_checks.py` has the option `--paths` (files, folders and segment patterns). `tools/test_edition_checks.py` has 3 new tests. The corpus is limited in `Ctx.corpus()`.
- The category words are Spanish now in: `README.md`, `RETO.md`, `lessons/introduccion.md` (prose and accDescr), `lessons/lenguajes/apl.md`, `awk.md`, `m4.md`, `make-cmake.md`. The method: add the English key of the file to `translation/part2/category-localized-prose.txt` (and `category-localized-md.txt` for `lessons/languages/awk.md`, which has a fenced `split("...")` line), then `python3 -I tools/apply.py <English key> --write`, then restore the generated blocks (apply writes them in English; they are rebuilt by the build). Two msgstr edits were needed: `make-cmake.md.po` entry `s-50514259c62f-0026` ("**Depuración significa** ..." so that the bold-only word rule does not keep `Debugging`).
- Frozen family: `lessons/lenguajes/regex.md` line 62 is the PCRE2 pattern (frozen). It is in `translation/category-english-allow.txt`. The D11 sentence is an edition block (`categories-english-regex` in `translation/edition-blocks.yaml`).
- `verify --fast` passes for all touched files. (I23 needs `npm ci` in `lessons/book/diagrams`. I ran it and removed `node_modules` and `lessons/book/out` after.)

Why the rest is blocked (tool gaps; the tools are outside `touches`):
1. `lessons/patrones.md` line 83: two Mermaid node labels `C1["destino de NEXT-CARD: Meetings"]` and `C2[...Coding]`. Their msgstr must keep the `⟦DNT_0001⟧` placeholder (segment.py: "I2/I10 failed ... dropped"). `apply.localize_category_words` changes only `accDescr:` and `state "` lines of a Mermaid block, not node labels. If `patrones.md` goes in the prose list, the accDescr becomes Spanish and the labels stay English, and invariant I13 fails (mixed words). So `patrones.md` is left as it was.
2. `lessons/respuestas.md` (the gate includes it through `lessons/*.md`, although the step text gives it to c11): the sample outputs in fenced blocks inside list items are indented. `apply.localize_category_rows` uses `^` and needs a TAB, so it does not touch indented rows (lines 159, 183-185, 203, 211-215, 229-230, 252-254). Rows with spaces (lines 17-19, 93-94, with English comments after `<-`) never match. The prose lines convert well (tested), but the file then mixes both forms and I13 fails. All families in that file are `localizing`, so every row must show the Spanish words.
3. `translation/glossary.es.yaml` `frozen.timecard_rule.es` and `lessons/book/locale/es.yaml` `study_guides.shared_challenge` still say `Meetings`, `Coding`, ... `tools/glossary_check.py` requires the English words in code font in `timecard_rule.es`, and `tools/test_glossary_check.py` tests that. The shared-challenge paragraph is also checked by I11. Change them together with the tool (the guides are step c10).
4. `translation/dnt.txt` is generated by `tools/dnt.py` from the frozen sources (the 10 frozen families still print the English words), and `dnt.py --check` runs in `verify --fast` when the file changes. So the DNT list cannot lose the four words. The working rule is the category passes of `apply.py` (the two lists in `translation/part2/`).

Needed to finish (plan manager): add `tools/apply.py` and its tests (`tools/test_apply*.py`) to `touches`, and `tools/glossary_check.py` with `tools/test_glossary_check.py` for item 3. Changes: (a) the row pass of `localize_category_rows` allows leading blanks and space-separated rows; (b) the Mermaid branch of `localize_category_words` also converts node-label lines; (c) `glossary_check` accepts the Spanish words in `timecard_rule.es`. Then: add `lessons/patterns.md` and `lessons/answers-key.md` to both lists in `translation/part2/`, apply, restore the generated blocks, translate the English comments in the fenced rows of `respuestas.md` only if c11 allows, and run the gate.

- Third run (2026-11-30): state checked again. E09 still reports the same 23 failures (`lessons/patrones.md` 2, `lessons/respuestas.md` 21). No edit was possible inside `touches`: the fix needs `tools/apply.py`, `tools/test_apply*.py`, `tools/glossary_check.py` and `tools/test_glossary_check.py`, and these are not in `touches`. Status stays `in_progress`. Owner: add those files to `touches` (or move `respuestas.md` out of the gate paths to step c11) and run again.
- Fourth run (2026-11-30): E09 still reports 23 failures (same files). `touches` still has no `tools/apply.py`, `tools/test_apply*.py`, `tools/glossary_check.py` or `tools/test_glossary_check.py`. No edit made. Status stays `in_progress`. The owner must add those files to `touches` (see "Needed to finish" above).
- Fifth run (2026-11-30): E09 still reports 23 failures (same files). `touches` still lacks `tools/apply.py`, `tools/test_apply*.py`, `tools/glossary_check.py` and `tools/test_glossary_check.py`. No edit made. Status stays `in_progress`. Blocked on the same owner action.
- Plan manager (2026-11-30): option 1 is chosen. `tools/edition_checks.py`, `tools/test_edition_checks.py` and `tools/fixtures/edition/**` are now in `touches`. Add the `--paths` option with a test, then do the edits of this step.

- Plan manager (2026-11-30): `tools/**` is now in `touches`. Read rule 13 of "How to change Spanish text" in the plan. Make the three tool changes with tests, then finish the edits. `lessons/respuestas.md` stays in this step.
- Sixth run (2026-11-30). PARTIAL. E09 now passes for all gate paths ("E09 ok"). Done: `tools/apply.py` (row pass accepts indent and space-padded rows and keeps the spacing; Mermaid node labels in quotes; the last `Meetings)` of the category list), 2 new tests in `tools/test_apply.py`; `patrones.md` and `respuestas.md` (from `lessons/patterns.md` and `lessons/answers-key.md`) regenerated; `timecard_rule.es` and `study_guides.shared_challenge` are Spanish (`glossary_check.py` already accepts both forms; I fixed its test `test_category_without_code_font_is_caught`). `secret_guard --tracked` and `git diff --check` pass. All file checks of `verify --fast` pass (I23 needs `npm ci` in `lessons/book/diagrams`; removed after).
  Still failing in `verify --fast`, not caused by this step (I did not touch these files):
  1. `pathmap --check`: `TRADUCTORIO.md` and `TRANSLATING.md` have no row in `translation/path-names.es.yaml` (a human names them); `path-map.yaml` and `path-map-report.md` are stale.
  2. `tools/test_apply.py` `Identity.test_every_authored_file`: edition block `versions-source-line` in `translation/edition-blocks.yaml` has the anchor `s-ae695da2fa9b-0003`, which is not a segment of `lessons/book/VERSIONS.md` now.
  Also `tools/test_glossary_check.py`: 2 path-word tests fail (`objetivos`, `informática` in both `path_words` and `terms`). Owner or plan manager: fix these 3 items (they belong to other steps), then run the gate again.
