---
id: c16-calques-and-numbers
status: done
depends_on: [c15-course-plan]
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
  - lessons/book/build.py
  - translation/tooling-allowlist.txt
  - plans/v4-es-2/steps/c16-calques-and-numbers.md
  - translation/edition-blocks.yaml
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
  - plans/v4-es-2/records/**
  - memory/**
lane: none
gate: ! grep -rq 'en local\b' lessons/*.md docs README.md && python3 -I tools/edition_checks.py --only E12 && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
tier: light
claimed_by: ""
claimed_at: ""
evidence: "Gate passed 2026-12-01: no 'en local' in lessons/*.md, docs, README.md; E12 ok; verify.py --fast ok (13 checks); secret_guard --tracked 0 findings; git diff --check clean. F15: 'en local' was only in RETO.md (now 'localmente'); sandbox/README.md has 2 more but is outside touches (left). F16: exercises table cells are infinitives (Ver, Ejecutar x3). F16 'Consulta': no two Consulta sentences are adjacent in one paragraph, so nothing changed. F23 numbers: 10 000, 20 000, 60 000, 65 535 with NBSP; 2000, 2048, 1000 plain; 133 120 also done (answers key). Four I3 waivers (EXC rows) for the plain numbers. Optional pandoc smart quotes: not done (build change, out of scope for a light step). Generated blocks are not rebuilt by apply.expected_text, so the Markdown lines were edited to match the PO."
---
# Regional words, calques and the number format

Findings F15, F16, F23.

## Change

- "en local" becomes "localmente" (3 places).
- `lessons/exercises.md`, the table under "Ejecutar con seguridad": the header is "Quieres..." and the cells are imperatives. Make the cells infinitives that complete the header: "**Ver** cómo se ejecuta una entrada de Linux", "Ejecutar la **propia verificación** de una entrada", "Ejecutar **cualquier comando** ...", "Ejecutar una entrada **Windows/WPF**".
- Numbers with an English thousands comma (6 places, check E12 lists them): 10,000 becomes 10 000 with a non-breaking space; 133,120 becomes 133 120; 2,000, 2,048 and 1,000 become 2000, 2048 and 1000. Lint I3 compares digits with the English: these stay the same digits. If I3 still fails on the separator, waive it as `memory/po-edits-and-waivers.md` says. Write the non-breaking space with `chr(0xA0)` in a script.
- "Consulta" opens 92 sentences for the English "See". Vary only where two "Consulta" sentences are next to each other in one paragraph: use "Mira", "Lee" or join the reference to the sentence before ("...; lo explica la [introducción](...)"). Do not change more than those places.
- Optional (F23), only if it takes less than 20 lines of code: make the Spanish PDF and EPUB builds print typographic quotation marks for prose (pandoc `smart`), with code spans untouched. If it changes the English build output, do not do it. Say what you decided in the evidence.

## Done when

- Check E12 passes and the exercises table reads as one sentence with its header.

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
