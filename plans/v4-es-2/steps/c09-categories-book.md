---
id: c09-categories-book
status: pending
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
lane: none
gate: python3 -I tools/edition_checks.py --only E09 --paths 'lessons/*.md' 'lessons/lenguajes' 'lessons/informatica' 'lessons/cs-source' 'docs' README.md RETO.md && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: ""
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

- Plan manager (2026-11-30): option 1 is chosen. `tools/edition_checks.py`, `tools/test_edition_checks.py` and `tools/fixtures/edition/**` are now in `touches`. Add the `--paths` option with a test, then do the edits of this step.
