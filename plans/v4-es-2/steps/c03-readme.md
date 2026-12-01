---
id: c03-readme
status: blocked
depends_on: [c02-identity]
touches:
  - README.md
  - translation/po/README.md.po
  - plans/v4-es-2/steps/c03-readme.md
lane: none
gate: ! grep -q 'curriculum\.pdf\|curriculum\.epub\|weirder\|docs/curriculum.md\|stacked-bar-charts.md\|tarjetas de tiempo' README.md && python3 -I tools/edition_checks.py --only E02 && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
tier: light
claimed_by: ""
claimed_at: ""
evidence: ""
---
# README: links to the Spanish files, the results table, the repository map

Findings F02, F13 (b, c), F09 (a).

## Change

- The course-plan links `([PDF](curriculum.pdf), [EPUB](curriculum.epub))` go to the Spanish files: `plan-de-estudios.pdf` and `plan-de-estudios.epub`. (Step c15 renames them if decision D4 says so.)
- Add links to the Spanish book and study-guide files next to the mention of the lessons: `aprende-a-programar-como-un-bicho-raro.pdf`, `.epub`, `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf`, `.epub`. Check how the English README links its own files and use the same place.
- Results table: "ed, weirder" becomes "ed, más raro", like the other rows.
- Section "Estructura del repositorio": translate every comment after `#` into Spanish. Correct every path to the path that exists in this repository (`docs/plan-de-estudios.md`, `docs/graficos-de-barras-apiladas.md`, `RETO.md`). Check each path with `test -e`.
- "tarjetas de tiempo" becomes "tarjetas de horas".
- Add one sentence near the top, after the first paragraph: "Esta es la edición en español de [*Learn Programming the Weird Way!*](https://github.com/dullroar/learn-programming-the-weird-way)."

## Done when

- Every local link of the README has a target, and the README has no English sentence outside code and output.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

Status: blocked. No edit was kept. README.md is unchanged.

I tried the edits by hand in README.md and ran `python3 -I tools/verify.py --fast README.md`. It failed with I16 (not the PO applied to the English), I4 (link destinations differ) and I2 (protected tokens differ). The README is generated from the PO file and the English source. Four items need a change outside `touches`:

1. **Links to `plan-de-estudios.pdf` and `.epub`.** The link targets come from the English source through `translation/path-map.yaml`, which maps `curriculum.pdf` and `curriculum.epub` to themselves. A `msgstr` cannot change a link destination (the placeholders `⟦DEST_n⟧` keep the English target). Needs: a change of the path map or of `translation/path-names.es.yaml` and `tools/enpath.py` (step c15 or a tool step), or a decision that allows an exception.
2. **Links to the book and study-guide PDF and EPUB files.** The English README has no such links, so the Spanish text has no segment for them. Text with no English segment must be an entry in `translation/edition-blocks.yaml` (see `memory/edition-only-blocks.md`). That file is not in `touches`.
3. **The sentence "Esta es la edición en español de ...".** Same cause: it is edition-only text, so it needs an entry in `translation/edition-blocks.yaml`. The existing sentence "Hay una edición en español en [...]" (a translation of the English "A Spanish edition is at ...") now points to this repository and reads wrongly in the Spanish edition. Decide if the block replaces it.
4. **The repository map (fenced `text` block).** Check I5 requires the fence lines to equal the English fence lines. The comments after `#` are English in the English source, and no PO segment covers them. A translation needs a tool change (for example, a scoped rule in `tools/invariants.py`, `tools/segment.py` and `tools/apply.py` for this fence) or a waiver. Also the paths in the block are the English ones (`curriculum.md`, `stacked-bar-charts.md`, `CONTRIBUTING.md` is indented wrongly); the correct paths are `docs/plan-de-estudios.md`, `docs/graficos-de-barras-apiladas.md` and `RETO.md` (checked with `test -e`).

Items that the PO can carry (not done, because the file as a whole cannot pass without items 1 to 4):

- "ed, weirder" in the results table (row segment `s-1a6b6209287d-0032`, both `msgid` and `msgstr` carry the English "weirder" because it is in the English title, so the `msgstr` text "ed, weirder" must become "ed, más raro"). Other rows already use "más raro".
- "tarjetas de tiempo" in segment `s-...-0023` becomes "tarjetas de horas" (for example "inventa algunas tarjetas de horas de *Meetings / Coding / Debugging / Learning*").

Old findings in README.md that `verify.py --fast` reports (segments `s-26a1930b6919-0014`, `s-3ef975badfec-0044`): I7 for "ciencias de la computación" and "funciones de devolución de llamada". Fix them with `translation/edition-terms.yaml` and the PO when the step runs.

Also: the gate starts with `! grep -q ...`. It passes only when the old strings are gone. It also needs `edition_checks.py --only E02` to pass, which needs item 1.

Next action for the owner: allow `translation/edition-blocks.yaml`, `translation/path-map.yaml` (or the path-name source) and the tool that checks fenced blocks in `touches`, or decide on another way. Then rerun this step.
