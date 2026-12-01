---
id: c02-polish-2
status: done
depends_on: [b01-rebuild]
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
  - "*.pdf"
  - "*.epub"
  - .github/workflows/pdf-release-gate.yml
  - plans/bow-es/steps/c02-polish-2.md
lane: none
gate: test -s plans/bow-es/records/c02-polish-2.md && grep -q '^hashes-equal: yes$' plans/bow-es/records/c02-polish-2.md && grep -q '^diagrams-with-a-line-through-a-label: 0$' plans/bow-es/records/c02-polish-2.md && test "$(pdftotext -layout aprende-a-programar-como-un-bicho-raro.pdf - | grep -ci 'escuchador\|[0-9] ticks\|raro!\.')" -eq 0 && test "$(pdftotext -layout aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf - | grep -ci 'escuchador')" -eq 0 && python3 -I tools/edition_checks.py && python3 -I tools/humor_register.py --check && python3 -I tools/lock_code.py --verify && python3 tools/pathmap.py --check && python3 scripts/build_indexes.py --check && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T20:58:37Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Correct what the page check found, so that the first reader meets no visible defect

The page check of the rebuilt PDFs is `plans/bow-es/records/b02-page-check-first.md` (result: fail). The outline, the chapter references, the pointer paragraphs, the rubric and the credit are right. What is left are visible defects on pages. The owner sends these PDFs to a native Spanish-speaking programmer. Read the record in full: it has each finding with the PDF, the page and the exact text.

## Change

1. **F2, diagrams with a line through a label (the most visible defect).** The record names four: the course document page 4 (the 16-week figure: the arrow crosses the frame label, the loop line runs through a four-line label, and "10" breaks onto its own line in "semanas 7 a 10"); book page 56 ("la regla 1 va primero", "regla 2", "regla 3: terminal"); book page 126 ("x: aparece primero aquí" on the frame lines); book page 266 (a line crosses "sí: hora, cuenta regresiva..." and "-o" is alone on a line). The Spanish labels are longer than the English ones, and the layout is the same.
   - Find the Mermaid source of each figure (the diagram is in a Markdown file or an entry README; follow `memory/mermaid-labels.md` and `memory/study-guide-diagrams.md`; a diagram of a locked or generated file is changed through the route that those files give, for example a PO `msgstr` of the label).
   - Render the figure to an image and LOOK at it (the Mermaid CLI under `lessons/book/diagrams`, as the build does; then view the PNG, or convert the SVG to PNG). Shorten the Spanish label, break it with the line-break form that the diagrams of this book already use, or move the note, until no line crosses a label and no word is alone on a line. Keep the meaning of the label and the terms of the glossary. Do not change the diagram tool or the theme.
   - Then render EVERY other diagram of the three documents and look at each for the same defect (a line or a frame through text, a label cut by its box, a word alone on a line). Correct each one. Write the count in the record: `diagrams-looked-at: N` and, when all are clean, `diagrams-with-a-line-through-a-label: 0`.
2. **F1, the stray backtick** in the last row of a table of the regex guide ("`(?(b)..."): the cell must print as code with no stray mark. The cause is in the English source (source issue SI-049), in a table cell with a pipe or a backtick inside code. Correct the Spanish output by the route that the tools allow (an escaped form in the `msgstr`, or a declared rule), and keep SI-049 open for the English.
3. **F3, the list of the course document** where item 4 ("Demuestra.") has another indent than items 1 to 3: find the cause in the source (a list marker, an indent, a block between the items) and correct it.
4. **F4**: "46 ticks" and "65 ticks" in prose become "tics".
5. **F5, the recurring question**: the introduction says "esta terrible idea se convertiría en una decisión de ingeniería razonable" and every lesson heading says "esta idea terrible se volvería razonable". Make the introduction quote the heading exactly as the lessons print it.
6. **F6, "escuchador" for "listener"** (about 160 uses). Decision of the plan manager for the owner: the term is **"oyente"** ("oyente de eventos" where the sentence needs it), with "(*listener*)" at the first use in each chapter, lesson and guide. Identifiers in code stay (`addEventListener`). Add the rule to `translation/edition-terms.yaml` (the banned form "escuchador") and to the glossary, so that check E06 keeps it true. Mind the gender and the plurals ("el oyente", "los oyentes", "un oyente").
7. **F7, one exercise with two titles**: "error por uno" and "error de uno" (use "error por uno"), "muta el literal" and "modifica el literal" (use "modifica el literal"). Each exercise must have the same title in the exercises, the answer key, the contents and every cross-reference. Check the other exercise titles the same way (compare chapter 28 with chapter 29 title by title).
8. **Low findings F8 to F16**: "bicho raro!." (remove the full stop after the exclamation mark, in the source of that sentence); "Este Programa del curso es un plan." (write "Este programa del curso es un plan." or a better sentence); "ansioso" and "inmediata" for eager evaluation (use "evaluación inmediata" everywhere, with "(*eager*)" at first use; add the banned form to the terms file); the English log lines of a working script in a guide (translate them if the book wrote them; leave them if they are program output of a frozen family, and then check that the note is near); the narrow header "Se usa en" of the rubric (a shorter header or a line break, if it is simple). Leave: straight quotes (an earlier decision), the sparse page, and the Spanish credit sentence of the README.
9. **Build again**: the three documents with the Spanish locale, two times into two scratch folders, equal hashes (the method of `plans/bow-es/records/b01-rebuild.md`). Copy the results to the root. Run the PDF lint.
10. `plans/bow-es/records/c02-polish-2.md`: one row for each finding F1 to F16 (what you changed and where, or why not), for each corrected diagram the file and what you changed, `diagrams-looked-at: N`, `diagrams-with-a-line-through-a-label: 0`, the checks and tests that you added, and `hashes-equal: yes|no`.

## Do not change

- Files outside `touches`. The `gate` command. A locked program. Any fact, number, condition or warning.

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
