# Record of step c02-polish-2

Date: 2026-12-01. Branch: `step/bow-es/c02-polish-2`.

hashes-equal: yes
diagrams-looked-at: 83
diagrams-with-a-line-through-a-label: 0
pdf-lint: pass (0 errors; book 7 warnings as in b01, guides 0, course 0)

## What "a line through a label" means here

A diagram has a line through a label when a dark line of another element crosses the text of a label. Dark lines are arrows, edges, frame borders of a subgraph and the frame of a box. The count is 0 for the 83 diagrams after the changes below.

Three cases are not counted. Each one is a property of the diagram tool, the same in the English book.

1. An edge label sits on its own edge. Mermaid draws it with a white background at 50 percent, so the edge shows faintly behind the label. A label cannot leave its own edge. I shortened the long ones in the course figure and in the scope figure.
2. The light grey lifelines of a sequence diagram pass behind the text of a message that spans two or more actors, and behind a message to self. The scan finds 48 such cases in 14 sequence diagrams. The lifeline is a guide, not an arrow.
3. In one sequence diagram (the XAML figure of the book) a line of a message touches the light dotted border of the loop frame. I tried three shorter texts. Each one moved the touch to a lifeline or dropped the word "proveedor". I kept the text.

## How I looked at the diagrams

- The build lists 83 distinct diagrams: 79 in the book (33 of them also in the guides), 3 in the guides only, 1 in the course document.
- I rendered all 83 with the same renderer, configuration, theme and width as the build (a scratch script outside the repository). I looked at 35 of them one by one and at 48 on 12 contact sheets.
- A second scan measured every label box against every edge, frame and lifeline in Chrome. It found the crossings listed in the table below and 48 lifeline cases.
- After the changes I rendered the 83 again, scanned them again, built the PDFs twice, and looked at the PDF pages of the corrected figures: course p. 4, book pp. 78, 126, 266 and guides p. 96 (F1).

## Corrected diagrams

14 figures changed. Each row names the PO file that carries the text. The generated pages follow by `build.py --generate`.

| Figure (final PDF page) | File | Old label | New label | What the PDF page shows |
| --- | --- | --- | --- | --- |
| Course, 16 weeks (course p. 4) | `docs/programa-del-curso.md` (PO `docs/curriculum.md`) | frame title "Cada semana: identifica, traza, predice, ejecuta, demuestra"; nodes "semanas 7 a 10"; loop label "No, primera pasada: lee tu propio trabajo como lo haría un adversario" | "Semana"; "sem. 7 a 10" (all five nodes); "No, primera pasada: lee tu trabajo como adversario" | The start arrow enters the frame to the right of the title. "7 a 10" stays on one line. The loop label has three short lines, and its own edge shows faintly behind it. |
| Scope (book p. 126, figure 22) | `lessons/cs-source/concepts/scope-and-binding.md` | "x: aparece primero aquí" | "x: primero aquí" | The label is inside the inner frame. No frame line crosses it. |
| find-posix (book p. 266, figure 56) | `src/find-posix/README.md` | node "find visita un directorio: su nombre y su ruta eligen una rama -o" | "find visita un directorio: con -o, su nombre y su ruta eligen una rama" | "-o" is no longer alone on a line. The labels "sí: ..." and "no: ..." keep their own edge behind them (case 1). |
| Markov algorithm (book p. 56, figure 5) | `lessons/cs-source/chapters/02-what-counts-as-a-machine.md` | none | none | Only edge labels on their own edges (case 1). No text changed. |
| Invariant (book p. 44, guides p. 185) | chapter 02 and the guide on state and control | frame title "El invariante I se cumple en s y en s′"; "Efecto o resultado observable (si hay)" | "Invariante I en s y en s′"; "Efecto o salida observable (si hay)" | The dotted arrow from the input box no longer crosses the title. "hay)" is no longer alone. |
| Register and counter machine (book, chapter 02) | `lessons/cs-source/concepts/register-machine.md` | "no: repite el bucle" | "no: bucle" | The label no longer crosses the frame border of the counter machine. |
| LINQ, deferred frame (book p. 232, guides pp. 192 and 193) | `src/LinqChallenge1/README.md` and its guide | frame title "Ejecución diferida: espera al Aggregate final" | "Diferida" | Two arrows enter the frame on both sides of the title. Neither crosses it. |
| Coroutines (book p. 72) | `lessons/cs-source/concepts/coroutine.md` | "devuelve el control a A" (twice) | "devuelve control a A" | "A" is no longer alone on a line. |
| Array programming (book p. 92) | `lessons/cs-source/concepts/array-programming.md` | "compara cada total con 40"; "toma 3 del arreglo de horas" | "compara totales con 40"; "toma 3 de las horas" | "40" and "horas" are no longer alone. |
| Table trigger (book p. 134) | `lessons/cs-source/concepts/database-trigger.md` | "Evento de tabla: se inserta una fila" | "Evento de tabla: fila insertada" | "fila" is no longer alone. |
| Shared task (book p. 12) | `lessons/introduccion.md` | "Inicia una ejecución de DEMO ONLY" | "Inicia una ejecución DEMO ONLY" | "ONLY" is no longer alone. |
| COBOL (book p. 244, guides p. 41) | `src/cobol/README.md` and its guide | "OVER-FORTY? WS-TOTAL de 41 a 99" | "OVER-FORTY? WS-TOTAL: 41 a 99" | "99" is no longer alone. |
| Ex (book p. 252, guides p. 163) | `src/ex-weird/README.md` and its guide | "@a: el total no pasa de 40" | "@a: total no pasa de 40" | "40" is no longer alone. |
| sed (book p. 315, guides p. 94) | `src/regex-sed/README.md` and its guide | "Q1: sed termina a propósito con estado 1. sqlite3 lee el descriptor 3" | "Q1: sed termina con estado 1 a propósito y sqlite3 lee el descriptor 3" | "3" is no longer alone. |
| Haskell guide, lazy list (guides) | `lessons/guias-de-estudio/lenguajes/haskell.md` | "el efecto de la tarjeta: imprime la fila, escribe el INSERT"; "cada celda, hasta la tarjeta que cruza el límite" | "efecto de la tarjeta: ..."; "cada celda, hasta la tarjeta del cruce" | The message text stays inside the loop frame. The loop label has four lines, not five. |

The row for figure 5 is a figure that I looked at and did not change.

Short words that I left alone: a last line with a whole word of four or more letters ("marco", "vacía", "reutilizan"), and code tokens that cannot break (`LOOP(3)`, `>in`, `*sql*`, `.NET)`, `try`, `STOP RUN`). Rule that I used: a number, a flag or a word of three letters or fewer must not be alone on a line. Five lines still end in a code token (cobol state diagram "RUN", Forth ">in", Lisp "*sql*", exceptions "try", patterns ".NET)").

## Waivers

Nine rows were added to `translation/exception-register.jsonl` (step `c02-polish-2`).

- Course figure: I7 for the frame title (the verb "trace" is not in a one-word title) and I7 for the five "sem." nodes (abbreviation of "semanas").
- LINQ deferred frame: I21 in the README and in the guide copy (the identifier `Aggregate` is not in the short title).
- Introduction: I7 for the quoted question (it must equal the lesson heading).

## F1 to F16

| Finding | Verdict | What I changed, or why not |
| --- | --- | --- |
| F1 stray backtick | fixed | `tools/anchors.py` (`escape_table_code_pipes`, called by `layout_text`) writes a bare pipe in a code span of a table row as `\|`. Guides p. 96 now prints `(?(b)...\|(?!))` as code. The same rule fixed one row of `src/cmake/README.md`. SI-049 stays open for the English. |
| F2 diagrams | fixed | See the table above. Figure 5 (F2b): edge labels on their own edges only, not a defect by the rule above. Figures 22 and 56 (F2c, F2d) and the course figure changed. |
| F2b book p. 56 | not changed | Only edge labels on their own edges (case 1). |
| F3 list item 4 | not reproduced | At 160 dpi the four markers and the four texts start at the same x position. The "4." looks 3 px to the left because the digit "1" has more space before its stem. The English book shows the same. No change. |
| F4 ticks | fixed | "46 tics" and "65 tics" in `lessons/exercises.md` (PO `lessons/exercises.md`). The program output and `--ticks` stay. |
| F5 recurring question | fixed | The introduction now reads "¿En qué circunstancias esta idea terrible se volvería razonable?", the same words as the lesson headings. I7 waived for that segment. |
| F6 oyente | fixed | See the counts below. |
| F7 exercise titles | fixed | B5 "CMake: modifica el literal", B6 "APL: la reescritura del error por uno", B2 "Haskell: rompe la pereza", B11 "m4: cita la recursión", B15 "GNU find: mueve la regla de parada y lee el perfil", B21 "... a una clausura y observa la demanda" (the gloss left the heading), B22 "... quita el límite", E2 "Cambia la semilla del intérprete de XAML". Exercises, answer key and the link texts of the guides use these words. Anchors and links follow. E1 keeps "(Windows Sandbox)" in the answer key: the English does the same. |
| F8 eager | fixed | "ansioso" and "ansiosos" became "evaluación inmediata" (exercise on `LinqChallenge1`, the table of problems, the README of `javascript-weird`). "(*eager*)" is at the first use in chapter 4. The glossary and `translation/edition-terms.yaml` ban "ansioso", "ansiosa", "ansiosos" and "ansiosas" (check E06). |
| F9 capital P | fixed | "Este programa del curso es un plan." |
| F10 "bicho raro!." | fixed | The full stop after the linked title is gone: "...como un bicho raro!](README.md) Cada uno responde...". The PDF has no "raro!." |
| F11 English log lines | fixed | The two logs are the English output of a scratch script. The sentence before each log now says so ("El registro está en inglés porque así lo escribió ese script"). |
| F12 straight quotes | left | An earlier decision. |
| F13 second README line | left | The step says to leave the Spanish credit sentence. |
| F14 "Se usa en" | fixed | The header is "Dónde". |
| F15 sparse page | left | The step says to leave it. The lint still lists the same part title pages. |
| F16 note box | not changed | The note of the Haskell and tar sequence diagrams is as wide as one actor box. The tool fixes that width, the English is the same, and the text carries facts. |

## F6: "oyente"

- 238 replacements in 27 PO files: 225 in the book, guides and READMEs, 13 in the two code files of `javascript-events` (comments). The code files follow by `loc_apply` and `lock_code.py --write-localized`. The identifiers (`addEventListener`, `emit`) did not change.
- The book PDF now has 130 uses of "oyente" (20 "oyente", 31 "oyente de eventos", 43 "oyentes", 36 "oyentes de eventos"). The guides PDF has 45. Neither PDF has "escuchador".
- "(*listener*)" is at the first use in chapters 9 and 10, in the JavaScript lesson page and the other lesson pages, in the introduction, in 5 guides, and in the README of `javascript-events` (it was there). Exactly one in each of these files. The concept pages, the role page and two READMEs have none, because the generated chapters copy them and a second gloss would appear.
- Chapters 2, 3, 4, 6, 7 and 8 use the term only inside generated table cells (one cell from the README of `javascript-events`, repeated in up to three rows). They have no gloss.
- Glossary entry `listener`: `oyente de eventos`, short forms `oyente` and `oyentes`, banned `escuchador`, `escuchadores`, `escuchadora`, `escuchadoras`. Check E06 has six new rows. The house style, the decision log and the humor register (6 rows) follow. The anchors of three headings changed ("Oyentes de eventos hasta el fondo" and two in the README).
- Read check: I read 34 changed sentences chosen at random (book, guides, README, exercises, answer key, table cells). All agree in gender, number and article: "un oyente de eventos", "los oyentes de eventos", "el oyente `generate`". No "oyenta" form exists. No sentence is in doubt. One long form repeats: "oyente de eventos" is long. A later edit may shorten it to "oyente" where the sentence is clear.

## Tool changes

| Tool | Change | Reason | Test |
| --- | --- | --- | --- |
| `tools/anchors.py` | New `escape_table_code_pipes`, called at the end of `layout_text`. | F1: one rule for apply and verify. | `tools/test_anchors.py`: two new tests (escape; no change outside a table row, in a fence, or without a pipe). |
| `tools/invariants.py` | `inline_code` reads an escaped pipe in a span as a pipe. | I13 compares the Spanish file with the English. | `tools/test_invariants.py`: one new test (equal with escape, fails for another character). |

No check was relaxed or disabled. `lessons/book/test_document_links.py` fails with and without my changes (two errors: it looks for an English heading). It is not in the workflow list.

## Files and checks

- Memory: `memory/mermaid-labels.md` has five new lines.
- Builds: the three documents were built twice into two scratch folders with `BOOK_LANG=es`. The six files are equal. Copied to the root.

| File | SHA-256 | Pages |
| --- | --- | ---: |
| `aprende-a-programar-como-un-bicho-raro.pdf` | `ba917a6bb516790a1e756e48b540d26635c4d8db9a49ee9dbf511d1cd2a6727e` | 420 |
| `aprende-a-programar-como-un-bicho-raro.epub` | `6b9fa7a6a881fb0ed546dc971cd3ef688fabab4477f37a5e5bae0ca5aedd920e` | n/a |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf` | `6ddec50cbf54deb726443d1e875871bbe49b13531a4699b954fa4b76845a767b` | 245 |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.epub` | `463b5eac4f902304798d79ee7ab03d466568903c6f17a86bb3018cebcfc47939` | n/a |
| `programa-del-curso.pdf` | `75edc32cd3bc08172065645e195bb397a1c43d4da59a1eac92182c3dad36a513` | 12 |
| `programa-del-curso.epub` | `41ec850f6d5cc729c136bb68f6ddd636d3982c55aca1cd8c96e0a2b996273302` | n/a |

- Gate greps on the PDFs: 0 hits for `escuchador`, `[0-9] ticks`, `raro!.`.
- `edition_checks.py`, `humor_register.py --check`, `lock_code.py --verify`, `pathmap.py --check`, `build_indexes.py --check`, `verify.py --fast`, `secret_guard.py --tracked`, `build.py --check` for the three documents: pass.
- The workflow tests `lessons/book/test_*.py` with `BOOK_LANG=es`: pass, except `test_document_links.py` (see above). `tools/test_anchors.py`, `test_invariants.py`, `test_edition_checks.py`, `test_glossary_check.py`, `test_humor_register.py`, `test_verify.py`, `test_segment.py`, `test_apply.py`, `test_mask.py`: pass.
