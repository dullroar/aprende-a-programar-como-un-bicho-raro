# Record of step b02-pdf-check (third check)

Date: 2026-12-01. The three PDFs in the repository root were read after the rebuild of step v02.
Images were made with `pdftoppm -r 60 -png` (and -r 70 or 80 for four pages) in a scratch folder outside the repository.
Text was made with `pdftotext -layout` in the same folder. This step changed nothing in the PDFs or in the sources.

result: fail

Reason: no high finding of the earlier reviews is `not fixed` or `partly`, and no new high finding was found. But the checklist of the step is not met. The raw Markdown mark `*callout*` is printed in four diagrams (W1), and two cross-reference titles of the study guides still do not exist in the book (CR-24 `partly`, W2). Two medium findings of the cold read are not closed (CR-16, CR-19).

## Pages looked at

| PDF | Pages | Total pages |
| --- | --- | --- |
| Book | title 1; copyright and credit 2; contents 3 to 10 (text) and 3 (image); body, as images: 19 (wide table), 28 (concept index), 132 (diagram and table), 207 (diagram), 252 (first page of a lesson), 288 (sequence diagram), 314 (sequence diagram), 360 (wide table), 378 (exercise), 405 (code block), 414 (entry index); as text: 11, 16, 22, 23, 25, 36 to 42, 44, 47, 81, 117, 158, 189, 191, 204, 210, 212, 218, 228, 242, 246, 247, 250, 254, 255, 267, 282, 297, 300, 303, 309, 316, 321, 344, 363, 372 to 380, 384 to 387, 389, 393, 394, 399, 402 | 416 |
| Study guides | title 1; copyright and credit 2; contents 3 (image) and 3 to 8 (text); body, as images: 41 (diagram), 73, 92 (sequence diagram), 106 (diagram), 119 (sequence diagram), 185 (diagram), 201 (table), 223, 234 (first page of a guide); as text: 10, 12, 13, 19, 20, 23, 24, 30, 36, 40, 45, 52, 66, 88, 90, 93 to 96, 101, 102, 120, 132, 171, 183, 193, 224, 235, 236, 241, 244, 245 | 245 |
| Course document | all 12 pages: 1, 4, 5 and 12 as images; 2, 3 and 6 to 11 as text | 12 |

Pages of the earlier checks that I did not use again as the main sample: book 20, 43, 60, 100, 150, 199, 203, 230, 260, 300, 309 (text only), 346, 351, 380, 400, 411; guides 24, 36, 60, 95, 120, 160, 193, 200, 235, 244 (text only).

## Part A: the earlier findings

### Second check (N, F)

| ID | Class | Verdict | Where now, and what is printed |
| --- | --- | --- | --- |
| N1 | high | fixed | Guides 235 and 236: the seven worksheet questions are Spanish ("¿Dónde está el programa?" and the rest). No English question left. |
| N2 | medium | fixed | Guides 30: "q declarada: (sin líneas de efecto)", "q.Sum(): efecto 1, efecto 2, efecto 3", "efecto 1..3 una vez". Code names kept. |
| N3 | medium | fixed | "callout" has a gloss at the first use in each guide and chapter: guides 88 "callout (llamada de salida)"; book 23, 59, 60 "callouts (llamadas de salida)". The contents entry (book 8) writes "callouts" with no gloss, as decided for headings. One older gloss differs: book 100 "llamadas a código (callouts)" (see W3). The marks of the italics inside diagrams are a new defect (W1). |
| N4 | medium | fixed | Book 20 and 342 "Thunks (cómputos diferidos)"; book 81 defines "El cálculo pendiente se llama thunk"; guides 52 "Thunk (cómputo diferido)". Diagram labels (book 77, guides 193) say "Crear thunks (diferidos)", not the decided "(cómputos diferidos)". The reason in the record (label size) is accepted. |
| N5 | medium | fixed | The wording "conocimiento aprovechado por accidente" is not in the text layer of the three PDFs. Guides 224: "el comportamiento al listar se aprovecha por accidente". The class label "aprovechado por accidente" stays (book 24, 35, 40; course 3). |
| N6 | medium | fixed | Book 384 `<tu-carpeta>`, 385 `<tu-copia>`, 389 `src/<entrada>`; guides 23 `src/<entrada>`. No `<your` or `<entry` in print. |
| F13 | low | left (reason accepted) | The frame line still crosses a label: course 4 "Cada semana: identifica, traza, predice, ejecuta, demuestra" (the line runs through the words; the words stay readable). The record says the diagram tool must change. |
| F15 | low | fixed | See N5. |
| F16 | low | fixed | See N3 and N4. |

Not re-checked in detail (low, left by decision): N8 (course 5, item 4 of the list has another indent: still there, I saw it), N9 (guides 23 has its own sentence; the decided sentence is on guides 30), N10 (book 19 column "Lección" shows file-style names such as "haskell", "csharp-linq-xaml", "regex": still there), N11 (book 380 comment, for the native reader).

### Cold read, high and medium (CR-01 to CR-24)

| ID | Class | Verdict | Where now, and what is printed |
| --- | --- | --- | --- |
| CR-01 | high | source-issue (not changed, as decided) | Course 12: "La bitácora de predicciones usa las cuatro dimensiones marcadas con B, de hasta 2 puntos cada una, así que una entrada vale hasta 8 puntos." The table above it marks five rows with B (B, F; B, F, P; B, F, P; B, F; B, F, P). SI-040 is in `translation/source-issues.md`. The decision is accepted, but a student who adds the rubric gets a wrong total in this edition. |
| CR-02 | high | fixed | Guides 90: "En PCRE2, la misma forma con callouts: (?:(?C"gate")(Meetings\|Coding\|Debugging\|Learning)(?C"book"))* (L24-26). Esta entrada imprime las categorías en inglés." The pattern equals PATTERN in `src/regex-pcre2/timecards.c` (lines 22 to 23): `^(?C"init")(?:(?C"gate")(Meetings|Coding|Debugging|Learning)(?C"book"))*...`. Book 309 prints the same pattern. |
| CR-03 | high | fixed | Guides 96: "En PCRE2 es MeetingsCodingDebuggingLearningMeetings, en la cadena de texto de entrada. En pcre2grep es ReunionesProgramaciónDepuraciónAprendizajeReuniones, en la cinta." SUBJECT in `timecards.c` is "MeetingsCodingDebuggingLearningMeetings". The pcre2grep entry (`src/regex-pcre2grep/README.md`, `check.sh`) reads the Spanish names. Both agree. Guides 95: the callout trace of PCRE2 shows "matched Meetings, hours=15" with the note before it. |
| CR-04 | medium | fixed | Guides 96: "Pasada 1: Meetings (Reuniones)" and the note "Esta entrada imprime las categorías en inglés." |
| CR-05 | medium | source-issue (not changed, as decided) | Guides 12 and 13 still print the column "Capítulos del libro" with 1, 2, 3, 6, 4, 5, 7, 8, 10, 9. The book prints "4 Cómo leer un programa adversarial" and the course document 7 says "Los números de capítulo son los del libro impreso" and uses "Cap. 4". So this edition has two numberings. SI-041 is logged. Reading the guides, a student opens the wrong chapter (medium). |
| CR-06 | medium | fixed | Book 23: "un solo corchete de cita que falte causa recursión infinita". |
| CR-07 | medium | fixed | Book 252: "un flujo de control que depende del orden de las definiciones de clases". |
| CR-08 | medium | fixed | Guides 12: "Un archivo tar es un dato." |
| CR-09 | medium | fixed | Book 132: "Solo cambió categories (categorías)" and "raw cards (tarjetas sin procesar) conserva su resultado anterior". Figure 24 uses the Spanish words. Reads a little heavy but a reader can match text and figure. |
| CR-10 | medium | fixed | Book 207 "Figura 36. apl: saca todo primero ..."; guides 106 "Figura 17" the same. |
| CR-11 | medium | source-issue (not changed, as decided) | SI-042. |
| CR-12 | medium | source-issue (not changed, as decided) | SI-043. |
| CR-13 | medium | source-issue (not changed, as decided) | SI-044. |
| CR-14 | medium | source-issue (not changed, as decided) | SI-045. No network here either. |
| CR-15 | medium | source-issue (not changed, as decided) | SI-046. |
| CR-16 | medium | partly | Book 360 (image): "pulso en la terminal" and "devuelve false; el anfitrión no hace nada con ello" are fixed. The Java row still reads "uno for/iterador; Go necesita funciones auxiliares", and the Lisp row starts "or detiene la cadena de métodos". They are Spanish words around code words, but the first one reads like a fragment. The record says the quote was not found in a PO file. |
| CR-17 | medium | fixed | Book 414: "m4: m4; raro; ...", "PythonChallenge1: Python; adaptación; ...", "tar-gnu: GNU tar, SQLite; idiomático; ...". |
| CR-18 | medium | fixed | Book 246 "Un marcador inicia el libro mayor", 247, 249 "Añade una línea de libro mayor", 399. |
| CR-19 | medium | left (reason not accepted) | Book 321 still prints "Por eso, un archivo es una secuencia: una cabecera, los bytes del archivo, la siguiente cabecera". The record says the quote is not in a PO file. It is: `translation/po/lessons/languages/tar.md.po`. "archivo" means the tar archive and a member in one sentence. |
| CR-20 | medium | fixed | Book 36 "Error común: tratarlo como un documento ..."; book 42 "Cuidado: no tomes "solo son datos" como motivo para dejar de pensar." "Úsalo cuando: siempre." stays (book 39) and is correct. |
| CR-21 | medium | fixed | Book 28: "Ámbito y enlace de nombres" is near the start; "Cálculo frente a orquestación" is before "Capacidad y autoridad". |
| CR-22 | medium | fixed (the cited place) | Book 25: "Cada idea tiene una explicación breve: por qué existe, para qué se usa, cuándo conviene y cuándo no." The record says the same pattern in other openers stays for the native reader. |
| CR-23 | medium | fixed | Book 9, 10, 370, 375, 391, 396 and guides 19, 83, 187, 221 use "B4. Make: quita la operación sin efecto ...", "B13. AWK: el RT que falta", "B14. find: manipula los dados". Guides 83 and 187 shorten B4 to "Make: quita la ..." with a line break only. |
| CR-24 | medium | partly | The book titles now agree in guides 13, 20, 73, 159, 186, 195, 223. Not fixed: guides 234, 244 and 245 link to "Casos de estudio comparados" and "Patrones de solución"; the book titles are "Casos de estudio comparativos" (book 5, 165) and "Por patrón de solución" (book 9, 337). The record says this quote was not found in a PO file; it is printed on three pages. Also the title of guide 22 is "diseño comparado de máquinas" (guides 8, 234) but every cross-reference says "Diseño comparativo de máquinas". See W2. |

### Cold read, low findings checked (all that the record marks `fixed` unless noted)

| ID | Verdict | Where now, and what is printed |
| --- | --- | --- |
| CR-25 | fixed | "Ejecutar con seguridad" in book 9 and 367, guides 15, 23, 39, 51, 65. |
| CR-26 | fixed | Book 48: "Un invariante es un hecho ...". |
| CR-27 | fixed | "Markov" in book 3, 19, 26, 28, 44. |
| CR-28 | fixed | Book 44, 53, 56 "computadora". |
| CR-30 | fixed | Book 23: "Sin red de seguridad". |
| CR-31 | fixed | Book 22: "tu pila de herramientas habitual". |
| CR-32 | fixed | Book 210: "entrecomillar una ruta para el ...". |
| CR-33 | fixed | Book 309: "la restauración de los valores de local". |
| CR-34 | left (reason not accepted) | Book 267 "no hay ni un solo variable en el archivo"; book 402 "elimina las variable". The agreement error is plain and a one-sentence fix. |
| CR-35 | fixed | Book 19 and 170 "d y n" (the record says `left`, but the print is right). |
| CR-36 | not fixed | Book 378 and 379 print "Lección: ed and Ex." The record says the quote was not found; it is printed twice. |
| CR-37 | fixed | Book 405: "<- se conserva". |
| CR-38 | fixed | Book 288 and guides 119: "finished, anidado: COMMIT, cierre". |
| CR-39 | fixed | Book 297 and guides 140: "El reescaneo redefine las macros". |
| CR-40 | fixed | Book 242 and guides 41: "DISPLAY del resumen, STOP RUN". |
| CR-41 | fixed | Book 247: "cada una de la forma total instrucción". |
| CR-42 | fixed | Guides 24 "total <= 40 && quedan categorías", 40 "<categoría siguiente>", 66 and 183 "(tarjetas hasta ahora, total)". |
| CR-43 | fixed | Book 191 and 228 "marco de trabajo". |
| CR-45 | left (reason accepted) | Book 372 "ansioso (eager)" and book 393 "operador inmediato". Needs a decision. |
| CR-49 | fixed | Course 11 "Semanas 1 a ...". |
| CR-51 | left (reason accepted) | Book 255 still "(por qué span )". Low. |
| CR-52 | fixed | Book 300 and 363 "el siguiente make se niega a ... hasta que se ejecute make clean". |
| CR-53 | left (reason partly accepted) | Book 300 "Las lecturas de /proc son permitido por la ..."; book 386 and 387 "la afirmación es garantizado". The disagreement is still in print. |
| CR-54 | fixed | Book 384: "Después de que se escribió este ejercicio, el repositorio incorporó ...". |
| CR-55 | fixed | Book 250: "ya pasamos del tope". |
| CR-56 | fixed | Book 47, 63, 106, 147: "la cláusula PICTURE de un número". |
| CR-57 | fixed | Guides 19: 'El código que "parece portable" puede fallar en silencio'. |
| CR-58 | fixed | Guides 20: "Dónde es legítimo este hábito: en todas partes." |
| CR-59 | fixed | Guides 171: "hace avanzar una hora a una máquina de estados". |
| CR-60 | fixed | Guides 73: "weird machine: un cómputo no previsto que surge de las piezas de un programa". |
| CR-62 | fixed | Book 117: "en el ámbito y en el enlace de nombres". |
| CR-64 | fixed | Book 16: "si quieres ver primero la teoría: consulta la sección ...". |
| CR-65 | fixed | Guides 10: "La B es recursiva. Es la de Bicho raro." |
| CR-66 | fixed | Course 3: "La B es recursiva. Es la de Bicho raro." The long explanation is gone. |
| CR-29, CR-44, CR-61, CR-63, CR-47, CR-46, CR-48 | left or source-issue, as recorded | Taste or source decisions. Book 189 "escuchador" (115 uses), book 354 and 377 "ticks" against 189 "tics" (partly mixed), book 22 "tiradas" (24 uses of the three words). Course 6 still prints "consulta John Hughes (en inglés))" with a double parenthesis. |

Counts, Part A: 9 items of the second check (N1 to N6, F13, F15, F16): 8 fixed, 1 left (reason accepted). CR-01 to CR-24: 14 fixed, 7 source-issue, 2 partly (CR-16, CR-24), 1 left (reason not accepted, CR-19). Low findings: 34 checked by number; 29 fixed (counting CR-35), 1 not fixed (CR-36), 1 left with a reason that is not accepted (CR-34), 3 left with a reason accepted or partly accepted (CR-45, CR-51, CR-53). The taste group (CR-29, CR-44, CR-46, CR-47, CR-48, CR-61, CR-63) is left or source-issue, as recorded.

### Frozen families: no Spanish card names in code or output

Frozen families sampled in book and guides (9 places):

| Family | Place | What is printed |
| --- | --- | --- |
| regex-pcre2 | book 309; guides 90, 95, 96 | English pattern, English subject, English trace "matched Meetings", with the note. Equals `timecards.c`. |
| regex-dotnet | guides 96 | "Pasada 1: Meetings (Reuniones)" with the note. |
| ModernChallenge1 | guides 24, 36 | The prose says the program prints "Meetings"; "Meetings (Reuniones), Coding (Programación), ..." in a gloss. |
| LinqChallenge1 and LinqChallenge2 | book 220, 230; guides 24, 241 | No category name in code or output. Prose only. |
| xaml | guides 24, 241 | No category name in code or output. |
| GoChallenge1, JavaChallenge1, KotlinChallenge1, RustChallenge1 | guides 24, 241 | Prose only ("Reuniones, que el programa imprime como Meetings"). |
| C# guide (ModernChallenge1) | guides 23, 30 | Output lines "Meetings: true" and "tarjeta Meetings" inside a Spanish table, with the note on page 30. |

Spanish names appear next to the family names only in prose and in glosses that say that the program prints English. I found no frozen family with Spanish names in its code or its output.

## Part B: the checks of the step

| Check | Result |
| --- | --- |
| Title and subtitle are the decided ones | Pass. Book 1: "¡Aprende a programar como un bicho raro! v5" and "Programas que no deberías escribir. Características de los lenguajes que sí deberías entender." Guides 1 and course 1 have their own subtitle lines (not a defect). |
| Credit to the English book | Pass. Book 2, guides 2 and course 1 name "Learn Programming the Weird Way!" (v5), the authors and the file `LICENSE`. "y revisadas por personas" is not printed, as planned. |
| Acronym, aside, house word | Pass. Book 11, guides 10, course 3: "Bicho raro, Impulso, Camino indirecto, Huellas y Octetos". Book 11: "Mentira, claro." and "En este libro, un bug es un bicho. El bicho raro eres tú." |
| Course document name | Pass. "Programa del curso" on the title page, in the contents and in the heading. |
| Contents use one form for each recurring heading | Pass. Book 3 to 10 and guides 3 to 8 repeat "Qué hace especial a ...", "Lo raro junto a lo aburrido", "Cómo se ejecuta cada programa", "La informática detrás de esta página", "Para qué sirve esta guía", "Traza una ejecución". |
| No English heading or label | Small fail. "callouts" in a heading (book 8, "27.3 PCRE2: los callouts como conjunto de instrucciones") is allowed by decision (italics, no gloss in a heading). Diagram label "Función de *callout*" has raw marks (W1). "Trojan Source" is a title of a cited work. |
| No text outside the page | Pass on all pages looked at. |
| No table column cut | Pass. Book 19, 28, 132, 360; guides 12, 201; course 6 to 12 show every column. |
| Diagram labels readable | Pass for readability on book 132, 207, 288, 314; guides 41, 92, 106, 119, 185; course 4. Frame line through a label on course 4 (F13). |
| `grep -c "Meetings"` only in allowed places | Pass. Book 1 (page 309, frozen family, with the note). Guides 10 (pages 23, 24, 30 twice, 36, 90, 95, 96 twice, 102; all frozen-family places or glosses). Course 0. |
| `grep -n "How each program\|Regular expressions\|Each picture"` | Pass. 0 hits in all three PDFs. |
| `grep -c "Learn Programming the Weird Way"` | Pass. 1 in each PDF. |
| Wide table, long code block, first page of a lesson, index page (book); trace table (guides); week table and rubric (course) | Seen: book 360, 405, 252, 414; guides 201, 95 (text); course 7 and 12. |
| Raw Markdown in print | Fail. See Part C and W1. |
| English in prose | Pass with notes. See Part C. |

## Part C: regression search

| Search | Result |
| --- | --- |
| English function words in runs (" the ", " is ", " and ", " of the ", line start "What ", "Where ", "How ") | Book: every hit is code, program output or a quoted tool message: "# the stop rule" (book 212, see W4), "# the final state: 41+ tally marks" (book 394, see W4), "the clock ran out" (book 377, 378, 399: program output), "# PUNCH had 5 OR methods ... is the stop rule" (book, guides 132: output of `lisp-weird`), "error: 'NEXT-CARD' is not an alterable paragraph" (compiler message), "PASS xaml (still running with a window ...)" (check script output). Guides: "[effect fired for a card of 15 hours]" (57), "--- event loop turn 1 ---" and "[setImmediate queued: ...]" (120; logs of working copies that the guide describes), "a 4th card was demanded" (56). Course: none. No English sentence in prose. |
| Raw backticks | Book 1 hit: book 13660 (m4 quote characters, correct). Guides 1 hit: page 96, a table cell that starts with a backtick before "(?(b)..." (N7, still there, low). Course 0. |
| `**` | Book 1 hit: a `Remove="**/*.xaml"` attribute, correct. Guides 0. Course 0. |
| `*word*` | Lisp variables `*sql*`, `*week*` are correct. Not correct: `*callout*` and `*Callout*` in diagrams, book 314 (participant label and caption of figure 68), book 316 (labels and caption of figure 69), book 344 (a table-like diagram label), guides 92 (participant label and caption of figure 14). See W1. |
| "plan-de-estudios" | 0 hits in all three PDFs. |
| "Plan de estudios" | 0 hits in all three PDFs. |

## New findings

| ID | Class | PDF and page | Exact text or defect |
| --- | --- | --- | --- |
| W1 | medium | Book 314, 316, 344; guides 92 | Raw Markdown marks in diagrams: participant label "Función de *callout*" (book 314, guides 92); caption "Figura 68. regex-pcre2: el motor llama de vuelta a C en cada *callout*" (book 314) and the same in guides 92 ("Figura 14"); labels "*Callout* de inicialización: sqlite3", "*Callout* de compuerta: sqlite3", "*Callout* de resumen y después el" and the caption of "Figura 69" (book 316); "el *callout* escribe" (book 344). A label and a caption do not render Markdown. This came with the fix for N3 (italics). The decision for N4 already said to write labels without the marks. |
| W2 | medium | Guides 8, 13, 20, 73, 186, 195, 223, 234, 244, 245 | The study guide 22 is titled "Guía de estudio de diseño comparado de máquinas" (guides 8 and 234), but all cross-references and the table on page 13 say "Diseño comparativo de máquinas". Guides 234, 244 and 245 also link to "Casos de estudio comparados" and "Patrones de solución"; the book chapters are "Casos de estudio comparativos" and "Por patrón de solución". This is the open part of CR-24. |
| W3 | low | Book 100 | "las comprobaciones de contexto y las llamadas a código (callouts)". Everywhere else the gloss is "(llamada de salida)". Two Spanish names for one thing. |
| W4 | low | Book 212, 394 | English comments that the book wrote, in code that has Spanish comments: "t > 40 { exit }   # the stop rule" (the other lines of the AWK listing have Spanish comments, source `lessons/lenguajes/awk.md` line 61) and "grep -E 'tot:#{41}' trace.txt | tail -1   # the final state: 41+ tally marks". |
| W5 | low | Book 314, 316 | In figure 68 the callout `book` is called "libro:" ("libro: obtiene las horas y escribe el registro") and in figure 69 "Llamada del libro: sqlite3 sortea ...". The callout name in the code, in book 309 and in guides 95 is `book`. A reader cannot match the diagram with the pattern. |
| W6 | low | Course 12, guides 12, 13 | The two source issues that give a wrong number to the reader are still in print: the rubric says "cuatro dimensiones" and "8 puntos" for five rows (SI-040), and the guides number the book chapters differently from the printed book and from the course document (SI-041). They are logged, but a student meets them. Suggest that the native reader and the owner decide to correct the Spanish edition and keep the source issue open. |
| W7 | low | Book 329 | "un unknown global que controla cualquiera que pueda escribir en la tabla": English word "unknown" in prose (it may be a table name; the owner should confirm). |

CR-19, CR-34 and CR-36 (above) stay open as findings of the cold read. N7 to N10 stay as in the second record.

## Impression of each PDF

Book: it now reads as a Spanish book from the title page on. The credit, the acronym joke, the humor headings and the Spanish card names in all localized listings are in place, and the frozen PCRE2 entry is shown as it really is, with the note. What is left is polish: raw `*callout*` marks in four diagrams, a few agreement errors ("un solo variable", "es garantizado"), "ed and Ex" in two exercise lines and a tar sentence that still says "archivo" for two things.

Study guides: the structure is clear, the trace tables are easy to follow, and the frozen families are now treated well (pattern, subject and trace of PCRE2 agree with the source; the worksheet questions are Spanish). A student will stumble on the chapter numbers in the table of page 12, which do not match the printed book, and on a few cross-reference titles that do not exist ("Casos de estudio comparados", "Patrones de solución").

Course document: it is short, consistent and fully Spanish, with the credit on the title page and the name "Programa del curso" everywhere. A graduate student who adds the rubric will get 10 points where the text says 8, a frame line still crosses one diagram label and one list item has another indent, but nothing else gets in the way.
