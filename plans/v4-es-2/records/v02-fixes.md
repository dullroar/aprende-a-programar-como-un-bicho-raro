# Record: v02-cold-read-fixes

Date: 2026-12-01.

open-high: 0
hashes-equal: yes
pdf-lint: pass

## Counts

The cold read has 66 findings (3 high, 21 medium, 42 low).

| Decision | Count |
| --- | ---: |
| fixed | 45 |
| source-issue | 9 |
| left (with a reason) | 12 |
| rejected | 0 |

The second page check: N1 to N7, F15 and F16 fixed (10). N8, N9, N10, F13 left. N11 is for the native reader.
The three high findings of the cold read (CR-01, CR-02, CR-03) are closed. CR-01 is a source issue (SI-040). CR-02 and CR-03 are fixed.
The high finding N1 of the second page check is fixed.

## Tool changes (rule 13 of the plan)

- `tools/apply.py`: a text in a msgstr between the marks U+2045 and U+2046 is not localized by the card-category passes, and the marks are removed. Reason: the guides quote the frozen family `regex-pcre2`, which prints English names. Test: `KeptText` in `tools/test_apply.py`.
- `tools/apply.py`: the list of `translation/fence-comments.json` now also applies inside inline code spans (not in prose). Reason: placeholders in commands (`<tu-carpeta>`), pseudo-code in spans. Check I13 maps the Spanish text back to English as before.
- `tools/edition_checks.py`: check E15 (a quote of `regex-pcre2` agrees with `src/regex-pcre2/timecards.c`; the Spanish tape of pcre2grep is not the PCRE2 subject) and check E16 (no English question in a plain text block). Tests and fixtures: `tools/test_edition_checks.py`, `tools/fixtures/edition/E15`, `E16`.
- `lessons/book/cs.py`: the entry index prints the Spanish kind label (CR-17). The concept index sorts with the Spanish collation key `fold` (CR-21).
- `translation/category-english-allow.txt`: the lines of the regex guide and the C# guide that quote a frozen family (three forms for each line, as the checks compare them).
- `translation/glossary.es.yaml`: the rule for `callout` and `thunk` (italics, gloss at the first use of each file, no gloss in a heading, a plain word in a diagram description).

## Rows: the cold read

| ID | Decision | Note |
| --- | --- | --- |
| CR-01 | source-issue SI-040 | Rubric arithmetic. The English has it too. |
| CR-02 | fixed | The guide shows the English pattern of `regex-pcre2`, with the note "Esta entrada imprime las categorías en inglés." Check E15. |
| CR-03 | fixed | PCRE2 has the English subject. pcre2grep has the Spanish tape. Check E15. |
| CR-04 | fixed | The .NET trace says "Meetings (Reuniones)" and the note sentence. |
| CR-05 | source-issue SI-041 | Chapter numbers in the guides. |
| CR-06 | fixed | "corchete de cita". |
| CR-07 | fixed | "depende del orden de las definiciones de clases". |
| CR-08 | fixed | "Un archivo tar es un dato." |
| CR-09 | fixed | The text names the nodes with the figure words. |
| CR-10 | fixed | "saca todo primero" (the diagram of the APL entry, its guide and its lesson). |
| CR-11 | source-issue SI-042 | |
| CR-12 | source-issue SI-043 | |
| CR-13 | source-issue SI-044 | |
| CR-14 | source-issue SI-045 | No network. The Spanish says what the English says. |
| CR-15 | source-issue SI-046 | No network. The Spanish says what the English says. |
| CR-16 | fixed | "pulso en la terminal" and "no hace nada con ello". The quote "uno for /iterador" was not found in a PO file. |
| CR-17 | fixed | The entry index uses the Spanish kind labels. |
| CR-18 | fixed | "libro mayor" in the four places. |
| CR-19 | left | The quote is not in a PO file (a generated or code text). |
| CR-20 | fixed | Two uses said the opposite of the intent: threat model and capability security. They now say "Error común:" and "Cuidado:". The other uses read as a case where the idea does not fit. |
| CR-21 | fixed | Spanish collation key in the generator. |
| CR-22 | fixed | The sentence of the concept opener and the three link lines of the introduction. The same pattern in other openers stays for step z01. |
| CR-23 | fixed | B4 and B14 use the heading of the exercise. B13 stays (a code span `RT` in the heading). |
| CR-24 | fixed | Five of the six titles. "Casos de estudio comparados y Patrones de solución" was not found in a PO file. |
| CR-25 | fixed | "Ejecutar con seguridad" everywhere. |
| CR-26 | fixed | |
| CR-27 | fixed | "Markov". |
| CR-28 | fixed | "computadora" in two of three places. |
| CR-29 | left | The glossary (I7) requires "escuchador de eventos". A change needs a decision of the owner. For the native reader. |
| CR-30 | fixed | |
| CR-31 | fixed | "tu pila de herramientas habitual" (check I7 needs "pila"). |
| CR-32 | fixed | |
| CR-33 | fixed | |
| CR-34 | left | The code word is a placeholder in the sentence. A fix needs a new sentence for each of three places. |
| CR-35 | left | The quote of page 19 was not found. Page 342 is right. |
| CR-36 | left | The quote was not found in a PO file. |
| CR-37 | fixed | "<- se conserva". |
| CR-38 | fixed | |
| CR-39 | fixed | |
| CR-40 | fixed | |
| CR-41 | fixed | "cada una de la forma total instrucción". |
| CR-42 | fixed | Three of four. The strings `."` stay. |
| CR-43 | fixed | "marco de trabajo" in one of two places. |
| CR-44 | left | Three words for one thing. Needs a decision. |
| CR-45 | left | Needs a decision. |
| CR-46 | source-issue SI-047 | The English says "substances". |
| CR-47 | left | The link marker is in the table generator. Low. |
| CR-48 | source-issue SI-048 | |
| CR-49 | fixed | |
| CR-50 | fixed | |
| CR-51 | left | The quote was not found. |
| CR-52 | fixed | |
| CR-53 | left | The label is inserted by the generator. |
| CR-54 | fixed | |
| CR-55 | fixed | "ya pasamos del tope" (no new digit, check I3). |
| CR-56 | fixed | "cláusula PICTURE". |
| CR-57 | fixed | |
| CR-58 | fixed | |
| CR-59 | fixed | |
| CR-60 | fixed | |
| CR-61 | left | Needs a decision. |
| CR-62 | fixed | |
| CR-63 | left | Needs a decision. |
| CR-64 | fixed | "consulta la sección de ..." |
| CR-65 | fixed | |
| CR-66 | fixed | The build check wants the sentence "La B es recursiva." as it is. The explanation after it is shorter. |

## Rows: the second page check

| ID | Decision | Note |
| --- | --- | --- |
| N1 | fixed | The seven questions are Spanish (`translation/fence-comments.json`). Check E16. |
| N2 | fixed | The four summary lines are Spanish. The code names stay. |
| N3 | fixed | "callout" in italics. A gloss at the first use in each file. The rule is in the glossary. |
| N4 | fixed | "thunk" in italics with a gloss. The diagram label says "Crear thunks (diferidos)". The full gloss makes the labels too small (check I23, the floor of 8.4 pt). |
| N5 | fixed | "se aprovecha por accidente". The label "aprovechado por accidente" stays where it names the class. |
| N6 | fixed | `<tu-carpeta>`, `<tu-copia>`, `src/<entrada>`. No script reads these. |
| N7 | fixed | The code comment has no backtick. The table cell of the guide (page 96) is a code span and stays. |
| N8 | left | The list indent is a layout defect of the PDF. The Markdown is uniform. |
| N9 | left | Low. The note sentence on page 30 is the decided one. |
| N10 | left | The table is generated. Low. |
| N11 | needs-native | "{ /* Intentionally empty. */ }" may be program text. |
| F13 | left | The frame line that touches a label needs a change of the diagram tool. Not changed. |
| F15 | fixed | See N5. |
| F16 | fixed | See N3 and N4. |

## needs-native

- CR-29 "escuchador" or "oyente" for "listener".
- CR-44, CR-45, CR-61, CR-63: one word for "tick", "eager", the slots of a `for` header and "draw".
- N11: the English comment in a quoted code change.
- The pattern of CR-22 in the other openers.

## Tool tests

`python3 -m unittest discover -s tools -p 'test_*.py'` ran 1589 tests. Six failed and one had an error. The messages name: the `__pycache__` files that the builds made (test_code_inventory), two path-word checks of the glossary, and three checks of the humor register (text not found in the pinned source). None of them names a file of this step. I did not compare them with the base commit. The tests that I changed or added pass: `test_apply.py` and `test_edition_checks.py`.

## Builds

Two builds ran into two scratch folders outside the repository. The hashes are equal. The PDF lint ran in each build: 0 errors (the book has 3 advisory warnings, as before). The book has 416 pages, the guides 245 and the course document 12.

| File | SHA-256 |
| --- | --- |
| `aprende-a-programar-como-un-bicho-raro.pdf` | `e79d29fff492c6257b80401550aa694668fc4f2835611f8e820cbf4668df4ded` |
| `aprende-a-programar-como-un-bicho-raro.epub` | `6773685354203b7860a74ff5eca6926a719531f8e65c14d8050f855f3f3c768e` |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf` | `a10e08dbeea6b7a966909188492e0ff0c32d0757187559843abe47847461411c` |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.epub` | `9b397a67e5ff08815773c1b0ad96433622f019a6a22449d40bbdf3c82dd42577` |
| `programa-del-curso.pdf` | `7d7c0cf92aaec052e763bb8d90330a97a1e3a7277e8e71d58a1fd79cb50f8936` |
| `programa-del-curso.epub` | `36ecf7219fd666584415befae1e1f1f7e4ce14630b7cf5869f72b20d15b0aa24` |

The text layer of the three PDFs has no "Where is the program", no `<your` and no `src/<entry>`. The English pattern of `regex-pcre2` has the English names in the guide. The Spanish tape is only on the pcre2grep line.
