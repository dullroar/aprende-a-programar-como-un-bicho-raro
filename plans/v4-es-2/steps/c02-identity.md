---
id: c02-identity
status: done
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
evidence: "2026-11-30: gate (edition_checks --only E07,E08; verify --fast; secret_guard --tracked; git diff --check) passes. build_indexes --check and test_edition_blocks pass. Six edition blocks added in translation/edition-blocks.yaml (credit x3, license note x2, VERSIONS line). Rule 10: in VERSIONS.md.po, old I7 terms callback, computer-science and how-each-program-runs corrected."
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

Closed on 2026-11-30 with edition blocks (option a). Two points for later steps:

- The copyright section of each title-page file is one segment. A block after it falls after the closing section tag, not inside it. Step `b01` (build and CSS) must decide how it prints. It may use a page of its own.
- `d06-credit` already ends with the sentence about `LICENSE`. The separate license note repeats it. Remove one when the owner prefers.
- The VERSIONS line says English v5 (the version of the pinned English book), not v4 as this step wrote. It points to `translation/source.json` for the commit.
- Step `z01` adds "y revisadas por personas" to the three credit blocks.

Old notes of the blocked session (kept for history). Status then: blocked. The step cannot pass its gate with the files in `touches`.

Done (through the PO files, with the working files rebuilt from them):

- One subtitle (`d07-subtitle`) in `lessons/preliminares.md`, `lessons/book/metadata.yaml`, `README.md` and `lessons/README.md`. E07 passes.
- The title of `lessons/preliminares.md` has both marks.
- `lessons/guias-de-estudio/preliminares.md` has the Spanish MIT text ("estas guías de estudio").
- A scratch script (outside the repository) edited the PO msgstr and rebuilt the Markdown. `README.md` was edited by hand for one sentence, because its working file holds expanded locale macros that the PO does not rebuild.

Not done, and why:

1. The credit paragraph (`d06-credit`), the license-note sentence and the line in `VERSIONS.md` are text that the English source does not have. The PO workflow cannot add a block. I tried a raw `<p>` line inside the msgstr of `translation/po/lessons/front-matter.md.po`. Checks I2, I3 (digit 5, signs < and >), I10 and I13 refuse it. `waive_po` has no waiver for I2 or I13. A lint change is outside `touches`.
2. E08 (the English title in the three documents) fails for that reason.
3. `verify --fast` fails on `README.md` with three I7 findings in segments that this step does not change (`computer-science`, `callback`). A change to `README.md` brings the file into the check. Step `c03` or `c08` may own those terms.

Options for the owner:

- (a) Allow an edition-only block: add to the tooling a marker for text that is only in the Spanish edition (steps `r01` or `r02`), then repeat this step.
- (b) Put the credit and license note inside existing segments as plain text (no new block), and accept that the credit is not "its own paragraph".
- (c) Waive the I7 findings of `README.md` with a recorded reason, or move the `README.md` edit to the step that owns those terms.

The tests of `tools/` and `scripts/secret_guard.py` were not run.
