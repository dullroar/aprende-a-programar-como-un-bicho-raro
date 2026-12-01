---
id: c18-humor
status: done
depends_on: [c17-example-comments]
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
  - translation/humor-register.jsonl
  - lessons/book/locale/es.yaml
  - lessons/book/locale/en.yaml
  - tools/humor_register.py
  - plans/v4-es-2/records/c18-humor.md
  - plans/v4-es-2/steps/c18-humor.md
  - translation/edition-blocks.yaml
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
  - plans/v4-es-2/records/**
  - memory/**
lane: none
gate: test -s plans/v4-es-2/records/c18-humor.md && python3 -I tools/humor_register.py --check && python3 -I tools/edition_checks.py --only E04,E05,E06 && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "2026-12-01: humor_register --check ok; edition_checks E04,E05,E06 ok; secret_guard --tracked 0 findings; git diff --check clean; test_humor_register and test_invariants pass. verify --fast: only I23 (Mermaid CLI not installed in this sandbox) fails, on files with unchanged diagrams. See records/c18-humor.md."
---
# Apply the approved humor wordings and review the humor register

Finding F17. Decision D10 in `plans/v4-es-2/records/d01-decisions.md`. Apply only the items that the owner accepted.

## Change: the decided items

- a. The heading "Contempla la monstruosidad" becomes "Contempla el engendro" in 21 lesson sections and in the five-step table of `lessons/introduccion.md`.
- b. The heading "Haz esto en producción y estás despedido" becomes "Haz esto en producción y te despiden" in 21 lesson sections, in the introduction table and in the glossary row.
- c. `src/tar-gnu/README.md` (register row H044): "SQLite se encarga de cómo viaja el dato." becomes "SQLite es pura plomería."
- d. Register row H012: "Letra pequeña, pero honesta" becomes "Letra chica, pero honesta" (3 places).
- e. `README.md`: "Psst, oye, chico" becomes "Pst, oye, tú".
- Headings need their anchors and links: follow `memory/anchors-and-links.md`. Many exercises and guides link to these headings.

## Change: the register

- Read all 175 rows of `translation/humor-register.jsonl`. Every row has `status: transcreated` and no reviewer.
- For each row, compare `spanish` with the text in the file (the register and the text disagreed in finding F04). Correct the register to the text, or the text to the register when the register is the decided form.
- Set a status for each row: `literal-ok` (the plain rendering works in Spanish), `transcreated` (the Spanish differs on purpose; say why in `reviewer_note`), or `needs-native` (you are not sure that it is funny or natural in Spanish).
- Do not rewrite a joke by your own judgment in this step. A row that you think is flat gets `needs-native` and one proposal in `reviewer_note`, with an English back-translation. The native reader decides in step z01.
- `plans/v4-es-2/records/c18-humor.md`: the count of each status, and the list of `needs-native` rows with the proposal.

## Done when

- The decided items are applied, the introduction table matches the lesson headings, and every register row has a reviewed status.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Notes from the plan manager (2026-11-30)

- The gate of this step was changed. A check of `tools/edition_checks.py` that covers the whole repository can pass only after the last step that owns it. The gate now names only the checks that can pass when this step ends.
- Still run `python3 -I tools/edition_checks.py --only <the checks in the step text>` while you work, and clear every failure that is in the files of this step. Failures in files of later steps stay.
- This step is the last one that owns check E06 (banned forms). When this step ends, E06 must report 0 for the whole repository. Fix what earlier steps left, with `translation/edition-terms.yaml`.

## Resume notes

(none)
