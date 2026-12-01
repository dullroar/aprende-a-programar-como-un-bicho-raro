---
id: c07-lesson-headings
status: done
depends_on: [c06-intro]
touches:
  - lessons/lenguajes/**
  - lessons/book/locale/es.yaml
  - lessons/book/locale/en.yaml
  - lessons/informatica/**
  - lessons/indice.md
  - lessons/*.md
  - lessons/guias-de-estudio/**
  - docs/plan-de-estudios.md
  - src/*/README.md
  - translation/po/**
  - translation/anchors.json
  - translation/exception-register.jsonl
  - translation/decisions.md
  - plans/v4-es-2/steps/c07-lesson-headings.md
  - translation/edition-blocks.yaml
  - translation/**
lane: none
gate: python3 -I tools/edition_checks.py --only E04,E05 && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "2026-11-30: gate passed (edition_checks --only E04,E05; verify --fast; secret_guard --tracked; git diff --check). Rarezas and most 'behind this page' forms were already fixed by c06. Fixed lisp, tcl (Peculiaridades) and forth, m4 (La informática detrás de esta página) in lessons and PO files. Updated es/es_id in anchors.json and unit ids in source-map.jsonl by hand: apply.py --relink rewrote English-layout files, so it was reverted. No links to the old anchors exist. concepts_of already uses the right word."
---
# One form for each recurring heading in the 15 lessons

Finding F08.

## Change

- The Quirks heading is "Peculiaridades" in every lesson. Today: "Rarezas" in `apl.md`, `awk.md`, `cobol.md`; "Particularidades" in `lisp.md`, `tcl.md`.
- The "behind this page" heading is "La informática detrás de esta página" in every lesson (use the word of decision D9). Today 7 lessons have another form: `apl.md`, `awk.md`, `cobol.md`, `forth.md`, `haskell.md`, `javascript.md`, `m4.md`. The generated sentence `concepts_of` in `lessons/book/locale/es.yaml` ("Las ideas de ciencias de la computación detrás de esta página") uses the same word.
- Each heading change needs its anchor and every link to it. Follow the four commands of `memory/anchors-and-links.md`. Find links with `grep -rn "#rarezas\|#particularidades\|detrás-de-esta-página" --include=*.md lessons docs src README.md`.
- The body word "rarezas" (quirks, as a common noun) can stay in sentences. Only the heading is fixed.

## Done when

- Check E05 passes and no link is broken (E14).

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
