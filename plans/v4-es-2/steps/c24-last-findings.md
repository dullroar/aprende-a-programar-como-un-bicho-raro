---
id: c24-last-findings
status: done
depends_on: [k05-audit-fixes]
touches:
  - "*.pdf"
  - "*.epub"
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - translation/**
  - tools/**
  - memory/**
  - plans/v4-es-2/records/**
  - plans/v4-es-2/steps/c24-last-findings.md
lane: none
gate: test -s plans/v4-es-2/records/c24-last-findings.md && grep -q '^hashes-equal: yes$' plans/v4-es-2/records/c24-last-findings.md && test "$(pdftotext -layout aprende-a-programar-como-un-bicho-raro.pdf - | grep -c 'ed and Ex\|ni un solo variable\|las variable \|un unknown global\|\*[Cc]allout\*\|son permitido\|es garantizado')" -eq 0 && test "$(pdftotext -layout aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf - | grep -c 'Casos de estudio comparados\|Patrones de solución\|\*[Cc]allout\*')" -eq 0 && python3 -I tools/edition_checks.py && python3 -I tools/humor_register.py --check && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T17:09:23Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Correct the last findings of the third page check

The third page check of the PDFs is `plans/v4-es-2/records/b02-pdf-check-third.md`. It found no high finding. It found the items below. Read the record for the pages and the exact text. You cannot run the PDF tools; the gate of this step searches the text of the built PDFs. Work from the sources: search the Spanish Markdown and the PO files for each quote.

## Change

1. **W1, raw marks in diagrams**: "Función de *callout*", "en cada *callout*", "*Callout* de inicialización" print the asterisks. Diagram labels and figure captions do not render Markdown. Write the word without marks there. Search every diagram and caption for `*` marks, not only these.
2. **W2 and CR-24, titles in cross-references**: a cross-reference must use the exact title of its target. Guide 22 is "diseño comparado de máquinas" and the references say "Diseño comparativo de máquinas"; the guides link to "Casos de estudio comparados" and "Patrones de solución" and the book titles are "Casos de estudio comparativos" and "Por patrón de solución". Choose the title that the target prints (for "comparado" or "comparativo" choose one form for the whole edition: "comparativo") and make every reference agree. Add a check with a test: the link text of a cross-reference that quotes a title must be a title that exists.
3. **CR-16**: book table: "uno for/iterador" and "or detiene la cadena de métodos" (English words left in prose cells; `or` is a keyword only inside code marks).
4. **CR-19**: the tar lesson uses "archivo" for the tar archive and for a file inside it. The quote is in `translation/po/lessons/languages/tar.md.po`. Use "archivo tar" (or "el tar") for the archive and "fichero" is NOT allowed (Latin American edition): use "archivo tar" for the archive and "archivo" for a member, and make each sentence clear.
5. **CR-34 and CR-53, agreement errors**: "ni un solo variable", "elimina las variable", "son permitido", "es garantizado" (where a label name is used as an adjective). Correct the grammar. For the three assurance labels, write the sentence so that the label keeps its form, for example "tienen la etiqueta **permitido por la implementación**".
6. **CR-36**: "Lección: ed and Ex." becomes the Spanish title of that lesson.
7. **W3**: one gloss for callout everywhere: "(llamada de salida)".
8. **W4**: English comments in listings that the book wrote ("# the stop rule", "# the final state: 41+ tally marks"). If the listing is a copy of a locked program of a localized family, see why the localized comment is not printed. Check E13 must see these lines after step `k05`; if it does not, extend it with a test.
9. **W5**: the diagrams call the callout `book` "libro". It is an identifier of the program: write `book`.
10. **W7**: "un unknown global" in prose.
11. **CR-05, the chapter numbers in the table of the guides** ("Capítulos del libro"): the numbers must be the chapter numbers that the printed Spanish book has, as the course document already uses. This is a cross-reference of the edition, not a fact of the book. Correct it. Keep the source issue row for the English book.
12. **N4**: the diagram label "Crear thunks (diferidos)" stays (the label size is the reason).
13. **Low findings carried over** (N7 a raw backtick in a table cell of the guides, N8 a list indent in the course document, N9 to N11): correct each one that is simple.
14. **Not changed, by decision**: CR-01 (the rubric says four dimensions and 8 points; the table marks five). It is a fact of the English book and the owner must decide which is right. Check that `translation/source-issues.md` has the row (SI-040) and that it says the edition prints the same conflict.
15. Build the three documents again with the Spanish locale, two times into two scratch folders, and compare the hashes (the method of `plans/v4-es-2/records/b01-rebuild.md`). Copy the results to the root.

`plans/v4-es-2/records/c24-last-findings.md`: one row for each item, the checks and tests that you added, and `hashes-equal: yes|no`.

## Do not change

- Any fact, number, condition or warning. A locked program. The workflow.

## Record

Fill the record file. The driver sets the status.
If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
