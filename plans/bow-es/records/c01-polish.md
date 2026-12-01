# Record of step c01-polish

## Result

Each item of the step is handled below. Page numbers of the old PDFs are not used: each place was found by its text.
The shell of this step has no Mermaid renderer and no PDF tools, so no diagram was rendered and no page was looked at.

open-medium: 0

## Items

| Item | Change | Where |
| --- | --- | --- |
| X1 (medium) | Fixed. The link "Cómo leer programas adversariales" now says "Lectura de programas adversariales" (the title of the guide). The two links "Expresiones regulares: cinco motores" now carry the full title of the lesson, "Expresiones regulares: cinco motores, cinco personalidades". The seven links to the events guide now carry its full title, "Guía de estudio de eventos, retrollamadas y control reactivo", so they cannot be read as the chapter "Eventos, retrollamadas y flujo de control reactivo". The check found two more defects of the same kind, and both are fixed: the link text "Lectura de un programa adversarial" (the chapter is "Cómo leer un programa adversarial") and the link texts "Construcción del libro", "Construcción de las guías de estudio" and "Construcción del programa del curso" (the titles are "Compilación ..."). | `lessons/guias-de-estudio/lenguajes/` (forth, csharp, motores-de-regex-y-sed, javascript, tar), `lessons/guias-de-estudio/conceptos/` (estado-y-control, evaluacion-demanda), `lessons/README.md`, and the PO files of the same files |
| X1 (check) | Check E17 has three new rules, with fixtures and a test (see "Tool changes"). The index of the guides keeps the short guide titles in its table: a table row lists guides only. | `tools/edition_checks.py` |
| X2 | Not changed in the text. The cause is the English file: the cell has the code span `(?(b)...\|(?!))` with a bare pipe. The code is a placeholder in the PO file, so the Spanish edition cannot change it. Logged as SI-049 for the owner. | `translation/source-issues.md` |
| X3 | Not changed. The shell has no Mermaid renderer, so a new label cannot be tested for the 8.4 pt floor or for the crossing. A line break in a label needs a new `<br/>` placeholder, which a `msgstr` cannot add. The diagrams stay as they are. The page check (step b02) must look at the four diagrams again: the course document "Cada semana: identifica, traza, predice, ejecuta, demuestra", and in the book "la regla 1 va primero", "x: aparece primero aquí" and "sí: hora, cuenta regresiva o los dados de la siguiente tarjeta". | none |
| X4 | Fixed. The exercise now quotes the Spanish text of `CONTRIBUTING.md` ("sin caracteres Unicode invisibles ni que cambien la dirección del texto. Los glifos de APL y otros caracteres Unicode visibles están permitidos."). | `lessons/exercises.md`, its PO file |
| X5 | Fixed. The two labels are in `translation/fence-comments.json` and print in Spanish: "después del paso 1 (las categorías son direcciones):" and "después del paso 2 (las horas como reglas de reescritura):". The program output under them is not changed. | `translation/fence-comments.json`, `lessons/guias-de-estudio/lenguajes/ed-y-ex.md` |
| X6 | Already right. The credit of the book, of the guides and of the course document has the title as `*Learn Programming the Weird Way!*` (italics). The title also stands in italics in the pointer paragraph and in `README.md`. No change. If the page check still sees plain type, the cause is in the style sheet, not in the text. | `translation/edition-blocks.yaml` |
| X7 (a) | Fixed. The column "Lección" of the table of machines in `lessons/objetivos.md` shows the title of each lesson. The table is generated: `lesson_label` in `lessons/book/cs.py` gives the title in Spanish and the file name in English. The block was regenerated. | `lessons/book/cs.py`, `lessons/objetivos.md` |
| X7 (b) | Not changed. "Intentionally empty." is a copy of the comment in the frozen source (`src/javascript/timecards.mjs`, `src/ModernChallenge1/Program.cs`). The text quotes the real code, and the verifier `verify-exercises.sh` searches for this exact text. | none |
| X7 (c) | Fixed. The note has one wording, "Esta entrada imprime las categorías en inglés." (decision D11). The two other forms are replaced: "Este programa congelado imprime los nombres entre paréntesis, en inglés." (the guide of C#, and the two programs that check it) and "Estas entradas imprimen las categorías en inglés." (the edition block of the C# guide, which traces one entry). | `lessons/book/study_guides.py`, `tools/invariants.py`, `translation/edition-blocks.yaml`, `translation/category-english-allow.txt`, the C# guide and its PO file |
| X8 | Fixed. The sentence is "Este Programa del curso es un plan." | `docs/programa-del-curso.md`, its PO file |
| X9 | Fixed. One form: "La página del libro es ..." (the form with most uses). Four places changed. | guides of regex, JavaScript and COBOL, and their PO files |
| List with item 4 | Not changed. In the Markdown all four items of the list "Cómo funciona cada semana" have the same indent, so the cause is the rendering. The page check must look at it. | none |
| Taste words | One change only: one spelling for a clock tick. Prose has "tic" and "tics" (8 lines of the Markdown and their PO lines). Code, file names, options (`--ticks`), the name of the Forth word and the comments of the localized programs under `src/` keep `tick`. There is no glossary entry, because lint I7 then fails every segment that keeps `tick` in code. The rule is in `memory/glossary-and-style-lints.md`. | `lessons/exercises.md`, `lessons/problemas-superados.md`, the guide of events, and their PO files |

## Left for the native reader

- "escuchador", "tiradas", "ansioso (eager)", the double parenthesis in the course document, "operador inmediato", "(por qué span )", "Thunks (cómputos diferidos)" against "Crear thunks (diferidos)". Not changed.
- The comments of the localized programs under `src/` that say "tick" in prose (for example `tar-gnu-weird`). They are code: not changed.
- SI-040 (rubric total of the course document, 8 or 10 points): the owner decides. Not changed.

## Tool changes

- `tools/edition_checks.py`, check E17. New rules: (a) a link text that is only the start of the title of its target (the rest is not a parenthesis) fails; (b) a link text near the title of its target at 0.72 fails; (c) the short title of a guide that is close (0.88) to the title of a chapter fails, and the full title of the guide is the fix. A table row is exempt from (c).
- Fixtures `tools/fixtures/edition/E17/{pass,fail}/lessons/` (new files `cuatro`, `cinco`, `seis`, `siete`, and `ocho` in `pass`) and `test_e17_link_text_is_the_title_of_the_target` in `tools/test_edition_checks.py`. The test expects failures at lines 3, 3, 6, 7 and 8 of the fail fixture.
- `lessons/book/cs.py`: `lesson_label` (Spanish: title of the lesson). Test `TestLessonLabel` in `lessons/book/test_cs.py`.
- `lessons/book/study_guides.py` and `tools/invariants.py`: the constant of the C# note is the D11 wording.

## Checks that ran

- `python3 -I tools/edition_checks.py`: E01 to E19 pass.
- `python3 -I tools/test_edition_checks.py`: 28 tests pass.
- `BOOK_LANG=es` run of `lessons/book/test_cs.py` (51 tests), `test_study_guides.py` (70 tests) and `test_chapter_references.py` (3 tests): pass.
- `lessons/book/build.py --check` with `BOOK_LANG=es`: generated files are up to date, internal links ok.
- `python3 -I tools/lock_code.py --verify`, `python3 tools/pathmap.py --check`, `python3 scripts/build_indexes.py --check`, `python3 scripts/secret_guard.py --tracked`, `git diff --check`, `python3 -I tools/humor_register.py --check`: pass.
- `python3 -I tools/verify.py --fast`: every check passes except I23 ("Mermaid CLI is not installed") in this shell. The driver has the renderer.
- `python3 -m unittest discover -s tools`: 7 of 1634 fail. Six need the Mermaid renderer (I23). One, `test_committed_inventory_covers_every_locked_path_once` ("src/regex-pcre2/timecards.c: inventory sha differs from lock"), fails on a file that this step did not touch.
