# Record of step b02-page-check

Date: 2026-12-01. Branch: plan/bow-es. The reader fixed nothing.
Page numbers are PDF page numbers (they equal the printed numbers in the book and in the guides; in the course document too).

result: fail

Reason: step c01 has three items that are `not fixed` (X2, X3 and the list with item 4). Each one is visible on a page (findings F1, F2, F3). No other high finding.

## Pages looked at

Scratch images came from a scratch folder outside the repository.

- Book (420 pages): 1, 2, 3, 11, 18, 25, 26, 36, 56, 126, 166, 188, 206, 263, 266, 283, 311, 340, 351, 375. All 524 bookmarks were also checked by program.
- Guides (245 pages): 1, 2, 3, 12, 26, 55, 96, 180, 215. Text read in full for the contents, 1.x, 2.x and the rubric-free sections that carry the claims.
- Course document (12 pages): all 12 pages (images of all pages, text of all pages).
- Text layers of all three PDFs, searched with the patterns of the step.
- Link targets and bookmarks, read with the PDF library (2179 + 811 + 24 internal links, 3948 + 739 + 114 external links).

## Check 1: the outline of the book

Contents as printed (page of the bookmark), compared with decision D2 and the target:

| Item | Printed | Page | Result |
| --- | --- | ---: | --- |
| Introduction, no number | Introducción: por qué existen estas lecciones | 11 | pass |
| Map, no number | Por objetivo | 18 | pass |
| Part | Parte I: Conceptos | 25 | pass (D2 text) |
| Map, no number | Por concepto de informática | 26 | pass |
| Chapters 1 to 10 | 1 Cómo leer un programa adversarial (36), 2 ¿Qué cuenta como máquina? (44), 3 Flujo de control y continuaciones (63), 4 Evaluación y demanda (78), 5 Los lenguajes formales como sustratos de cómputo (100), 6 Estado más allá de las variables (118), 7 Efectos, errores y confirmación (139), 8 Fugas de abstracción y dependencia de la implementación (157), 9 Casos de estudio comparativos (166), 10 Eventos, retrollamadas y flujo de control reactivo (185) | 36 to 185 | pass |
| Part | Parte II: Lenguajes | 200 | pass |
| Map, no number | Por lenguaje | 201 | pass |
| Lessons 11 to 25 | 11 APL (204), 12 AWK (212), 13 C#, LINQ y XAML (220), 14 COBOL (240), 15 ed y Ex (247), 16 Common Lisp (254), 17 find (262), 18 Forth (268), 19 Haskell (275), 20 JavaScript (282), 21 m4 (294), 22 GNU Make y CMake (301), 23 Expresiones regulares: cinco motores, cinco personalidades (309), 24 tar (323), 25 Tcl (331) | 204 to 331 | pass |
| Part | Parte III: Patrones y problemas | 339 | pass |
| Map, no number | Por patrón de solución | 340 | pass |
| 26, 27 | 26 Problemas superados (351), 27 Problemas de bloqueo (362) | 351, 362 | pass |
| Part | Parte IV: Práctica | 370 | pass |
| 28, 29 | 28 Ejercicios (371), 29 Solucionario (393) | 371, 393 | pass |
| Back index, no number | Índice | 411 | pass |

- Section numbers follow their chapter (1.1 to 29.32, checked in the contents text). Pass.
- The first page of all 29 chapters was compared with the contents by program (the heading text, with its number, is on the bookmark page): 29 of 29 equal. Four were also read as images (1, 9, 26 and the part title pages 25, 339).
- Bookmarks: 524 checked by program (heading text found on the target page). 523 match. One differs only by a space around a code word ("12.3 ... ( awk-weird)") and its heading is on the page. Pass.
- The build has no running heads. The chapter number at the heading equals the contents everywhere.
- The introduction (page 16) states the outline in words ("capítulos 1 a 10", "11 a 25", "26 y 27", "28 y 29"). It agrees. Pass.

## Check 2: chapter references

Total checked: 26 groups of numbers (course document 14, guides 9, book introduction 4 ranges), plus every internal link by program. Wrong: 0. Stale numbers found by search: 0.

| Where | Text | Meaning (title or link target) | Printed number | Result |
| --- | --- | --- | ---: | --- |
| Course 7 | week 1: "Cap. 1, guía de lectura de programas adversariales" | informatica/01 Cómo leer un programa adversarial | 1 | ok |
| Course 7 | week 2: "Cap. 2, guía de COBOL" | 02 ¿Qué cuenta como máquina? | 2 | ok |
| Course 7 | week 3: "Cap. 3, guía de Forth" | 03 Flujo de control y continuaciones | 3 | ok |
| Course 7 | week 5: "Cap. 6, guía de ed y Ex, guía de estado" | 06 Estado más allá de las variables | 6 | ok |
| Course 7 | week 7: "Cap. 4, guía de la demanda" | 04 Evaluación y demanda | 4 | ok |
| Course 8 | week 10: "Cap. 10, guía de eventos" | 10 Eventos, retrollamadas y flujo de control reactivo | 10 | ok |
| Course 8 | week 11: "Cap. 7, guía de efectos" | 07 Efectos, errores y confirmación | 7 | ok |
| Course 8 | week 13: "Cap. 8, guía de portabilidad" | 08 Fugas de abstracción y dependencia de la implementación | 8 | ok |
| Course 8 | week 14: "Cap. 5, guía de lenguajes formales" | 05 Los lenguajes formales como sustratos de cómputo | 5 | ok |
| Course 8 | week 15: "Cap. 9, solo las secciones 9.11 y 9.12" | 09, sections "¿Dónde vive el programa...?" and "Cómo se escribe un programa..." (anchors) | 9.11, 9.12 | ok |
| Course 5 | "Los diez capítulos de concepto son del Cap. 1 al Cap. 10" (2 numbers) | Part I | 1, 10 | ok |
| Guides 12 | table "Capítulos del libro": Lectura de programas adversariales | chapter 1 | 1 | ok |
| Guides 12 | Estado y control más allá de las variables | chapters 2, 3, 6 | 2, 3, 6 | ok |
| Guides 12 | Evaluación, demanda y pereza | chapter 4 | 4 | ok |
| Guides 12 | Lenguajes formales y máquinas raras | chapter 5 | 5 | ok |
| Guides 12 | Efectos, errores y confirmación | chapter 7 | 7 | ok |
| Guides 12 | Portabilidad, abstracción y costo | chapter 8 | 8 | ok |
| Guides 12 | Eventos, retrollamadas y control reactivo | chapter 10 | 10 | ok |
| Guides 13 | Diseño comparativo de máquinas | chapter 9 and the pattern map | 9, patrones | ok |
| Book 16 | "La Parte I ... capítulos 1 a 10 ... Parte II 11 a 25 ... Parte III 26 y 27 ... Parte IV 28 y 29" | the outline | all | ok |

- The table of the guides has 8 rows. All 8 are right. The numbers are plain text (no link), so no link can open a wrong chapter.
- All 10 links with "Cap. N" in the course document point to the file with the same number (`informatica/NN-...`). Pass.
- Internal links (book 2179, guides 811, course 24): all resolve. Link text that equals a bookmark title was compared with the target page: no mismatch. 39 flagged links have generic text ("estado", "ejercicios", "tar", "CMake") and a plausible target.
- Search for stale forms: "capítulo N" and "Cap. N" only as in the table; no "Chapter", no "lección N", no "v4", no "v5", no "plan-de-estudios" in any text layer. Pass.

## Check 3: the pointer paragraph "Prefer to read in English?"

| PDF | Page | Count | Before the contents | Format | Text equals D1 | Link target | Result |
| --- | ---: | ---: | --- | --- | --- | --- | --- |
| Book | 3 | 1 | yes (the contents start below it) | bold lead-in, italic linked title, no raw marks | yes | `.../learn-programming-the-weird-way/blob/HEAD/learn-programming-the-weird-way.pdf` (book) | pass |
| Guides | 3 | 1 | yes | bold lead-in, italic linked title | yes | `.../blob/HEAD/learn-programming-the-weird-way-study-guides.pdf` (guides) | pass |
| Course document | 2 | 1 | yes | bold lead-in, italic linked title | yes | `.../blob/HEAD/curriculum.pdf` (curriculum) | pass |
| README.md | line 6 | 1 | after the line with the count and its comment, before the first paragraph | bold lead-in, italic title, link in Markdown | yes | `.../learn-programming-the-weird-way#readme` (English README) | pass |

- "¿Prefieres leer en español?" does not occur in any text layer or in README.md. Pass.
- The pointer of the course document shares page 2 with the contents (build 12 pages). Pass.
- One small point: README.md has a second line, "Esta es la edición en español de [*Learn Programming the Weird Way!*](...)", that repeats the idea in Spanish. It is not the pointer paragraph. See finding F13.

## Check 4: the rubric

| Dimension | Marked in the table | Text says |
| --- | --- | --- |
| Traza y predicción | B, F | |
| Evidencia | B, F, P | |
| Grado de garantía | B, F, P | |
| Mecanismo | B, F | |
| Reproducibilidad | F, P | |
| Ventajas y desventajas | F | |
| Seguridad | B, F, P | |

- Marked B: 5 dimensions (traza, evidencia, grado, mecanismo, seguridad). 5 x 2 = 10. The text says "las cinco dimensiones marcadas con B ... hasta 10 puntos". Agree.
- Marked F: 7. The text says "las siete dimensiones". Agree. Marked P: 4 (evidencia, grado, reproducibilidad, seguridad); the text sends the reader to "las dimensiones marcadas con P". Agree.
- The weights: 30 + 20 + 40 + 10 = 100 %. Pass. Weeks: 1 to 15, 8, 16, 16. Pass. The 16 weeks and the phases (B 1 to 2, I 3 to 6, C 7 to 10, H 11 to 13, O 14 to 15, review 16) agree between the diagram and the table. Pass.
- SI-040 (rubric total) is corrected: no "8 puntos" in the text. Pass.

## Check 5: the credit and the title pages

| PDF | Copyright page | English title in italics | "(v6)" | "y revisadas por personas" | Count | Result |
| --- | --- | --- | --- | --- | ---: | --- |
| Book | 2 | yes (font check) | yes | absent | 1 | pass |
| Guides | 2 | yes | yes | absent | 1 | pass |
| Course document | 1 (title page, small print) | yes | yes | absent | 1 | pass |

Title pages: book "¡Aprende a programar como un bicho raro! v6" and the decided subtitle; guides "Guías de estudio ... Complemento de ... v6"; course "Programa del curso ... Complemento de ... v6 y de sus guías de estudio". All name v6. Pass.

## Check 6: the two assurance labels

- `ObjectDataProvider`: "garantizado" in the book (chapter 20 page 10665 text, "Etiquetas") and in the guides (three places: XAML trace table, XAML concept table, summary table). One label in every place. Pass.
- Make remake and restart: "garantizado" for the restart itself (book chapter 22 "Etiquetas"; guide of Make table; guide of comparative design), and "aprovechado por accidente" only for the use as a loop, in the same words everywhere. The book chapter 8 (Ley de Hyrum) says the same. One label for each claim. Pass.

## Check 7: items of step c01-polish

| Item | Verdict | Evidence |
| --- | --- | --- |
| X1 titles in cross-references | fixed | Seven links to the events guide carry its full title; "Lectura de programas adversariales" and "Cómo leer un programa adversarial" are right; "Expresiones regulares: cinco motores, cinco personalidades" in full (guides 4666, 4006). Short guide titles stay only in table rows. |
| X2 stray backtick in the regex guide | not fixed | Guides page 96, last row of the table "La pila del presupuesto": cell prints "`(?(b)...". The record c01 says the cause is the English file (SI-049). The defect is still printed. |
| X3 arrows and frames that cross diagram labels | not fixed | Not changed in c01. Course page 4, book pages 56, 126 and 266 still have a line through a label (details in F2). |
| X4 English quote from CONTRIBUTING | fixed | Book page 17 area (exercise text): quote is the Spanish text ("sin caracteres Unicode invisibles ni que cambien la dirección del texto..."). |
| X5 working-copy labels in English | fixed | Guides page 164: "después del paso 1 (las categorías son direcciones):" and "después del paso 2 (las horas como reglas de reescritura):". (Other English lines of a working script remain, see F11.) |
| X6 English title in italics in the credit | fixed | Font check: italic in all three PDFs. |
| X7 (a) file names in the column "Lección" | fixed | Book page 18: the column shows titles (APL, AWK, "C#, LINQ y XAML (...)", "GNU Make y CMake"). |
| X7 (b) "Intentionally empty." | left, as decided | It is a quote of the source code (book, chapters 13 and 28). |
| X7 (c) one wording of the note on English categories | fixed | Only "Esta entrada imprime las categorías en inglés." (6 places: book 1, guides 5). |
| X8 "Este documento es un plan." | fixed | Course page 12: "Este Programa del curso es un plan." (capital P: see F9). |
| X9 "La página del lenguaje/libro es" | fixed | Only "La página del libro es ..." (11 places in the guides). |
| List of the course document, item 4 indent | not fixed | Course page 5: item "4. Demuestra." has another indent than items 1 to 3. |
| Taste words: one spelling "tic" | partly | Prose is "tic/tics" almost everywhere, but "46 ticks" and "65 ticks" are still in prose (book pages 381 and 382). |
| Taste words left for the native reader | left, as decided | "escuchador", "tiradas", "ansioso (eager)", double parenthesis in the course document. |

Counts: fixed 8, left as decided 2, partly 1, not fixed 3.

## Check 8: checklist of the earlier step (v4-es-2 b02-pdf-check)

| Check | Result |
| --- | --- |
| Title and subtitle are the decided ones (D7 subtitle on the book; guides and course have their own subtitle) | pass |
| Acronym "Bicho raro, Impulso, Camino indirecto, Huellas y Octetos" and aside "Mentira, claro." | pass (book page 11; "La B es recursiva. Es la de Bicho raro." in the guides and the course document) |
| No English heading or label | pass (headings all Spanish; "Prefer to read in English?" is the allowed pointer) |
| No text outside the page | pass (program check of all blocks: none within 30 pt of the page edge) |
| No cut table column | pass on the pages looked at (18, 166, 340, 351, guides 12, 96; course 6 to 12) |
| Readable diagram labels | partly: labels are readable but crossed by lines (F2) |
| Credit once, formatted | pass |
| "Meetings" only in allowed places | pass. Book: 1 (code of regex-pcre2, page 311, note present). Guides: 10 hits, all in frozen-family traces (LINQ, PCRE2, .NET) and each section has the note. Course: 0. |
| "How each program", "Regular expressions", "Each picture" | none in all three. Pass |
| "Learn Programming the Weird Way" | present (credit, pointer) in all three. Pass |

## Check 9: regression search

| Search | Book | Guides | Course | Result |
| --- | --- | --- | --- | --- |
| Raw `**` | 1 (code `**/*.xaml`, legal) | 0 | 0 | pass |
| Raw `*word*` marks | 0 | 0 | 0 | pass |
| Stray backtick | 0 | 1 (F1) | 0 | fail |
| Raw HTML tags | 0 (33 hits are code: `<name`, `<lambda>`, `<folder>`, `<Page .../>`) | 0 (hits are code) | 0 | pass |
| "plan-de-estudios", "v5", "v4" | 0 | 0 | 0 | pass |
| "¿Prefieres leer en español?" | 0 | 0 | 0 | pass |

English in prose: the runs " the ", " is ", " and ", "What ", "Where " gave 64 hits. Every one is code, program output (handle is closed, the clock ran out, PUNCH had 5 OR methods..., FAIL: the body must be empty), a code comment, a cited title (Boucher and Anderson; Hughes; Gray; Bratus), or the pointer paragraph. Two lines are English output of a working script that the guide shows as it is: see F11. No other English sentence in prose.

## Check 10: fresh sample read as a native reader

Read: book intro, steps of a lesson, three kinds of knowledge, the map pages, chapter 1 opener, chapters 11.2, 20.2, 23.3, 26, 28.3, guides 1.x and 2.x, 8.5.2, 15.9, 19.9, all of the course document. The Spanish is fluent and idiomatic. The humor holds: "Las acrobacias son la puerta", "Contempla el engendro", "¿Cómo demonios funciona eso?", "Haz esto en producción y te despiden", "Mentira, claro.", "En este libro, un bug es un bicho. El bicho raro eres tú." Latin American register is consistent ("computadora", "costo", "licenciatura", "arreglo"). Findings of the read are in F4 to F14.

## Findings

| # | PDF | Page | Exact text | Severity | Suggested correction |
| --- | --- | ---: | --- | --- | --- |
| F1 | Guides | 96 | Table cell prints "`(?(b)..." (last row, "Prueba de la pasada 4"). A stray backtick shows. Step c01 X2 is `not fixed`. | high | Remove the backtick from the cell. The English cell has a code span with a bare pipe, so patch the Spanish cell (edition block or declared patch) or write the cell as plain text "(?(b)...)" without a code span. |
| F2 | Course | 4 | Diagram "Cada semana: identifica, traza, predice, ejecuta, demuestra": the arrow from "Inicio: fase = B" crosses the frame label; the loop line runs through the four-line label "No, primera pasada: lee tu propio trabajo como lo haría un adversario"; the node "C: Camino indirecto, semanas 7 a / 10" breaks "10" onto its own line. | high | Step c01 X3 is `not fixed`. Shorten the labels ("No: primera pasada, lee tu trabajo como adversario"), shorten the frame title, and write "semanas 7 a 10" with a no-break space or shorter text ("C: Camino indirecto, sem. 7 a 10"). |
| F2b | Book | 56 | Figure 5: the arrow passes through "la regla 1 va primero", "regla 2", "regla 3: terminal". | high (X3, same item) | Edge labels are drawn on the line. Put the labels beside the arrow (shorter text, or a line break) or accept and document that the diagram tool does it in English too. |
| F2c | Book | 126 | Figure 22: label "x: aparece primero aquí" sits on the frame lines of both scopes and the line crosses it. | high (X3, same item) | Shorter label ("x: primero aquí") so that it stays inside the frame. |
| F2d | Book | 266 | Figure 56: the line crosses "sí: hora, cuenta regresiva o los dados de la siguiente tarjeta"; the node "find visita un directorio: su nombre y su ruta eligen una rama / -o" leaves "-o" alone on a line. | high (X3, same item) | Shorten the edge label ("sí: hora, cuenta atrás o dados"); write the node as "...eligen una rama con -o". |
| F3 | Course | 5 | Section 1.4, numbered list: item "4. Demuestra." has another indent than items 1 to 3 (the number is shifted left). Step c01 "list with item 4" is `not fixed`. | medium | Find the cause in the style sheet (list item with a long inline code or a hard break) or change item 3 so the list is built as one block. |
| F4 | Book | 381, 382 | "La ejecución necesita 46 ticks." and "65 ticks" in prose, while all other prose says "tic/tics". | medium | Change both to "tics" (keep `--ticks` in code). |
| F5 | Book, guides | 15 and chapter openers | The recurring question is worded two ways: "¿En qué circunstancias esta terrible idea se convertiría en una decisión de ingeniería razonable?" (page 15) and "¿En qué circunstancias esta idea terrible se volvería razonable?" (every lesson heading). | medium | Use one wording in the introduction and in the headings. |
| F6 | Book, guides | many | "escuchador" for "listener": about 119 uses in the book and 41 in the guides. A native programmer says "oyente" or "manejador/detector de eventos" (MDN Spanish uses "detector"/"oyente"). | medium (taste, many uses) | Decide with the native reader. If he agrees, replace by "oyente de eventos". |
| F7 | Book | 375, TOC 29.7 | Heading 28.3.6 "la reescritura del error por uno"; the contents show 29.7 "la reescritura con error de uno". Also 28.3.5 "B5. CMake: muta el literal" (page 375) against 29.6 "B5. CMake: modifica el literal". The same exercise has two titles. | medium | One title for each exercise in the exercise chapter and in the solutions ("error por uno" is the common Spanish term; "modifica"). |
| F8 | Book | 356, 376 | "Operadores ansiosos" / "es ansioso (eager)" while chapter 4 says "evaluación inmediata". Two terms for one idea. | low | Use "inmediato" in both, or define "ansiosa" once. |
| F9 | Course | 12 | "Este Programa del curso es un plan." The capital P in the middle of a sentence reads like an error, and the sentence says little. | low | "Este programa del curso es solo un plan: no cambia el libro..." or "Este documento es un plan." |
| F10 | Book | 18 | "Tres objetivos sostienen todo en ¡Aprende a programar como un bicho raro!. Cada uno" ("!." joins an exclamation title to a full stop). | low | Rewrite: "Tres objetivos sostienen este libro. Cada uno..." or put the title in italics and drop the full stop. |
| F11 | Guides | 120 | English lines of a working script shown as output: "building the pipeline: nothing asked yet (asks = 0)", "pipeline built: asks = 0", "ask 1: machine answers ...", "toArray done". The program is not a frozen family. | low | Either translate the log lines or add the note that the log is English output of the working script. |
| F12 | Book, guides, course | many | Straight quotes ("...") in Spanish prose. | low | Use Spanish quotes (comillas angulares or curly) if the build allows. |
| F13 | README.md | 8 | Second line "Esta es la edición en español de [*Learn Programming the Weird Way!*](...)" repeats the pointer paragraph in Spanish. | low | Delete it or merge it into the pointer paragraph, so the README has one pointer. |
| F14 | Course | 12 | The rubric table header "Se usa en" is in a column so narrow that it breaks into three lines ("Se / usa / en"). | low | Header "Aplica a" or widen the column. |
| F15 | Book | 11 | Page ends with about a quarter of the page empty, in the middle of the paragraph that starts "Empieza con un total de cero ...". Lint also lists sparse pages 200, 203, 339, 370 (part title pages; allowed) and vector paths past the right margin on pages 166 and 167 (page 166 looked fine). | low | Check the widow and orphan setting for the heading "Qué hace el reto". |
| F16 | Guides | 55 | The sequence diagram has very small text in a tall narrow note box. Readable on screen, small on paper. | low | Widen the note box or shorten its text. |

No finding is `high` for the outline, the references, the pointer paragraphs, the rubric, English in prose, Spanish names in frozen-family code, or lost text.

## Left for the native reader

- "escuchador" (F6), "arreglo" against "array" in prose, "sortea" for a random draw of hours, "tiradas de dado", "hilo", "retrollamada (callback)" (the owner decided this one).
- "Contempla el engendro", "¿Cómo demonios funciona eso?", "Mentira, claro.": does the tone suit a Spanish reader? The reader of the record finds them funny.
- Frozen-family traces that print English category names inside a Spanish table ("Meetings (Reuniones)" in one row, "book (Depuración)" in another). Decided by D11, but the mix on one page is odd.
- "la reescritura con error de uno" against "error por uno" (F7): which term he prefers.
- Capital letters of "Programa del curso" inside prose (F9).
- "Trojan Source", "Ley de Hyrum", "pickling de objetos" ("pickling" stays in English in a heading).
