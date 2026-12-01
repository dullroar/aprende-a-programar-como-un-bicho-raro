# Record of step b02-page-check (second check)

Date: 2026-12-01. Branch: plan/bow-es. The reader fixed nothing.
Page numbers are PDF page numbers (they equal the printed numbers).

result: pass

Reason: no high finding. F1, F4, F5, F6, F7 are fixed. The four figures of F2 have no line of another element through a label. Each of the four still shows the edge of its own label faintly behind the label (the diagram tool does this in the English book too; class low). Seven low findings and three medium-to-low taste points are listed below.

## Pages looked at

Images came from a scratch folder outside the repository.

- Book (420 pages), as images: 3, 11, 12, 44, 53, 56, 72, 78, 84, 92, 98, 105, 126, 133, 134, 140, 150, 188, 217, 232, 244, 252, 266, 272, 288, 299, 306, 315, 320, 328, 336, 343, 347, 349. Crops at 200 dpi: 53, 56, 140, 349. Text only (fresh sample, Part E): 30, 66, 109, 160, 213, 255, 300, 378.
- Guides (245 pages), as images: 26, 41, 55, 78, 94, 96, 119, 130, 163, 185, 192, 193, 227, 237. Text only (Part E): 20, 60, 100, 140, 200, 235.
- Course document (12 pages): 4, 5 (at 160 dpi), 12 as images; links of all pages by program; text layer in full.
- Text layers of all three PDFs, searched with the patterns of the step. Bookmarks and links read with the PDF library.

## Part A: findings of the first check

| Finding | Verdict | Page and what I see now |
| --- | --- | --- |
| F1 stray backtick | fixed | Guides p. 96, last row of the table: "(?(b)...\|(?!))" prints as code with no stray mark. Backtick count in the guides text layer: 0. |
| F2 course 16-week figure | fixed | Course p. 4: frame title is "Semana", the start arrow enters right of the title, "sem. 7 a 10" is on one line, the loop label has three short lines. Only the edge of its own label shows behind the text (low). |
| F2b book Markov figure | left, as decided (low) | Book p. 56, figure 5: the arrow of each label runs faintly behind "la regla 1 va primero", "regla 2", "regla 3: terminal". Own edge, same tool as English. Not a line of another element. |
| F2c book scope figure | fixed | Book p. 126, figure 22: "x: primero aquí" is inside the inner frame. No frame line crosses it. |
| F2d book find-posix figure | fixed | Book p. 266, figure 56: "-o" is no longer alone; the node reads "find visita un directorio: con -o, su nombre y su ruta eligen una rama". The edge labels "sí: ..." and "no: ..." keep their own edge faintly behind them (low). |
| F3 list item 4 | not a defect | Course p. 5 at 160 dpi: the four markers are right-aligned at the same x and the four texts start at the same x. "4." looks nearer to the left only because "1." to "3." are drawn the same way. No visible shift. |
| F4 "ticks" | fixed | Book pp. 381 and 382 say "46 tics" and "65 tics". Only `--ticks` (code) remains. |
| F5 recurring question | fixed | Book p. 15 and every lesson heading: "¿En qué circunstancias esta idea terrible se volvería razonable?" (23 headings and the introduction). "esta terrible idea" occurs 0 times. |
| F6 "escuchador" | fixed | 0 in the book, 0 in the guides, 0 in the course document. See Part C. |
| F7 exercise titles | fixed | All 29 titles of chapter 28 equal chapter 29 and the contents (see Part D). "error por uno" and "modifica el literal" are used in both. Two small differences remain, see finding L1. |
| F8 "ansioso" | fixed | 0 "ansios" in all three. "evaluación inmediata" with "(eager)" in italics at book p. 78 (chapter 4) and p. 376 (exercise). |
| F9 "Programa del curso" | fixed | Course p. 12: "Este programa del curso es un plan." |
| F10 "raro!." | fixed | Book p. 18: "Tres objetivos sostienen todo en ¡Aprende a programar como un bicho raro! Cada uno". |
| F11 English log lines | fixed | Guides: the sentence before the log says "El registro está en inglés porque así lo escribió ese script:". |
| F12 straight quotes | left, as decided | Straight quotes remain in prose in all three PDFs. |
| F13 second README line | left, as decided | README line 10 keeps the Spanish credit sentence. |
| F14 "Se usa en" | fixed | Course p. 12: header "Dónde", one line. |
| F15 sparse page | left, as decided | Book p. 11 still ends a quarter page early, before "Qué hace el reto" continues. |
| F16 narrow note box | left, as decided | Guides p. 55 and book p. 328: the note box is still as wide as one actor box. Readable. |

## Part B: diagrams

I looked at 48 figures at 100 dpi or more, plus 4 crops at 200 dpi. Rule that I used: a dark line of ANOTHER element through a label is high; the edge of the label's own edge behind a white box is low; a word, number or code token alone on a line is low.

### The four figures of F2

| Figure | What it looks like now | Would a reader call it flawed? |
| --- | --- | --- |
| Course p. 4, 16 weeks | Clean. Frame title "Semana" clear of the arrow. Five nodes with "sem. N a M". Loop label in three lines, its own edge faint behind it. "No, segunda pasada" has its own edge faint behind "g". | No |
| Book p. 56, Markov (figure 5) | Three edge labels each sit on their own arrow, with the arrow faint behind the white label. The rules frame is clean. | No (low: a careful reader sees the faint line) |
| Book p. 126, scope (figure 22) | Labels inside their frames. "y: busca afuera" has its own edge behind it. Frame lines are clear. | No |
| Book p. 266, find-posix (figure 56) | Node text in two lines, no "-o" alone. Edge labels on their own edges. Loop line and frames clear. | No |

### Figures that the polish step changed

| Figure | Page | Result |
| --- | --- | --- |
| Invariant (figure 2) | book 44, guides 185 | clean; dotted arrow no longer crosses the title |
| Register and counter machine (figure 4) | book 53 | clean at 200 dpi for the register machine ("ADD R1, R2 a R1" on its own edge); "no: bucle" sits between two edges and its right edge is 3 px from the downward edge (low) |
| Coroutines (figure 9) | book 72 | clean; "devuelve control a A" on one line. Message text crosses light lifelines (low) |
| Scope (figure 22) | book 126 | clean |
| Array programming (figure 16) | book 92 | clean; edge labels on own edges |
| Table trigger (figure 25) | book 134 | clean; "sí: el disparador inserta la siguiente fila" has its own edge through "disparador" (low) |
| Shared task (figure 1) | book 12 | clean |
| LINQ deferred frame (figures 44, 33) | book 232, guides 192/193 | clean; frame title "Diferida", arrows on both sides of the title; "demanda" on own dotted edge |
| COBOL (figure 49, guides figure 5) | book 244, guides 41 | clean; "OVER-FORTY? WS-TOTAL: 41 a 99" on one line |
| Ex (figure 52, guides figure 29) | book 252, guides 163 | clean; "@a: total no pasa de 40" on its own edge |
| sed (figure 67, guides figure 16) | book 315, guides 94 | clean; "descriptor 3" no longer alone |
| find-posix (figure 56) | book 266 | see above |
| Haskell guide, lazy list (guides figure 8) | guides 55 | readable; see finding L2 |

### Other figures looked at

Book: figure 11 (p. 78), 13 (p. 84), 17 (p. 98), 18 (p. 105), 27 (p. 140), 31 (p. 150), 34 (p. 188), 38 (p. 217), 40 (p. 229), 47 (p. 236), 53 (p. 260), 57 (p. 272), 61 (p. 288), 64 (p. 299), 65 (p. 306), 70 (p. 320), 72 (p. 328), 74 (p. 336), 76 (p. 337), 78 (p. 347), 79 (p. 349), figure 6 (p. 54).
Guides: figures 1, 8, 12, 16, 21, 22, 24 (text), 29, 32, 33, 35, 36.

| Kind | Result |
| --- | --- |
| Flowcharts (about 30) | No label crossed by a line of another element. No label cut by its box. Own-edge labels show the edge faintly (low, English too). |
| Sequence diagrams (8) | Labels readable. Light grey lifelines pass behind wide messages (low). Notes are narrow and tall but not cut. |
| State and tree diagrams (4) | Clean. |

## Part C: "oyente" and "evaluación inmediata"

| Search | Book | Guides | Course |
| --- | --- | --- | --- |
| "escuchador" | 0 | 0 | 0 |
| "ansios" | 0 | 0 | 0 |
| "oyente" (any form, lines) | 115 | 37 | 0 |
| "evaluación inmediata" | 15 | 12 | 0 |
| "(listener)" in italics | 7 pages: 12, 177, 185, 202, 258, 282, 343 (352 has "(listeners)") | 6 pages: 114, 180, 211, 226, 238 and the glossary | 0 |
| "(eager)" in italics | 2: pp. 78, 376 | 0 | 0 |

- I read 26 sentences with "oyente" (13 from the book, 13 from the guides, chosen at random). Gender and number agree in all: "un oyente de eventos", "los oyentes de eventos", "el oyente de eventos". The sentences read naturally. "oyente de eventos" is long but clear; "oyente" alone is used where the context is clear.
- The gloss appears once for each chapter, lesson and guide where it is given. It is never doubled in one place.
- Gap: in chapter 9 the first use is on p. 173 ("diez oyentes de eventos sobre un mismo EventEmitter") with no gloss; the gloss is in the table on p. 177 (finding L3). Chapters 2, 3, 4, 6, 7 and 8 use the term only in table cells with no gloss; the polish record says so and it is accepted.

## Part D: regression after the rebuild

| Check | Result |
| --- | --- |
| Contents and bookmarks of the book | pass: introduction (no number), map, Parte I, map, chapters 1 to 10, Parte II, map, 11 to 25, Parte III, map, 26 and 27, Parte IV, 28 and 29, Índice. Part names as in D2. |
| Pointer paragraph "Prefer to read in English?" | pass: once in each PDF (book p. 3, guides p. 3, course p. 2). Bold lead-in, italic linked title, no raw marks. Links: book `.../blob/HEAD/learn-programming-the-weird-way.pdf`, guides `.../learn-programming-the-weird-way-study-guides.pdf`, course `.../curriculum.pdf`. README line 6 links the English README. No "¿Prefieres leer en español?". |
| Credit | pass: English title in italics, "(v6)", once in each PDF. |
| Rubric | pass: course p. 12 has seven dimensions, five marked B, 2 points each, 10 points. The text says the same. |
| 10 chapter references | pass: the 10 links "Cap. 1" to "Cap. 10" in the course document go to the file with the same number (1, 2, 3, 6, 4, 10, 7, 8, 5; chapter 9 is named by its sections). The guides table "Capítulos del libro" is as in the first check (8 rows right). |
| Exercise titles, chapter 28 against chapter 29 | pass for 30 of 32 (A1, B1 to B22, C1 to C3, E2, F, F2, G, by program, with the "(verificado)" tags removed). Two differ, see L1. |
| Text searches | pass: "How each program", "Regular expressions", "Each picture", "Chapter", "Lesson", "plan-de-estudios", "v4", "v5", "TODO": 0 in all three. "Meetings": book 1 (code of a frozen family), guides 10 (traces of frozen families, each with its note), course 0. "Intentionally empty": 2 in the book, a quote of source code (as decided). |
| Raw Markdown or HTML | pass: raw `**` 1 in the book (`**/*.xaml`, code). No HTML tags. Backtick in the book: 1 (inside code). 0 elsewhere. |
| English prose | pass: the lines with English words are program output, a code comment, the cited line "the clock ran out", or the pointer paragraphs. |

## Part E: fresh reading sample

Book pp. 30, 66, 109, 160, 213, 255, 300, 378 and guides pp. 20, 60, 100, 140, 200, 235 (text), with the figures of the other parts. The Spanish is fluent and consistent: "costos", "computadora", "entorno aislado", "retroceso", "estado de salida", "tarjeta". Humor holds ("Contempla el engendro", "¿Cómo demonios funciona eso?"). No agreement error found. Points that a native reader may raise are in the findings and in "Left for the native reader".

## Findings

| # | PDF | Page | Exact text | Severity | Suggested correction |
| --- | --- | ---: | --- | --- | --- |
| L1 | Book | 371, 393 (contents 28.5, 28.6, 29.27, 29.28) | "D. Adapta el reto" in chapter 28 and "D. Adaptación del reto" in chapter 29; "E1. Ejecuta y lee la evidencia" in chapter 28 and "E1. Ejecuta y lee la evidencia (Windows Sandbox)" in chapter 29 | low | Use one title for D. The "(Windows Sandbox)" gloss is the same in the English book (kept by the polish step). |
| L2 | Guides | 55 | Sequence diagram of the Haskell lazy list: loop label "[mientras el total acumulado sea 40 o / menos]" leaves "menos]" alone on a line. The note box "se devuelve y se conserva la primera tarjeta..." is tall and narrow (ten short lines). | low | Shorten to "[mientras el total sea 40 o menos]". |
| L3 | Book | 173 | First use of "oyentes de eventos" in chapter 9 has no "(listener)"; the gloss is 4 pages later, in a table (p. 177). | low | Put "(*listener*)" at the first use in the text, or accept. |
| L4 | Book | 337, 347 | Figure 76: node "petición de la tarjeta 4: nunca se / hace" ends with "hace" alone. Figure 78: note ends "(no en / .NET)" with ".NET)" alone on its line, in a tall narrow box. | low | "no se hace" is fine to leave; shorten the note to "poda reintentos; no en .NET". |
| L5 | Book | 328 | Figure 72 (tar-gnu): the last word of "Una sentencia SQL y una fila de traza" touches the light dotted right border of the loop frame. The loop label "[Cada miembro, en el orden del archivo]" has four short lines. | low | Shorten the message or the loop label. |
| L6 | Book | 140 | Figure 27: the horizontal edge runs through "valor de retorno" and "efecto secundario" and looks like a strike-through. Own edge, grey; same tool as English. | low | Leave. |
| L7 | Book | 53 | Figure 4: "no: bucle" has its right end 3 px from the downward edge of the counter machine. | low | Leave, or write "no: repite". |
| L8 | Book | 53, 72, 188, 119 (guides) | Wide message texts of sequence diagrams pass over light grey lifelines. | low | Leave; the tool does this in English. |
| L9 | Book | 255 | "Existen cinco métodos. Se ejecutan tres o cuatro de ellos." while the output says "5 OR methods and 3 ran". | low | Check against the English text; if the English says the same, leave. |
| L10 | Guides | 20 | Table cell "Tcl documentado. Aquí no entraña riesgo solo porque la tabla es privada." The first sentence is a fragment. | low | "Está documentado en Tcl." |

No high finding. No medium finding that needs a rebuild before the owner sends the files.

## Left for the native reader

- "entrada de datos" for "input" is used very often ("procesador de entrada de datos", "lenguaje de entrada de datos", "Máquina rara"). A native programmer may say "entrada" alone.
- "oyente de eventos" for "event listener". Many Spanish developers say "manejador de eventos" or "listener". The first use of each chapter keeps "(listener)".
- "retrollamada (callback)", "callouts (llamadas de salida)", "arreglo", "sortea", "tiradas", "hilo", "corte", "engendro": taste.
- Straight quotes in prose (F12) and the second Spanish line of the README (F13), left as decided.
- "Contempla el engendro", "¿Cómo demonios funciona eso?", "Mentira, claro.": does the tone suit a Spanish reader?
- The frozen families still print English category names in Spanish tables ("Meetings (Reuniones)"). Decided by D11 of plan v4-es-2.
- Edge labels that sit on their own edge (faint line behind the white label) in about 20 flowcharts. It is the tool; the English book has it.
