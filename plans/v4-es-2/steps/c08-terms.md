---
id: c08-terms
status: done
depends_on: [c07-lesson-headings]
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
  - lessons/book/chapters.txt
  - lessons/guias-de-estudio/chapters.txt
  - lessons/book/locale/es.yaml
  - lessons/book/locale/en.yaml
  - translation/path-map.yaml
  - translation/path-names.es.yaml
  - plans/v4-es-2/steps/c08-terms.md
  - translation/edition-blocks.yaml
  - translation/**
lane: none
gate: python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T04:02:05Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# One term for one thing across the corpus

Finding F09. The approved and banned forms are in `translation/edition-terms.yaml` (step r01).

## Change

- For each banned form, list its places: `python3 -I tools/edition_checks.py --only E06`.
- Replace each one through its PO file. Read the sentence first. Fix the article, the gender and the number around the new term ("la función de devolución de llamada" to "la retrollamada"; "las funciones de devolución de llamada" to "las retrollamadas").
- Work in this order, one commit for each term: (1) tarjeta de horas, (2) bitácora de predicciones, (3) solucionario, (4) sistema real de registro de horas, (5) the callback term, (6) the name of the discipline, (7) objetivos.
- The callback term (decision D3): on the first use in each chapter write the term followed by "(*callback*)". Later uses have no gloss. The heading of section 13.10 and the chapter title of chapter 13 use the short term. If D3 keeps "función de devolución de llamada", then the three file names with "retrollamadas" change instead; do that with `translation/path-names.es.yaml` and `tools/pathmap.py --write` as `memory/anchors-and-links.md` says.
- The name of the discipline (decision D9): "ciencias de la computación" becomes "informática", including the chapter title "Por concepto de ciencias de la computación" (catalog key `opener_title`) and the README. Keep "cómputo" where it means the act of computing ("modelos de cómputo").
- "Clave de respuestas" is the title of a chapter: change the heading in `lessons/respuestas.md` to "Solucionario" and migrate its anchor.
- Do not replace inside code, output, identifiers, URLs or file names.

## Done when

- Check E06 passes.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Notes from the plan manager (2026-11-30)

- The gate of this step was changed. A check of `tools/edition_checks.py` that covers the whole repository can pass only after the last step that owns it. The gate now names only the checks that can pass when this step ends.
- Still run `python3 -I tools/edition_checks.py --only <the checks in the step text>` while you work, and clear every failure that is in the files of this step. Failures in files of later steps stay.

## Resume notes

Status: the work of the step is done. The gate does not pass. The cause is outside this step.

Done (2026-11-30):

- Check E06 shows no F09 finding any more (callback, discipline, "tarjeta de horas", "solucionario", "sistema real de registro de horas"). The E06 findings that remain are F08, F16 and F17. They belong to later steps.
- All edits went through the PO files. The Markdown was regenerated from them. The generated pages were rebuilt with `BOOK_LANG=es` and `lessons/book/build.py --generate`.
- The callback term is "retrollamada" (decision D3). The first use in a file has "(*callback*)" where it had none. Most files already had the gloss.
- The discipline is "informática" (decision D9). This includes `opener_title`, `concepts_of` and `index_intro` in `lessons/book/locale/es.yaml`.
- The heading of `lessons/respuestas.md` is "Solucionario". The anchor in `translation/anchors.json` was changed by hand (two lines), because `anchors.py --generate` fails (see below).
- Rule 10 of plan.md: the I7 finding on "en local" in the regex study guide was fixed ("localmente"). The I7 finding on "registro" in `lessons/exercises.md` is a false positive of the glossary term "entry". It has a waiver (EXC row in `translation/exception-register.jsonl`).
- The Make word "meta" (target) in a few places was not changed. It is not a banned form.

Why the gate fails (both causes exist at HEAD before this step):

1. `tools/pathmap.py --check` fails. `TRADUCTORIO.md` and `TRANSLATING.md` are both tracked and have no row in `translation/path-names.es.yaml`. A row `TRANSLATING.md: TRADUCTORIO.md` gives a name collision. `verify --fast` runs this check as soon as a file under `lessons/book/locale/` changes, and this step must change `es.yaml`. A human must decide what to do with the two files. `anchors.py --generate` and `--check` fail for the same reason ("TRADUCTORIO.md: not in the English commit").
2. The I23 check renders every Mermaid diagram whose text changed. This step changes the callback term inside diagrams. The renderer needs `npm ci` in `lessons/book/diagrams`. With `node_modules` in the tree, `pathmap --check` also lists the extra files as MISSING. I ran the full `verify --fast` with the renderer installed: every file check passed, and only `pathmap` failed. I then removed `node_modules`, `lessons/book/out` and `__pycache__` from the tree.

Next action for an agent or the owner: decide the fate of `TRANSLATING.md` / `TRADUCTORIO.md` (outside the `touches` of this step). Then run `npm ci` in `lessons/book/diagrams`, run `python3 -I tools/verify.py --fast`, and remove `node_modules` and `lessons/book/out` again if `pathmap` needs a clean tree.
