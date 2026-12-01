---
id: c02-identity
status: pending
depends_on: [c01-awk-block, k02-edition-blocks]
touches:
  - lessons/preliminares.md
  - lessons/guias-de-estudio/preliminares.md
  - lessons/plan-de-estudios/preliminares.md
  - lessons/book/metadata.yaml
  - lessons/guias-de-estudio/metadata.yaml
  - lessons/plan-de-estudios/metadata.yaml
  - lessons/README.md
  - README.md
  - lessons/book/locale/es.yaml
  - lessons/book/locale/en.yaml
  - lessons/book/VERSIONS.md
  - translation/po/**
  - translation/anchors.json
  - translation/exception-register.jsonl
  - translation/decisions.md
  - plans/v4-es-2/steps/c02-identity.md
  - translation/edition-blocks.yaml
lane: none
gate: python3 -I tools/edition_checks.py --only E07,E08 && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: ""
---
# Title pages: one subtitle, the credit to the English source, the license note

Findings F05, F06. Decisions D6 and D7 in `plans/v4-es-2/records/d01-decisions.md`.

## Change

- `lessons/preliminares.md`: the title is `¡Aprende a programar como un bicho raro!` with both marks, like the two other title pages.
- The subtitle is the value of `d07-subtitle`, word for word, in: `lessons/preliminares.md`, `lessons/book/metadata.yaml`, `README.md` (section "¿Quieres aprender de él?") and `lessons/README.md`.
- The copyright page of all three `preliminares.md` files gets the credit of `d06-credit` as its own paragraph, after the copyright line. Leave out the words "y revisadas por personas" for now (step `z01` adds them). If `d06-credit` is `none`, print only the first sentence, which names the English book and its authors.
- `lessons/guias-de-estudio/preliminares.md`: replace the English MIT text by the same Spanish text that `lessons/preliminares.md` has (change "este libro" to "estas guías de estudio").
- After the Spanish MIT text in the book and in the guides, add one sentence: "Esta traducción de la licencia es informativa. El texto vinculante es el archivo `LICENSE`, en inglés."
- `lessons/book/VERSIONS.md`: add one line under the current version that says the Spanish edition follows the English v4 at the pinned commit.
- If a title-page string comes from the catalog (`identity.*` in `es.yaml`), change it there and follow `memory/edition-wording-rules.md` (the metadata identifiers must be recomputed when the title changes; the title itself does not change in this step, only its punctuation on the title page).

## Done when

- One subtitle everywhere. The three documents name *Learn Programming the Weird Way!* and its authors.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Notes from the plan manager (2026-11-30)

- The owner chose option (a) of the earlier resume notes. Step `k02-edition-blocks` adds a place for text that only the Spanish edition has: `translation/edition-blocks.yaml`. Read `memory/edition-only-blocks.md`. Put the credit paragraph, the license note and the `VERSIONS.md` line there. Never put such text inside a `msgstr`.
- Read rule 9 and rule 10 of "How to change Spanish text" in `plans/v4-es-2/plan.md`. Rule 10 covers the three I7 findings of `README.md`.
- The work that the first session committed (subtitle, title marks, study-guide license text) stays.

## Resume notes

(none)
