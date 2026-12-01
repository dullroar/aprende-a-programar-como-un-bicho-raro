# Record of step b02-pdf-check (fourth check)

Date: 2026-12-01. The three PDFs in the repository root were read after the build of step c24. The SHA-256 of the three files equal the hashes in `records/c24-last-findings.md`.
Images were made with `pdftoppm -r 60 -png` (70 to 130 for a few pages and crops) into a scratch folder outside the repository. Text was made with `pdftotext -layout` in the same folder. This step changed nothing in the PDFs or in the sources.

result: pass

Reason: none of the 15 items of step c24 is `not fixed` (12 are `fixed`, 1 is `partly`, 2 are `not changed, as decided`). No high finding. Every text search of the step passes. The checklist of the step has no defect: title, subtitle, credit, acronym, contents, no English heading or label, no text outside the page, no cut table column, readable diagram labels. What remains is medium and low and is listed under "Left for the native reader".

## Pages looked at

| PDF | Pages | Total pages |
| --- | --- | --- |
| Book | Images: 1 (title), 2 (copyright and credit, also a 110 dpi crop), 3 (contents), 55 (diagram), 125 (diagram), 202 (APL, first page of a lesson), 233 (diagram, Python), 243 (diagram, COBOL), 253 (text), 264 (diagram and long text, find), 305 (diagram, Make), 309 (frozen family PCRE2 with its note), 314 (sequence diagram), 316 (flow diagram), 346 (diagram and wide table), 360 (wide table); 346 and 202 also as crops. Text: 2 to 10 (contents), 13, 14, 19 (wide table), 23, 24, 35, 37, 46, 83, 100, 115, 191, 212, 218, 220, 222, 254, 258, 267, 292, 300, 308 to 311, 315, 321, 329 to 331, 343 to 346, 370, 373, 378, 379, 382, 386 to 394, 396 to 404 | 416 |
| Study guides | Images: 1, 2, 12, 13 (text), 29 (diagram), 90, 92 (sequence diagram), 128, 151 (diagram), 202 (table), 220. Text: 3 to 8 (contents), 12, 13, 17, 20, 23, 24, 30, 36, 46, 49, 58, 59, 73, 75, 88, 90, 95, 96, 101, 102, 114, 115, 120, 125, 131 to 136, 152, 164, 178, 189, 191, 195, 196, 209, 211, 213, 215, 222, 225, 231, 234, 244, 245 | 245 |
| Course document | All 12 pages as images (1 to 12) | 12 |

Body pages that the third check did not list: book 55, 125, 202, 233, 243, 264, 305, 346 (8); guides 29, 90, 128, 151, 202, 220 (6 as images) and guides 17, 46, 58, 164, 178, 211 (text). The sample includes diagrams (book 55, 125, 233, 243, 264, 305, 346; guides 29, 151), a wide table (book 360, guides 202), a long listing (book 212, 394 and guides 90 in text; book 309 for a long pattern), a frozen family with its note (book 309), an APL page (book 202, 346) and a first page of a lesson (book 202).

## Part A: the 15 items of step c24

| Item | Verdict | Page and text now |
| --- | --- | --- |
| 1 W1, raw marks in diagrams | fixed | Book 314: participant "Función de callout", caption "Figura 68. regex-pcre2: el motor llama de vuelta a C en cada callout". Book 316: "Callout de inicialización: sqlite3", "Callout de compuerta: sqlite3", caption of "Figura 69". Guides 92: same participant and "Figura 14". Image check: no asterisk. Text search `\*[Cc]allout`: 0 hits in all three PDFs. Remaining `*sql*`, `*week*` (book 254, 258; guides 131, 134) are Lisp names and are correct. |
| 2 W2 and CR-24, titles in cross-references | fixed, with two small leftovers (X1) | "comparado" has 0 hits. Guides 8 and 234: "Guía de estudio de diseño comparativo de máquinas". Guides 13, 20, 73, 186, 195, 223: "Diseño comparativo de máquinas". Guides 234, 244, 245: "Casos de estudio comparativos", "Por patrón de solución". The 0 hits for "Casos de estudio comparados" and "Patrones de solución" agree. I checked 24 references against the book contents (book 3 to 10): "Máquinas de pila" (5.6), "La pila como estructura de datos" (9.3), "Ejecución diferida" (7.5), "El contador de programa" (6.3), "La jerarquía de Chomsky" (8.1), "Retroceso" (10.6), "El corte" (10.7), "Algoritmos de Markov" (5.9), "Reescritura de términos y de cadenas de texto" (8.4), "Automatización de la compilación" (8.9), "Ejecución de código arbitrario" (4.2), "Lenguajes específicos de dominio" (8.7), "Evaluación de cortocircuito" (7.4), "Los lenguajes formales como sustratos de cómputo" (ch. 8), "Fugas de abstracción y dependencia de la implementación" (ch. 11), "Evaluación y demanda" (ch. 7), "Efectos, errores y confirmación" (ch. 10), "¿Qué cuenta como máquina?" (ch. 5), "Flujo de control y continuaciones" (ch. 6), "Estado más allá de las variables" (ch. 9), "GNU Make y CMake" (ch. 26), "Cómo leer un programa adversarial" (guides 20), "Eventos, retrollamadas y flujo de control reactivo" (guides 114), "Lectura de programas adversariales" (guide title). All exist. Two do not: guides 73 "Guías de concepto. Cómo leer programas adversariales" (no such title), and guides 88 and 101 "Expresiones regulares: cinco motores" (the book title ends ", cinco personalidades"). |
| 3 CR-16 | fixed | Book 360 (image): "un solo bucle for o iterador; Go necesita funciones auxiliares" and "el operador or detiene la cadena de métodos; una sola sentencia no es la regla". |
| 4 CR-19 | fixed | Book 321: "Un archivo tar es una secuencia: una cabecera, los bytes del archivo miembro, la siguiente cabecera y así sucesivamente." |
| 5 CR-34 and CR-53 | fixed | Book 267 "no hay ni una sola palabra variable en el archivo"; book 402 "elimina las declaraciones variable" (printed "elimina las" then the word in code marks; search `las variable ` gives 0); book 300 "Las lecturas de /proc tienen la etiqueta permitido por la implementación en Linux"; book 331 "tienen la etiqueta garantizado". Searches `son permitido`, `es garantizado`: 0 hits. |
| 6 CR-36 | fixed | Book 378 and 379: "Lección: ed y Ex." Search `ed and Ex`: 0 hits. |
| 7 W3 | fixed | Book 100: "los callouts de código (llamadas de salida)". Search `llamadas a código`: 0 hits. The gloss is "(llamada de salida)" or "(llamadas de salida)" in book 23, 59, 60, 100, 115 and guides 88, 180, 199, 209, 225. |
| 8 W4 | fixed | Book 212: "t > 40 { exit }   # la regla de parada". Book 394: "grep -E 'tot:#{41}' trace.txt | tail -1   # el estado final: 41+ marcas de conteo". The English "# the stop rule" and "# the final state" are gone. The remaining "is the stop rule" (book 253, 394; guides 132) is the printed output line of `lisp-weird` ("PUNCH had 5 OR methods ... is the stop rule"), program output, allowed. |
| 9 W5 | fixed | Book 314 and guides 92: "book: obtiene las horas y escribe el registro". Book 316: "Llamada de book: sqlite3 sortea las horas, inserta la fila y imprime". Same name as `(?C"book")` in book 309. |
| 10 W7 | fixed | Book 329: "un comando unknown global que controla cualquiera que pueda escribir en la tabla". Search `unknown global` as in the old sentence: the word "comando" now comes before it. |
| 11 CR-05, chapter numbers | fixed | Guides 12 and 13, table "Capítulos del libro": Lectura de programas adversariales 4; Estado y control 5, 6, 9; Evaluación, demanda y pereza 7; Lenguajes formales 8; Efectos, errores y confirmación 10; Portabilidad, abstracción y costo 11; Eventos, retrollamadas 13; Diseño comparativo "12, patrones". Book contents (book 3 to 5): 4 Cómo leer un programa adversarial, 5 ¿Qué cuenta como máquina?, 6 Flujo de control y continuaciones, 7 Evaluación y demanda, 8 Los lenguajes formales como sustratos de cómputo, 9 Estado más allá de las variables, 10 Efectos, errores y confirmación, 11 Fugas de abstracción y dependencia de la implementación, 12 Casos de estudio comparativos, 13 Eventos, retrollamadas y flujo de control reactivo, 30 Por patrón de solución. All agree. The course document (pages 7 and 8: "Cap. 4", "Cap. 5", "Cap. 9", "Cap. 7", "Cap. 13", "Cap. 10", "Cap. 11", "Cap. 8", "Cap. 12") also agrees. |
| 12 N4 | not changed, as decided | Diagram labels "Crear thunks (diferidos)" stay (book 77, guides 193). |
| 13 Low findings N7 to N11 | partly | N7 not fixed: guides 96 prints a raw backtick in a table cell ("`(?(b)..."). N8 not fixed: course 5, item 4 of the list has another indent. N9 not changed: guides 23 uses "Este programa congelado imprime los nombres entre paréntesis, en inglés" and the decided sentence is on guides 90, 95 and 96. N10 not changed: book 19, column "Lección", prints "lisp", "editores", "forth", "find", "make-cmake". N11 not changed: book 218 "{ /* Intentionally empty. */ }". The record gives a reason for each. All are low. |
| 14 CR-01 | not changed, as decided | Course 12: "La bitácora de predicciones usa las cuatro dimensiones marcadas con B, de hasta 2 puntos cada una, así que una entrada vale hasta 8 puntos." The table above marks five rows with B (B, F; B, F, P; B, F, P; B, F; B, F, P). `translation/source-issues.md` line 50 has SI-040, and it now says that the Spanish edition prints the same conflict and that the owner decides. |
| 15 Rebuild | fixed | The SHA-256 of the six files in the root equal those in `records/c24-last-findings.md` (checked for the three PDFs). The PDFs open, have 416, 245 and 12 pages. |

Count: fixed 12 (items 1 to 11 and 15); partly 1 (item 13); not changed, as decided 2 (items 12 and 14); not fixed 0.

## Part B: the checks of the step

| Check | Result |
| --- | --- |
| Title and subtitle are the decided ones | Pass. Book 1: "¡Aprende a programar como un bicho raro! v5", "Programas que no deberías escribir." and "Características de los lenguajes que sí deberías entender." Guides 1: "Guías de estudio", "Trazas, predicciones y evidencia para lectores avanzados. Complemento de ... v5." Course 1: "Programa del curso", "Un curso de 16 semanas de informática con lenguajes raros." |
| Credit to the English book | Pass. Present once on each copyright page: book 2, guides 2, course 1 (bottom of the title page, small gray text): "Edición en español de Learn Programming the Weird Way! (v5), de Jim Lehmer y Ken Astl. Traducción y adaptación hechas con modelos de lenguaje. El texto vinculante de la licencia es el archivo LICENSE, en inglés." Formatted as a gray paragraph, `LICENSE` in code style. The words "y revisadas por personas" are not printed, as planned for step z01. The English title is not in italics (see X6). |
| Acronym and house word | Pass. Course 3: "BICHO significa Bicho raro, Impulso, Camino indirecto, Huellas y Octetos. La B es recursiva. Es la de Bicho raro." Course 4 diagram: "B: Bicho raro", "I: Impulso", "C: Camino indirecto", "H: Huellas", "O: Octetos". Searches `Hallazgos` and `Interpreta,` in the book: 0 hits. |
| Contents | Pass. Book 3 to 10, guides 3 to 8 and course 2 use one form: "Para qué sirve esta guía", "Antes de empezar", "El reto compartido", "La máquina que hay que identificar", "Traza una ejecución", "Compara los diseños ordinarios y los raros", "Qué demuestran los ejercicios", "Modos de fallo, costos y límites", "Conexiones a lo largo del repositorio", "Autoevaluación", "Lecturas adicionales". |
| No English heading or label | Pass. No English heading in the three contents. Titles of cited works ("Trojan Source", "Hughes, Why Functional Programming Matters", "Gray, The Transaction Concept") are allowed. |
| No text outside the page | Pass on every page looked at. |
| No table column cut | Pass. Book 19, 346, 360; guides 12, 13, 128, 202, 220; course 6 to 12. |
| Diagram labels readable | Pass. Book 55, 125, 233, 243, 264, 305, 314, 316, 346; guides 29, 92, 151; course 4. In some diagrams an arrow line runs through a label (book 55, 125, 264; course 4); the words stay readable (X3). |
| Frozen family with its note | Pass. Book 309: the PCRE2 pattern with `Meetings|Coding|Debugging|Learning` and the line "Esta entrada imprime las categorías en inglés." Guides 90, 95, 96 have the note. Guides 23, 24, 36 name the English output in prose. No Spanish card name in the code or the output of a frozen family. |
| APL page | Pass. Book 202 and 346: the APL glyphs (the quad `⎕` is a printed box, which is the real APL symbol) are present. |
| Wide table, long listing, first page of a lesson, trace table, week table, rubric | Seen: book 360, 212, 202; guides 202, 90; course 7 and 12. |

## Part C: text searches

| Search | Result |
| --- | --- |
| `Meetings` | Book 1 page (309, frozen family with the note). Guides 9 pages (23, 24, 30, 36, 90, 95, 96, 102 and the C# gloss): all frozen-family places or glosses. Course 0. |
| `How each program`, `Regular expressions`, `Each picture` | 0 hits in all three PDFs. |
| `Learn Programming the Weird Way` | 1 in each PDF (the credit). |
| `plan-de-estudios`, `Plan de estudios` | 0 hits in all three PDFs. |
| Raw `*word*`, `**`, backticks | Book: `*sql*`, `*week*` (Lisp), `(*COMMIT)`, `(*FAIL)` (regex), `Remove="**/*.xaml"` and the m4 quote characters: all correct. Guides: the same Lisp and regex names, and one stray backtick, guides 96, table cell "`(?(b)..." (N7, low). Course: 0. No `*callout*`. |
| English runs ( the , is , and , of the , line-start What/Where/How) | No English sentence in prose in the three PDFs. Hits are code, output or quotes: "is the stop rule" and "PUNCH had 5 OR methods and 3 ran" (output of `lisp-weird`, book 253, 373, 394, guides 132, 133); "the clock ran out" (book 378, 399, guides 178, 211, 213); "handle is closed" (book 275, 370, 390, guides 58, 59, 195, 196, 211, 213); "main is done" (book 382, 401; guides 231); "error: 'NEXT-CARD' is not an alterable paragraph" (compiler message; book 390, guides 46); "FAIL: the body must be empty" (book 400); "PASS xaml (still running with a window...)" and "one run persisted exactly 40.0h across 5 fixed rows" (book 404, check output); "-- (c) q.Sum() and q.ToList()" (book 392, code); "building the pipeline: nothing asked yet" (guides 120, log); "(...show the result..., false)" (guides 115, code); "after step 1 (categories are addresses):" (guides 164, see X5); the quote from CONTRIBUTING.md (book 386, see X4); and `and`, `or`, `is` as language words (book 83, 220, 254, 255, 267; guides 135, 198). Course: only the title of a cited work on page 6. |

## New findings

| ID | Class | PDF and page | Exact text or defect |
| --- | --- | --- | --- |
| X1 | medium | Guides 73, 88, 101; also 36, 114, 125, 189, 191 | Three cross-reference titles do not match a printed title. Guides 73: "Guías de concepto. Cómo leer programas adversariales y Diseño comparativo de máquinas": the book chapter is "Cómo leer un programa adversarial" and the guide is "Lectura de programas adversariales". Guides 88 and 101: "La página del lenguaje es Expresiones regulares: cinco motores": the book title is "Expresiones regulares: cinco motores, cinco personalidades". The title "Eventos, retrollamadas y control reactivo" (guide) is used in guides 36, 125, 189 and 191 without saying whether it is the guide or the book chapter "Eventos, retrollamadas y flujo de control reactivo" (guides 114 uses the book form). A check (E17) exists, but it only tests link text that is close to a title. |
| X2 | low | Guides 96 | Raw backtick in a table cell: "`(?(b)..." (N7 of the earlier checks). |
| X3 | low | Course 4; book 55, 125, 264 | An arrow or frame line runs through a label ("Cada semana: identifica, traza, predice, ejecuta, demuestra"; "la regla 1 va primero"; "x: aparece primero aquí"; "sí: hora, cuenta regresiva o los dados de la siguiente tarjeta"). Readable. |
| X4 | low | Book 386 | English quote in Spanish prose: La afirmación que debes probar es la de CONTRIBUTING.md: "no invisible or direction-changing Unicode characters. APL glyphs and other visible Unicode are fine." The file is English, so the quote may stay; a native reader may want a Spanish gloss. |
| X5 | low | Guides 164 | Labels printed by a working copy of `ed-weird`: "after step 1 (categories are addresses):" and "after step 2 (hours as rewrite rules):". Output of a copy that the guide describes; allowed. |
| X6 | low | Book 2, guides 2, course 1 | The credit prints "Learn Programming the Weird Way!" in plain type. Decision D6 wrote it with asterisks (italics). The title of a work is usually in italics. |
| X7 | low | Book 19; book 218; guides 23 | Left over from the second check (N9, N10, N11): file-style names in the column "Lección"; the English comment "Intentionally empty." in a quoted code change; two wordings of the note about English categories. |
| X8 | low | Course 12 | "Este documento es un plan." The document is now "Programa del curso"; "plan" in the sentence is a plain word but it reads like the old name. |
| X9 | low | Guides 49, 64, 75, 88, 103, 114, 127, 137, 147, 171 | Two openers for the same sentence: "La página del lenguaje es ..." (guides 49, 88, 114) and "La página del libro es ..." (guides 64, 75, 103, 127, 137, 147, 171). |

There is no new high finding. Older low findings that stay as they were in the third check (CR-45 "ansioso (eager)", CR-51 "(por qué span )", "escuchador", "ticks" and "tics", "tiradas", the double parenthesis "(en inglés))" in course 6) are not checked again here.

## Left for the native reader

Medium:
- X1: cross-reference titles that do not match a printed title (guides 73, 88, 101) and the guide title against the chapter title for "Eventos, retrollamadas ... control reactivo".
- CR-01 and SI-040 (course 12): the rubric says four dimensions and 8 points, and the table marks five rows with B. A student who adds the rubric gets 10. The owner decides which is right. It is a fact of the English book.

Low:
- X2 stray backtick in guides 96; X3 lines through diagram labels; X4 English quote in book 386; X5 English labels in a working-copy output (guides 164); X6 title of the English book not in italics; X7 file-style names in the column "Lección", "Intentionally empty." and the two wordings of the note; X8 "Este documento es un plan"; X9 "página del lenguaje" and "página del libro".
- Course 5: item 4 of the list has another indent (N8).
- Taste and wording: "escuchador", "ticks" and "tics", "tiradas", "ansioso (eager)", "operador inmediato", "(por qué span )", the double parenthesis in course 6, "Thunks (cómputos diferidos)" against the label "Crear thunks (diferidos)".
- Words for the discipline, `DEMO ONLY` gloss and the credit ("y revisadas por personas" is added after the read).

## Impression of each PDF

Book: it reads as a Spanish book from the title page on. The title, subtitle and credit are right and appear once, the contents use one form for each recurring heading, and the diagrams, tables and listings I looked at are Spanish, readable and complete. The PCRE2 entry is shown with its English pattern and the note. The diagrams of the regex entries no longer print asterisks, the table of book 360 has no English fragment, and the tar and agreement fixes are in print. What remains is polish.

Study guides: the structure is clear, and the table "Capítulos del libro" now agrees with the contents of the book. Titles in cross-references agree with a printed title in all but three places. The frozen families print English only where the program prints it, with the note. The traces are easy to follow.

Course document: short, consistent and Spanish throughout. The credit is on the title page, the name is "Programa del curso", and the chapter numbers in the week table agree with the book. Only the rubric total (SI-040), a frame line through one diagram label and one list indent remain.
