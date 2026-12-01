# Record of step z00-reader-package

## Result

The package in `review/editors/` is up to date with the book at v6. The shell of this step could not run PDF tools, so no page was looked at. Page numbers come from the records of steps `b01-rebuild` and `b02-page-check`. Where no record gives the new page, the text names the chapter and the section, and the page number is removed.

## README.md

- Page counts: book 416 to 420, guides 245 (same), course document 12 (same). Total for a full read: "unas 680 páginas" (was 670).
- New section "Cómo está ordenado el libro": the four parts and their chapter numbers (I: 1 to 10, II: 11 to 25, III: 26 and 27, IV: 28 and 29), and the maps with no number.
- Short reading route: lessons come from Part II (chapters 11 to 25). Concept chapters are named as Part I, chapters 1 to 10.
- New section "El original en inglés": one sentence that says the English original is one click away. It names the paragraph "Prefer to read in English?" and its pages (book 3, guides 3, course 2). It says that the paragraph is in English on purpose.

## formato.md

The example quoted "escuchadores" at book page 189. That text no longer exists. The example now quotes "diez oyentes de eventos sobre un mismo EventEmitter" at book page 173 (page from b02).

## pendientes.md

Count of questions: 44 before, 41 now.

- Removed: 10.
  - P14 "ansioso (eager)": now "evaluación inmediata" (b02, F8).
  - P18 cross-reference titles: fixed (c01, X1).
  - P19 rubric arithmetic: the English book now says five dimensions and 10 points (u01); the text of "cuatro dimensiones" is gone.
  - P20 quote of `CONTRIBUTING.md` in English: now in Spanish (c01, X4).
  - P21 title in italics: already right (c01, X6; b02, credit pass).
  - P22 two forms of the note on English categories, and file-like names in a column: fixed (c01, X7).
  - P23 "Este documento es un plan": fixed (c01, X8; b02, F9).
  - P24 "La página del libro": one form now (c01, X9).
  - P26 "dyn": the text is not in the Markdown sources any more.
  - P28 "(por qué span )": the text is not in the Markdown sources any more.
- Kept: 34. Of these, P12 ("oyente"), P13 ("tics"), P16, P17, P18 and all 14 decisions got new wording or new places. P31 (credit) now says v6. P29 (D4) now points to the new sentence at course page 12.
- Added: 7, from "Left for the native reader" and the low findings of b02.
  - P19 "entrada de datos".
  - P20 words of taste (arreglo, sortea, hilo, corte, engendro).
  - P21 straight quotes in prose (b02, F12).
  - P22 two titles for part D of the exercises (b02, L1).
  - P23 sentence fragment in a table (b02, L10).
  - P24 text and output of the Lisp lesson (b02, L9).
  - P25 first use of "oyentes de eventos" with no gloss (b02, L3).
- Page numbers: the old numbers are removed or replaced. New numbers (from b02) are used for P12, P13, P22, P23, P24, P25, P29 and the list of known layout defects. All other questions name the chapter and the section.
- The list "Defectos de maquetación que ya conocemos" is replaced by the open layout defects of b02 (L2, L4 to L8, the faint edges, the sparse pages). The four defects of the first list are fixed or not defects (stray backtick, indent of item 4, arrow through a label, English labels in the guide of ed and Ex).
- Not added: the second Spanish line of the README (b02, F13). The reader does not read it in the PDF files.

## Checks that ran

The gate command of the step. See the step file for the result.
