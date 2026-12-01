# Record of step b02-pdf-check

Date: 2026-12-01. The three PDFs in the repository root were read after the rebuild of step b01.
Images were made with `pdftoppm -r 60 -png` (and -r 80 or 90 for four pages) in a scratch folder outside the repository.
Text was made with `pdftotext -layout` in the same folder. This step changed nothing in the PDFs.

result: fail

## Pages looked at

| PDF | Pages | Total pages |
| --- | --- | --- |
| Book (`aprende-a-programar-como-un-bicho-raro.pdf`) | title 1; copyright 2; contents 3 and 10; body 11 (first page of a lesson, the introduction), 12 (diagram), 33 (wide table), 78 (table), 203 and 212 (code blocks), 242 (diagram), 258 (diagram), 309 (code and note), 346 (diagram, table, APL glyphs), 352 (table), 383 (exercises), 407 (first page of the index) | 416 |
| Study guides (`...-guias-de-estudio.pdf`) | title 1; copyright 2 (text only); contents 3 and 9; body 10 (first page of the first guide), 11, 19 (tables), 26 and 27 (diagrams), 30 (trace table), 98 (wide table, 5 columns), 132 (trace with code), 193 (diagram and trace table), 222 (table), 239 and 241 (tables) | 245 |
| Course document (`plan-de-estudios.pdf`) | all 12 pages: title 1; credit and contents 2; 3 to 12 (diagram on 4, week table on 7 and 8, tables on 6, 9, 11, rubric on 12) | 12 |

## Checks of the step

| Check | Result |
| --- | --- |
| Title and subtitle are the decided ones (D7) | Pass for the book (title page and text). The study guides and the course document use their own subtitle line (see finding F12). |
| Credit to the English book is present (D6) | Present in all three PDFs, with "(v5)" and without "y revisadas por personas", as step c02 decided. Text defects: see F1, F2, F3. |
| Acronym and phase names (D1) | Pass. Book page 11, guides page 10 and course page 3 print "Bicho raro, Impulso, Camino indirecto, Huellas y Octetos". The course diagram (page 4) uses the same names. The aside "Mentira, claro." is on book page 11. |
| House word (D8) | Pass. Book page 11 has "En este libro, un bug es un bicho." |
| Course document name (D4) | Title page, contents and the book (page 16, "El programa del curso") use "Programa del curso". Pass in the text. The file name is still `plan-de-estudios.pdf`. See F11. |
| Contents use one form for each recurring heading | Pass. I counted every heading in the body text. The recurring headings have one form each (for example "Contempla el engendro" 21 times, "Cómo se ejecuta cada programa", "Para qué sirve esta guía", "Traza una ejecución"). Humor headings of D10 a, b and d are in place ("Contempla el engendro", "te despiden", "Letra chica, pero honesta"). |
| No English heading or label | Fail. Book page 78 has a table column "Evaluación" with the values "eager", "lazy" and "deferred". See F4. No English heading was found. |
| No text outside the page | Pass on all pages looked at. Long code lines wrap with a continuation mark. |
| No table column cut | Pass. Tables on book pages 33, 78, 346, 352 and 383, guide pages 19, 98, 193, 222, 239, 241 and course pages 6 to 12 show every column. |
| Diagram labels readable | Pass for readability on book pages 12, 242, 258, 346, guide pages 26, 27, 193 and course page 4. Some labels show raw markup or touch a frame line. See F6, F13. |
| Search `grep -c "Meetings"` (only frozen-family places) | Fail. Book 6 hits, guides 6 hits, course 0. Book hits on pages 309 (regex-pcre2, allowed) and 246, 247, 254, 275, 322 (not allowed: families ed-weird, lisp-weird, haskell-weird, tar-gnu-weird print Spanish). Guide hits on pages 30, 36 and 95 are allowed (frozen families, page 30 and 95 carry the note "Estas entradas imprimen las categorías en inglés."). Guide hits on pages 23 and 24 are prose and are not allowed. See F5. |
| Search `grep -n "How each program\|Regular expressions\|Each picture"` (none) | Pass. 0 hits in all three PDFs. |
| Search `grep -c "Learn Programming the Weird Way"` (at least 1) | Pass. Book 1, guides 1, course 1. |

## Failing defects and the step that owns each

| Defect | Owner step |
| --- | --- |
| Category word "Meetings" in book prose, pages 246, 247, 254, 275, 322 | c09-categories-book |
| Category words "Meetings, Coding, Debugging, Learning" in guide prose, pages 23 and 24 | c10-categories-guides |
| English labels "eager", "lazy", "deferred" in a table, book page 78 | c08-terms (one term for one thing); c13-labels-and-vocabulary if c08 does not cover table values |

## Findings

Classes: high = wrong, misleading, English in prose or layout that loses text. medium = inconsistent or awkward. low = polish.

| ID | Class | PDF and page | Exact text or defect | Suggested owner |
| --- | --- | --- | --- | --- |
| F1 | medium | Book 3, guides 3, course 2 | The credit prints raw Markdown marks: "`LICENSE`" with backticks and "*Learn Programming the Weird Way!*" with asterisks. | c02-identity |
| F2 | medium | Book 3, guides 3 | The license note and the credit repeat one sentence: "El texto vinculante es el archivo `LICENSE`, en inglés." then "El texto vinculante de la licencia es el archivo `LICENSE`, en inglés." | c02-identity |
| F3 | medium | Book 2 and 3, guides 2 and 3, course 1 and 2 | The credit falls on the contents page (page 3), after the copyright page. In the course document there is no copyright page: the credit is the first lines of the contents page. The credit is not on a title page. | c02-identity |
| F4 | high | Book 78 | Table "Entrada / Nombre / Evaluación" with the values "eager", "lazy", "deferred" (English, while the prose says "perezosa", "diferida"). | c08-terms |
| F5 | high | Book 246, 247, 254, 275, 322; guides 23, 24 | Spanish prose names the cards in English: "1s/^/Meetings / coloca un nombre en la línea 1", "la tarjeta Meetings 7", "'#1=(\"Meetings\" \"Coding\" \"Debugging\" \"Learning\" . #1#)", "# committed total=Meetings 12 12 ...", "category=Meetings y hours=13", "Las categorías se repiten en ciclo: Meetings , Coding , Debugging y Learning", "( Meetings se repite)". The source of ed-weird, lisp-weird, haskell-weird and tar-gnu-weird now prints "Reuniones" (for example the README of lisp-weird and haskell-weird). The book text disagrees with the programs. | c09, c10 |
| F6 | medium | Book 234, 258, 264, 230; guides 27, 131 | Raw Markdown in diagram labels and captions: "`MainLoop.run` de glib", "el método `around` se ejecuta primero", "Figura 56. find-posix: `find` recorre ...", "una reducción (*fold*) de evaluación inmediata", "vincula *sql* a". | c12-diagram-labels |
| F7 | high | Book 203, 346 (and 24 more pages with the APL glyph U+2395), guides 103 to 113, 157, 186, 240 | The APL glyph for quad prints as an empty box in the PDF font. Examples: "Drawn←(10-▯IO)+?5⍴10" in a code block, "▯IO" and "▯CR y ▯FX de APL" in prose. The APL listing cannot be read as printed. This is not named in the step list. It needs a font fix in the build. | new step or v02-cold-read-fixes (build font) |
| F8 | medium | Book 127, 186, 204, 212, 368, 389, 390, 394, 403; guides 132 | English comments in code that the book wrote: "// `n` lives on, inside the returned function", "<- turn 1: asks for the first card, returns", "⍝ 1 until the total passes 40", "# the die, and the running total", "# the card, as fields", "# a scratch folder", "<- crossing card: the total before it was 34, which is <= 40", "# FAIL run N: kept going after the total passed 40", "# build and run, shows the rows and the SQLite table". Lines like "# PUNCH had 5 OR methods and 3 ran: ..." (book 253, 394, guides 132) are program output and are allowed. | c17-example-comments |
| F9 | medium | Book 11, 12, 16, guides 10 | D2 says to gloss `DEMO ONLY` once in each document as "solo demostración". The string "solo demostración" is in none of the three PDFs. | c06-intro (owner to confirm) |
| F10 | low | Book 309 | "(Más una cola de pulso.)" is a literal joke without context. It reads flat. | c18-humor |
| F11 | medium | Course PDF and README | The course document is named "Programa del curso" inside, but the file is still `plan-de-estudios.pdf` (and `plan-de-estudios.epub`, `docs/plan-de-estudios.md` in README lines 36 and 109). D4 names `programa-del-curso`. | c15-course-plan |
| F12 | medium | Guides 1, course 1 | Subtitle forms: the book prints the decided subtitle. The study guides print "Guías de estudio" and "Trazas, predicciones y evidencia para lectores avanzados. Complemento de ¡Aprende a programar como un bicho raro! v5." The course document prints "Programa del curso" and "Un curso de 16 semanas de informática con lenguajes raros." D7 says "everywhere", but these are companion documents. The owner should confirm the intent. | c02-identity |
| F13 | low | Guides 27, course 4 | A frame line crosses a diagram label: "Ejecución diferida: espera al Aggregate final" (guides 27) and "Cada semana: identifica, traza, predice, ejecuta, demuestra" (course 4). The text stays readable. | c12-diagram-labels |
| F14 | low | Book 11, 346 | Layout. Page 11 ends with about one third blank before the next paragraph. Book page 346 diagram has a lowercase label start: "miembros de un archivo tar: los nombres son instrucciones, los cuerpos son operandos". | none (polish) |
| F15 | low | Guides 222 | Table cell "conocimiento aprovechado por accidente" (row "Listar un archivo tar ... cuenta de tics"). The word "conocimiento" is in front of the standard label "aprovechado por accidente" and is unexplained. | c10 or v01 |
| F16 | low | Guides 193, book 309 | English technical words in prose and labels that a Spanish reader may not expect: "thunks" in diagram "Crear thunks" (guides 193), "callouts" (book 309, guides 95, no gloss at the first use). Accepted as tool terms, but a gloss would help. | v01 |
| F17 | low | Book, guides | D10 c ("SQLite es pura plomería.") and D10 e ("Pst, oye, tú") are not in the PDFs. The old wordings are also not in the PDFs. The README has "Pst, oye, tú". No action: noted for step c18. | c18-humor |

## Impression of each PDF

Book: the title page, the subtitle, the acronym and the house word read well and sound Spanish. The headings are uniform and the humor headings work. The weak points are leftover English card names in prose, English comments in code, raw Markdown marks in some diagram labels and the missing APL glyph.

Study guides: the structure (same eleven sections for each guide) is clear and the trace tables are easy to follow. The first guide (ModernChallenge1) still names the cards in English in prose. The copyright page is the same defective block as in the book.

Course document: it is short, clear and consistent with the book, and the week table and the rubric are complete and readable. The name "Programa del curso" is used in the text but not in the file name. The credit is raw Markdown at the top of the contents page.
