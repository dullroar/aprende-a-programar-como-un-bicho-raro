---
id: c01-polish
status: done
depends_on: [a01-outline-es]
touches:
  - lessons/**
  - docs/**
  - src/**
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - SANDBOX-SETUP.md
  - TRANSLATING.md
  - TRADUCTORIO.md
  - GUIA-DEL-REPO.md
  - guia-de-estilo.md
  - translation/**
  - tools/**
  - loop/CONFIG.yaml
  - memory/**
  - review/editors/**
  - plans/bow-es/records/**
  - plans/bow-es/steps/c01-polish.md
lane: none
gate: test -s plans/bow-es/records/c01-polish.md && grep -q '^open-medium: 0$' plans/bow-es/records/c01-polish.md && python3 -I tools/edition_checks.py && python3 -I tools/humor_register.py --check && python3 -I tools/lock_code.py --verify && python3 tools/pathmap.py --check && python3 scripts/build_indexes.py --check && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T19:42:43Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Correct the last findings of the fourth page check

The fourth page check of the earlier plan passed with no high finding. It left some medium and low findings "for the native reader". The owner wants the reader to meet no defect that a model can remove. Read `plans/v4-es-2/records/b02-pdf-check.md`, sections "New findings" and "Left for the native reader". Page numbers there are those of the old PDFs: find each place by its text in the Spanish Markdown and the PO files.

## Change

- **X1 (medium), titles in cross-references.** "Guías de concepto. Cómo leer programas adversariales" names no title: the chapter is "Cómo leer un programa adversarial" and the guide is "Lectura de programas adversariales". "Expresiones regulares: cinco motores" must be the full title of the lesson. The guides use "Eventos, retrollamadas y control reactivo" (a guide) and "...flujo de control reactivo" (a chapter): each reference must say which one it means, with the exact title. The check for cross-reference titles that the earlier plan added must catch these three forms: extend it with a test.
- **X2**: the stray backtick in a table cell of the regex guide.
- **X3**: an arrow or a frame line that crosses a diagram label (course document: one diagram; book: three). Correct it if a shorter label, a line break in the label or the order of the nodes solves it. Do not change the diagram tool. Say what you did for each.
- **X4**: an English quote from `CONTRIBUTING.md` inside Spanish prose. Quote the Spanish file of this edition.
- **X5**: working-copy labels in English in a guide ("after step 1 (categories are addresses):"). Translate them, unless they are program output of a frozen family.
- **X6**: the credit prints the English title in plain type. Print it in italics, as the title of a work.
- **X7**: file-style names in the column "Lección" of a table of the book (use the titles of the lessons), "Intentionally empty." in the book (translate it, unless it is program output), and the two wordings of the note about English categories (use the one wording of decision D11 of plan `v4-es-2` everywhere).
- **X8**: "Este documento es un plan." in the course document: the document is "Programa del curso"; write the sentence to agree.
- **X9**: "La página del lenguaje es" and "La página del libro es" in the guides: one form for one meaning.
- The list of the course document where item 4 has another indent.
- **Taste words** ("escuchador", "ticks" and "tics", "tiradas", "ansioso (eager)", a double parenthesis in the course document): these are for the native reader. Make only one change: one spelling for "tic" or "tick" in the whole edition (use the glossary; if it has no entry, choose "tic" for a clock tick in prose and keep `tick` in code). Leave the others and list them for the reader.
- `plans/bow-es/records/c01-polish.md`: one row for each item (what you changed and where, or why not), the checks and tests that you added, and the line `open-medium: 0` when X1 is fully corrected.

## Do not change

- Files outside `touches`. The `gate` command. A locked program. Any fact, number, condition or warning that the English book has at the new pin.

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
