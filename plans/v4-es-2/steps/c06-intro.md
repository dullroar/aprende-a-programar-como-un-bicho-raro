---
id: c06-intro
status: done
depends_on: [c02-identity, c05-style-guide-file]
touches:
  - lessons/introduccion.md
  - lessons/book/locale/es.yaml
  - lessons/book/locale/en.yaml
  - docs/plan-de-estudios.md
  - lessons/guias-de-estudio/README.md
  - README.md
  - lessons/informatica/**
  - lessons/lenguajes/**
  - translation/po/**
  - translation/anchors.json
  - translation/exception-register.jsonl
  - translation/decisions.md
  - plans/v4-es-2/steps/c06-intro.md
  - translation/edition-blocks.yaml
  - translation/**
lane: none
gate: ! grep -q 'Observa el monstruo\|Cómo diablos\|\[cs/\]\|\[languages/\]\|tarjetas de tiempo\|en local\|las \[metas\]' lessons/introduccion.md && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T03:50:41Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# The introduction: step names, cross-references, link texts, the acronym and the house word

Findings F04, F09 (a, g), F11, F13 (d), F16, F21. Decisions D1, D8, D10.

## Change in `lessons/introduccion.md`

- The five-step table uses the exact heading texts of the lessons. After step c18 the headings can change, so take each name from the humor register row (H002 to H005) as step `r01` left it. Today's lesson headings are "Contempla la monstruosidad", "¿Cómo demonios funciona eso?", "¿Qué acabamos de aprender?", "Haz esto en producción y estás despedido", "Ahora rómpelo tú". Step c18 changes the lesson headings and this table together.
- "bajo **Cómo se ejecuta cada programa**" must equal the heading that the lessons print. Set `program_flow_heading` in `lessons/book/locale/es.yaml` to "Cómo se ejecuta cada programa" and regenerate the generated blocks with the Spanish locale (14 lessons change one heading each; follow `memory/anchors-and-links.md` for the anchors).
- Link texts: `[cs/](informatica/README.md)` becomes `[informática](informatica/README.md)` and `[languages/](lenguajes/README.md)` becomes `[lenguajes](lenguajes/README.md)`.
- "tarjetas de tiempo" becomes "tarjetas de horas". "Guarda las tarjetas en local" becomes "Guarda las tarjetas localmente". "las [metas](objetivos.md)" becomes "los [objetivos](objetivos.md)".
- The acronym: set `acronym.expansion`, `acronym.gloss`, `acronym.aside` and the names of phases 2 and 4 in `lessons/book/locale/es.yaml` from `d01-acronym` and `d01-acronym-aside`. Follow `memory/edition-wording-rules.md` ("Locale phases": edit only the acronym and phases blocks; never change the Mermaid node ids). The acronym text also appears in `README.md`, `docs/plan-de-estudios.md` and `lessons/guias-de-estudio/README.md`: bring them in line through their PO files. Check the phase questions: phase 2 "¿Qué lo hace avanzar?" and phase 4 "¿Qué sobrevive al fallo?" stay.
- If `d08-bicho-house-word` is `yes`: add the two sentences of decision D8 as a new last paragraph of the opening section (before "## Qué hace el reto"). This is an addition that the English does not have. Record it in `translation/decisions.md` and with an exception row.

## Done when

- A reader who follows the introduction finds each named heading in the lessons with the same words.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Notes from the plan manager (2026-11-30)

- The gate of this step was changed. A check of `tools/edition_checks.py` that covers the whole repository can pass only after the last step that owns it. The gate now names only the checks that can pass when this step ends.
- Still run `python3 -I tools/edition_checks.py --only <the checks in the step text>` while you work, and clear every failure that is in the files of this step. Failures in files of later steps stay.

## Resume notes

Status: the work of the step is done. The gate does not pass because of three problems that this step cannot fix. Status stays `in_progress`.

Done (2026-11-30):

- `es.yaml`: acronym (`expansion`, `gloss`, `aside`), phase 2 "Impulso", phase 4 "Huellas", `program_flow_heading` "Cómo se ejecuta cada programa". The 15 language pages print the new heading.
- `introduccion.md` (through `translation/po/lessons/intro.md.po`): step table uses the lesson headings; link texts `informática` and `lenguajes`; "tarjetas de horas"; "localmente"; "los objetivos"; "peculiaridades". The house-word sentence of D8 is the edition block `bicho-house-word` in `translation/edition-blocks.yaml`.
- The acronym text in `README.md`, `docs/plan-de-estudios.md` and `lessons/guias-de-estudio/README.md` changed through their PO files and the locale macros.
- Rule 10 of `plan.md`: `verify --fast` checks every touched file, so these old I7 findings were fixed in the touched files: callback, computer science, prediction log, "Rarezas", and the heading "Haz esto en producción y te despiden" (decision D10 b). The register row H004 has the new text. Four register rows (H096, H114, H152, H156) got the current Spanish text of the concept pages that `u01` changed. Without that, `humor_register.py --check` fails.
- `translation/anchors.json` was regenerated. `anchors.py --generate` fails on `TRADUCTORIO.md` and `TRANSLATING.md` (not owned yet; step c04 or c21), so a scratch script skipped those two files.
- Result: `verify.py --fast` passes for every file check, the humor register, the edition blocks and the locale checks. The edition check E04 passes.

Open problems (outside the `touches` of this step):

1. `python3 tools/pathmap.py --check` fails, and `verify.py --fast` runs it because `es.yaml` changed. The cause exists before this step: `TRADUCTORIO.md` and `TRANSLATING.md` have no row in `translation/path-names.es.yaml`. Decision D12 (b) moves them under `translation/` in step c21.
2. `lessons/patrones.md` line 180 links to `lenguajes/awk.md#haz-esto-en-producción-y-estás-despedido`. The heading is now "te despiden". Run `python3 -I tools/apply.py --relink lessons/patterns.md --write` (with the pathmap problem fixed) and commit `lessons/patrones.md`. The file is not in `touches`, so this step did not change it. `build.py --check` reports this one broken link.
3. `lessons/book/test_editorial.py` line 376 (`test_spanish_words_are_the_agreed_ones`) still expects the old acronym text. It is not in `touches`. Change the expected text to "Bicho raro, Impulso, Camino indirecto, Huellas y Octetos".

Notes for later steps: c18 only has H002 (engendro), H005 and the other humor items left; H004 is done. Mermaid CLI needs `npm ci` in `lessons/book/diagrams` (the check I23 on the introduction and the course plan). Remove `node_modules` and `lessons/book/out` afterwards, because `pathmap.py --check` counts them as missing files.
