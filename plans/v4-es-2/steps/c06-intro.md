---
id: c06-intro
status: pending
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
claimed_by: ""
claimed_at: ""
evidence: ""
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

(none)
