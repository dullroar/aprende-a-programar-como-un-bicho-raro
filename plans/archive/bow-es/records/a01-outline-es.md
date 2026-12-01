# Record of step a01-outline-es

## Result

The Spanish outline was already right after step `u01`. This step checked it, checked every chapter reference,
and added the edition check that keeps the references right.

## The Spanish outline

Printed by `BOOK_LANG=es python3 -B lessons/book/build.py --outline` (file names shortened):

- No part, no number: introduction ("Introducción: por qué existen estas lecciones"), "Por objetivo".
- Parte I: Conceptos: map "Por concepto de informática" (no number), then chapters 1 to 10.
- Parte II: Lenguajes: map "Por lenguaje" (no number), then lessons 11 to 25 (APL is 11, Tcl is 25).
- Parte III: Patrones y problemas: map "Por patrón de solución" (no number), "Problemas superados" 26, "Problemas de bloqueo" 27.
- Parte IV: Práctica: "Ejercicios" 28, "Solucionario" 29.
- No part, no number: "Índice".

The part names are the ones of decision D2. The numbers are the same as in the English outline.

## References checked

| Document | Numbered references with a link | Wrong |
| --- | --- | --- |
| Course document (`docs/programa-del-curso.md`) | 9 | 0 |
| Study guides (column "Capítulos del libro") | 10 | 0 |
| Book chapters | 0 | 0 |

Other mentions by number, read by hand: the introduction, `lessons/README.md`, `README.md` and `lessons/book/README.md`
(chapters 1 to 10, 11 to 25, 26 and 27, 28 and 29); `lessons/book/VERSIONS.md`; chapter 9 sections 9.11 and 9.12 in the
course document (they point to the 11th and 12th section of chapter 9: right); RFC section numbers in chapter 7 (not book
chapters). No PO file needed a change.

`GUIA-DEL-REPO.md` does not describe how the book is arranged, so it did not change.

## The new check

- Test `lessons/book/test_chapter_references.py` (added by `u01` with the Spanish forms "Cap." and "capítulo"): it passes under `BOOK_LANG=es` (3 tests).
- Edition check **E19** in `tools/edition_checks.py`. The number E18 was already used by the pointer paragraphs (step `u01`), so this check has the next free id.
  A numbered reference with a link ("Cap. N", "capítulo N", or a bare number in a table) must name the printed number of the linked chapter.
  The printed numbers come from `lessons/book/chapters.txt`, without the introduction, the maps and the back index.
  Fixtures: `tools/fixtures/edition/E19/pass` and `fail`. Test: `test_e19_chapter_references_name_the_printed_number` in `tools/test_edition_checks.py`.

Tool changes: `tools/edition_checks.py` and `tools/test_edition_checks.py` only.

chapter-references-wrong: 0
