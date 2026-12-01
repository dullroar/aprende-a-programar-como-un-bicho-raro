---
id: c13-labels-and-vocabulary
status: done
depends_on: [c12-diagram-labels]
touches:
  - lessons/cs-source/**
  - lessons/informatica/**
  - lessons/indice.md
  - lessons/*.md
  - lessons/lenguajes/**
  - lessons/book/locale/es.yaml
  - lessons/book/locale/en.yaml
  - lessons/book/cs.py
  - translation/tooling-allowlist.txt
  - translation/po/**
  - translation/anchors.json
  - translation/exception-register.jsonl
  - translation/decisions.md
  - plans/v4-es-2/steps/c13-labels-and-vocabulary.md
  - translation/edition-blocks.yaml
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
lane: none
gate: ! grep -rq 'Más información:' lessons/cs-source lessons/informatica && ! grep -rq '| [^|]*Regular expressions' lessons/informatica lessons/indice.md lessons/objetivos.md && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
tier: light
claimed_by: ""
claimed_at: ""
evidence: "2026-12-01: gate command passes (both greps empty; verify --fast OK 22 checks; secret_guard --tracked 0 findings; git diff --check clean). scratch_proof.py exit 0 (English output unchanged). edition_checks E05 ok; E01/E06 failures remain only in files of later steps. Changes: Lee más: in 12 concept POs and sources; language_names block in es.yaml and en.yaml (en has the English value, because the catalog mirror check needs equal keys); cs.py uses the catalog name and files Spanish entries under the noun after an article (link text unchanged); problemas-superados heading name; regenerated lessons/informatica and indice.md."
---
# The lead-in 'Lee más:', the language names and the order of the index

Findings F09 (h), F13 (a, e), F16 (index).

## Change

- "**Más información:**" becomes "**Lee más:**" in the 12 concept files from `state.md` to `weird-machine.md` under `lessons/cs-source/concepts/`. Then regenerate `lessons/informatica/`.
- The language name "Regular expressions" prints 62 times in generated tables. Its source is `lessons/cs-source/languages.txt` line 27, which is a vocabulary file shared with the English. Do not translate the file. Add a display-name map to the Spanish catalog (`lessons/book/locale/es.yaml`, for example a block `language_names:` with `regex: Expresiones regulares`) and make `lessons/book/cs.py` use the catalog name when one exists. Add the same empty block to `en.yaml`. Add `cs.py` to `translation/tooling-allowlist.txt` if it is not there. Run `python3 -I tools/scratch_proof.py` as `memory/code-localization-part2.md` says (the English output must stay byte-identical).
- `lessons/problemas-superados.md`: the section name "Gotchas worth knowing" becomes "Trampas que conviene conocer", the heading that the entries use.
- Index (`lessons/indice.md`, generated): an entry that starts with an article is filed under its noun. "El contador de programa" goes under C as "Contador de programa, el". Do this in the sort key of the generator for Spanish only, and keep the printed link text as it is if a change of text is hard.

## Done when

- The two greps of the gate find nothing and the generated pages are regenerated in Spanish.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Notes from the plan manager (2026-11-30)

- The gate of this step was changed. A check of `tools/edition_checks.py` that covers the whole repository can pass only after the last step that owns it. The gate now names only the checks that can pass when this step ends.
- Still run `python3 -I tools/edition_checks.py --only <the checks in the step text>` while you work, and clear every failure that is in the files of this step. Failures in files of later steps stay.

## Resume notes

(none)
