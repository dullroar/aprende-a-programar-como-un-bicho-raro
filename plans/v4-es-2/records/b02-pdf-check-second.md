# Record of step b02-pdf-check (second check)

Date: 2026-12-01. The three PDFs in the repository root were read after the second build (step c23).
Images were made with `pdftoppm -r 60 -png` (and -r 70, 110 and 250 for some pages) in a scratch folder outside the repository.
Text was made with `pdftotext -layout` in the same folder. This step changed nothing in the PDFs.

result: fail

Reason: one new high finding (English text in a printed worksheet, guides page 235) and several medium findings. No high finding of the first record is `not fixed`.

## Pages looked at

| PDF | Pages | Total pages |
| --- | --- | --- |
| Book | title 1; copyright and credit 2; contents 3 and 9; body 20 (wide table), 43 (diagram), 60, 100, 150 (tables), 199 (table, first page of chapter 14), 203 (APL, 110 dpi, and a 250 dpi crop), 230 (diagram), 260 (first page of a lesson), 300, 309 (code and note), 346 (diagram, APL, 110 dpi), 351 (table, APL, 110 dpi), 380, 400 (exercises and answers), 411 (index) | 416 |
| Study guides | title 1; copyright and credit 2; contents 3; body 10 (first page of the first guide), 24, 36, 60 (tables), 95 (trace table), 120 (trace table and code), 160, 193 (diagram and table), 200, 235 (worksheet), 244 (table) | 245 |
| Course document | all 12 pages (title page with credit 1; contents 2; 3 to 12; diagram 4; week table 7 and 8; tables 6, 9, 11; rubric 12) | 12 |

## Part A: the findings of the first record

| ID | Class | Verdict | Where now, and what is printed |
| --- | --- | --- | --- |
| F1 | medium | fixed | Book 2, guides 2, course 1. The credit and the license note are formatted text. `LICENSE` is in a code style. "Learn Programming the Weird Way!" has no asterisks. |
| F2 | medium | fixed | Book 2 and guides 2 say the binding license text once ("Esta traducción de la licencia es informativa. El texto vinculante es el archivo LICENSE, en inglés."). The credit does not repeat it. The course page 1 says it once. |
| F3 | medium | fixed | The credit is on the copyright page (book 2, guides 2) and on the title page (course 1). It is no longer on the contents page. |
| F4 | high | fixed | The text layer of the book has no "eager", "lazy" or "deferred" in a table. Book 20 shows Spanish terms. The one hit, book 372, is "ansioso (eager)" in prose, as a gloss. |
| F5 | high | fixed | The book has one "Meetings" in prose-like text, on page 309, in the pattern of the frozen family regex-pcre2, with the note "Esta entrada imprime las categorías en inglés." on the same page. Book 246, 247, 254, 275, 322 now say "Reuniones" and so on. Guides: 6 hits, all in frozen families (C# guide pages 23, 24, 30, 36; pcre2 trace page 95 with the note). On page 23 the prose says "Reuniones ( Meetings )" and "Este programa congelado imprime los nombres entre paréntesis, en inglés." This is allowed. See N9 for a small point. |
| F6 | medium | fixed | No raw backtick or asterisk in the diagram labels or captions that were named. Book 230 and 234 show "MainLoop.run de glib" with no marks. "Figura 56. find-posix: find recorre ..." is clean. A new small case is N7. |
| F7 | high | not a defect | The quad prints as a real glyph. Book 203, 346 and 351 at 110 dpi show a thin square outline in "Drawn←(10-⎕IO)+?5ρ10", "⎕IO", "⎕CR" and "⎕FX". The 250 dpi crop of page 203 shows the same square in the code block and in prose. The APL quad is a square by definition. `pdffonts` lists only DejaVu fonts. The system `DejaVu Sans Mono` has U+2395 in its character set, the PDF text layer holds U+2395, and only `DejaVu-Sans-Mono` carries monospace text. A reader who does not know APL may take the square for a missing-glyph box. The book says in the same chapter that the glyphs are APL. No fix needed. |
| F8 | medium | fixed | A search of the book text for the nine comments of the first record found none. The English lines left are program output (book 253, 394, 404). No English comment in a book listing of a localized family was found. One raw backtick remains in a comment (N7). |
| F9 | medium | fixed | "DEMO ONLY (en español, "solo demostración")" is on book 11, guides 5 (and 11, 23), course 5. |
| F10 | low | fixed | Book 309: "(Además, un fragmento final que marca el pulso.)". It reads clearly. "marca el pulso" is a little technical but fits the lesson. |
| F11 | medium | fixed | The file is `programa-del-curso.pdf`. No text of the three PDFs uses "plan de estudios" or "plan-de-estudios". |
| F12 | low | not a defect | The guides and the course document keep their own subtitle lines. Decision D7 is for the book. The book title page has the decided subtitle. |
| F13 | low | not fixed | A frame line still crosses a label. Course 4: "Cada semana: identifica, traza, predice, ejecuta, demuestra". Book 230: "Ejecución diferida: espera al Aggregate final". Text stays readable. Step c23 left it on purpose. |
| F14 | low | fixed | Book 346: the label now starts with a capital letter, "Miembros de un archivo tar: ...". The blank space on page 11 was not checked again and is polish. |
| F15 | low | partly | The table cell is changed. The same wording remains in prose: "es conocimiento aprovechado por accidente" on book 246, book 324 and guides 224. See N5. |
| F16 | low | not fixed | "thunks" and "callouts" are still in English without a gloss at the first use in most places. See N3 and N4. |
| F17 | low | not a defect | "SQLite es pura plomería." and "Pst, oye, tú" are in files that the PDFs do not include. |

## Part B: the checks of the step

| Check | Result |
| --- | --- |
| Title and subtitle are the decided ones | Pass. Book 1 prints the decided title and the D7 subtitle. The guides and the course document print their own subtitle lines (not a defect, F12). |
| Credit to the English book is present | Pass. Book 2, guides 2, course 1. Each names "Learn Programming the Weird Way!" (v5), the authors, and the license file. It has no "revisadas por personas", as planned. |
| Acronym, aside and house word | Pass. "Bicho raro, Impulso, Camino indirecto, Huellas y Octetos" on book 11, guides 10, course 3. "Mentira, claro." and "En este libro, un bug es un bicho. El bicho raro eres tú." are on book 11. |
| Course document name | Pass. "Programa del curso" on the title page, in the contents and in the heading. |
| Contents use one form for each recurring heading | Pass. Contents of the book (pages 3 to 9) and of the guides (page 3) show one form each ("Para qué sirve esta guía", "Traza una ejecución", "Contempla el engendro", "Haz esto en producción y te despiden"). |
| No English heading or label | Fail, small. Headings and table labels with the English word "callout" or "thunk": book 309 "27.3 PCRE2: los callouts como conjunto de instrucciones"; guides 95 "8.5.1 PCRE2: la conversación de callouts" and the table column "Callout"; guides 193 diagram label "Crear thunks". See N3, N4. |
| No text outside the page | Pass on all pages looked at. |
| No table column cut | Pass. Tables on book 20, 60, 150, 199, 346, 351, guides 36, 60, 95, 120, 193, 244, and course 6 to 12 show every column. |
| Diagram labels readable | Pass. A frame line touches a label (F13). |
| `grep -c "Meetings"` only in allowed places | Pass. Book 1 (page 309, frozen family, with the note). Guides 6 (frozen families, with the note or an explanation). Course 0. |
| `grep -n "How each program\|Regular expressions\|Each picture"` (none) | Pass. 0 hits in all three PDFs. |
| `grep -c "Learn Programming the Weird Way"` (at least 1) | Pass. 1 in each PDF. |
| Raw Markdown characters in print | Pass with two small cases (N7). |
| English in prose | Fail. See N1, N2, N6. |
| Listing or output of a localized family with English card names | Pass. Book 380 and 400 and guides 120 show "Reuniones", "Programación", "Depuración". |

## New findings

| ID | Class | PDF and page | Exact text or defect |
| --- | --- | --- | --- |
| N1 | high | Guides 235 | The block "La hoja de trabajo." prints the seven worksheet questions in English: "Where is the program? / Where is the state? / What repeats? / What advances the next step? / What makes a decision? / What commits effects? / What evidence proves the claim?". The prose around it is Spanish, and the book asks the student to fill the sheet. The same questions in Spanish are in the guide text ("¿qué hace de bucle, de estado, de ..."). |
| N2 | medium | Guides 30 | In the C# guide, a block that says "En un proyecto de consola imprimió:" shows English summary lines: "declared q: (no effect lines)", "q.Sum(): effect 1, effect 2, effect 3", "q.Sum() then q.ToList(): effect 1..3, then effect 1..3 again", "q.ToList() once, then Sum on the list: effect 1..3 once". The words "then", "once", "again" read as prose, not as program output. |
| N3 | medium | Book 20, 60, 150, 309, 315; guides 95 | The word "callout" is English in headings and prose with no Spanish word: "Que los callouts de regex pueden servir como un conjunto diminuto de instrucciones." (book 60 and 150); "salida de cada callout" (book 20); "Callout" as table column (guides 95). Book 100 glosses it once: "llamadas a código (callouts)". A Spanish term (for example "llamada a código") would be one form. |
| N4 | medium | Book 20; guides 193 | "thunks" in English without a gloss: "Thunks: qué partes de una lista se han demandado" (book 20), "Crear thunks" (guides 193 diagram). |
| N5 | medium | Book 246, 324; guides 224 | "es conocimiento aprovechado por accidente". The label of the book is "aprovechado por accidente"; the word "conocimiento" before it reads odd ("knowledge exploited by accident"). |
| N6 | medium | Book 384, 385, 389; guides 23 | Placeholders in English inside commands: `sandbox/container/run-image.sh <your-folder> > out.txt`, `run.ps1 <your copy> -RunArgs strict.xaml`, `src/<entry>` (the book says "entrada" in prose). |
| N7 | low | Guides 96; book 127 | A raw backtick in print: a table cell that starts with "`(?(b)..." (guides 96) and a code comment "// `n` sigue vivo" (book 127). |
| N8 | low | Course 5 | In the numbered list of "1.4 Cómo funciona cada semana", item 4 "Demuestra." has a different indent from items 1 to 3. |
| N9 | low | Guides 23, 30 | Decision D11 asks that the first place with English output says "Esta entrada imprime las categorías en inglés." In the C# guide the first place (page 23) uses another sentence, and the decided one comes on page 30 ("Estas entradas imprimen ..."). |
| N10 | low | Book 20 | The table column "Lección" shows file-style names as link text: "haskell", "javascript", "csharp-linq-xaml", "regex", "m4". The index and contents use the Spanish lesson titles. |
| N11 | low | Book 380 | Code line "{ /* Intentionally empty. */ }" is an English comment inside a quoted code change. It may be program text; the owner should confirm. |

## Impression of each PDF

Book: it reads as a Spanish book now. The title page, credit, acronym and humor headings are in order, the card names are Spanish in all localized listings, and the APL quad is a real glyph. The English that remains is a set of tool terms ("callouts", "thunks") and a few English placeholders in commands. I would give "callout" one Spanish term first.

Study guides: the structure is clear, the trace tables are easy to read, and the frozen C# family is explained in plain words. The worksheet block on page 235 is the one place where a student meets a whole English list in Spanish prose, and one block of English experiment output on page 30 reads as prose. I would translate the worksheet first.

Course document: it is short, consistent and fully Spanish. The week table, the tables and the rubric show every column, the credit is on the title page, and the name "Programa del curso" is used everywhere. Only a diagram frame line and one list indent are untidy.
