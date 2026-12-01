---
id: c10-categories-guides
status: done
depends_on: [c09-categories-book]
touches:
  - lessons/guias-de-estudio/**
  - lessons/book/study_guides.py
  - lessons/book/locale/es.yaml
  - lessons/book/locale/en.yaml
  - translation/category-english-allow.txt
  - plans/v4-es-2/records/c10-traces.md
  - translation/po/**
  - translation/anchors.json
  - translation/exception-register.jsonl
  - translation/decisions.md
  - plans/v4-es-2/steps/c10-categories-guides.md
  - translation/edition-blocks.yaml
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
lane: none
gate: test -s plans/v4-es-2/records/c10-traces.md && python3 -I tools/edition_checks.py --only E09 --paths lessons/guias-de-estudio && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "2026-11-30: E09 ok for lessons/guias-de-estudio (was 124 failures); verify --fast: all 21 guide files ok, tools tests ok (test_apply, test_invariants, test_segment, test_edition_checks) when lessons/book/diagrams has node_modules for I23 and none for the tool tests; secret_guard --tracked 0 findings; git diff --check clean. Record: plans/v4-es-2/records/c10-traces.md"
---
# Spanish card categories in the study guides, and traces that match the programs

Finding F03. 17 of the 21 guides say `Meetings` (121 times in the PDF). Example: `lessons/guias-de-estudio/lenguajes/javascript.md` prints "guarda Meetings" and `Meetings 15 15`, and `src/javascript/timecards.mjs` prints `Reuniones`.

## Change

- For each guide, list the entries that it traces and their family status in `translation/localization-scope.yaml`.
- For a localized family: change the category words in the prose, in the trace tables and in the copied output blocks to the words that the program prints. A trace block is evidence, so do not edit it by guess. Where the sandbox is available, run the entry with the pinned inputs that the guide names (for example `SEED=1105`) and copy the output. Where it is not available, change only the four category words and say so in the record.
- For a frozen family: keep the English output, add the line to `translation/category-english-allow.txt`, and add the sentence of decision D11 at the first place in the guide.
- The standard paragraph "El reto compartido" comes from the catalog. Some guides already have the Spanish words there (`forth.md`, `apl.md`, `m4.md`, `make-y-cmake.md`). Make all 21 the same. Follow `memory/study-guide-diagrams.md`.
- `plans/v4-es-2/records/c10-traces.md`: one row for each guide: the entries, which blocks were run again, which were changed by word only.

## Done when

- Check E09 passes for the guides, and the record lists every guide.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
