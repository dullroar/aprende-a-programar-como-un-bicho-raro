# Record: c24-last-findings

Date: 2026-12-01.

hashes-equal: yes

Two builds ran into two scratch folders outside the repository (Spanish locale, the method of `b01-rebuild.md`). The six files of the two builds are byte-equal. The first build was copied to the root. The PDF lint gave 0 errors. The book PDF has the same 3 advisory warnings as before (PDF-006 on pages 165 and 166, PDF-009 on page 201). The course files did not change.

| File | SHA-256 |
| --- | --- |
| `aprende-a-programar-como-un-bicho-raro.pdf` | `cfc347c510503db19396dbe8b9c08f3a22c858fe6fa224915b5cc908de3573c8` |
| `aprende-a-programar-como-un-bicho-raro.epub` | `c4f8f2ae9d3131957e4343d11b1a8ae1ae8dfd12bb5d1f701594688467573565` |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf` | `f25002c61211933bebe36a090cfc8cf1e55445a25745fce9541bd43f7c4fbb18` |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.epub` | `ba00d6ea2fbad7c4cb0b30ccf5ea550cf93ecf5028dee5221b16616076817794` |
| `programa-del-curso.pdf` | `7d7c0cf92aaec052e763bb8d90330a97a1e3a7277e8e71d58a1fd79cb50f8936` |
| `programa-del-curso.epub` | `36ecf7219fd666584415befae1e1f1f7e4ce14630b7cf5869f72b20d15b0aa24` |

## Items

| Item | Result | What changed, or why not |
| --- | --- | --- |
| 1 W1 | corrected | The marks of `*callout*` are gone from the labels, the participant, the captions (`accTitle`) and the edge text of the diagrams of `regex-pcre2`, `regex-pcre2grep`, the lesson and guide of regex, and `patrones.md`. I scanned every Mermaid block of all Markdown files for `*`. The rest are Lisp names (`*sql*`), the COBOL state mark `[*]`, the fixed-point `x*` and `accDescr` text (not printed). |
| 2 W2, CR-24 | corrected, check added | One form for the edition: "comparativo". The guide 22 title is "Guía de estudio de diseño comparativo de máquinas" (PO, lesson, index, anchors). The guide links say "Casos de estudio comparativos" and "Por patrón de solución". "Por patrones de solución" in the two chapter indexes and in `VERSIONS.md` is "Por patrón de solución". Two other near-title links are corrected: "Los lenguajes formales como sustratos de cómputo" and "GNU Make y CMake". New check E17 with a test and two fixtures. |
| 3 CR-16 | corrected | "un solo bucle `for` o iterador" and "el operador `or` detiene la cadena de métodos" (`lessons/problemas-bloqueantes.md` and its PO). |
| 4 CR-19 | corrected | `translation/po/lessons/languages/tar.md.po`: "archivo tar" for the archive, "archivo miembro" for the member. |
| 5 CR-34, CR-53 | corrected | "ni una sola palabra `variable`", "elimina las declaraciones `variable`", "tienen la etiqueta **permitido por la implementación**", "Indica si la afirmación tiene la etiqueta **garantizado**, ...", and "está **garantizado**" (COBOL, APL, JavaScript). |
| 6 CR-36 | corrected | "[ed y Ex](...)" in the two exercise lines (PO and lesson). |
| 7 W3 | corrected | "los *callouts* de código (llamadas de salida)" in the concept page of regular expressions (the word "código" is kept for check I7). |
| 8 W4 | corrected, check extended | "# la regla de parada" and "# el estado final: 41+ marcas de conteo" are on `translation/fence-comments.json` and in `awk.md` and `respuestas.md`. E13 did not see them (it needs two words of its list and each line has one). The word list has "stop rule final state tally marks" now, and the fixture `E13/trailing` has a line for it (test `test_e13_sees_trailing_comments_and_notes`). |
| 9 W5 | corrected | The diagrams write `book` ("book: obtiene las horas y escribe el registro", "Llamada de book: ..."). Rows I7 in the exception register for the three segments (README and guide copies). |
| 10 W7 | corrected | "un comando `unknown` global que controla ..." |
| 11 CR-05 | corrected | The column "Capítulos del libro" of the guides README prints the printed chapter numbers (4, 5, 6, 9, 7, 8, 10, 11, 13, 12). Rows I3 in the exception register (digits differ from the English on purpose). The source issue SI-041 stays for the English book. |
| 12 N4 | kept | No change. |
| 13 Low findings | partly | N7 stays: the pipe is inside a code span of the English source (check I13 compares the code). N8 stays: the Markdown list is uniform, the indent is a layout effect of the PDF. N9, N10 stay (as in step v02). N11 is for the native reader. |
| 14 CR-01 | not changed | SI-040 exists. The row says now that the Spanish edition prints the same conflict and that the owner decides. |
| 15 Rebuild | done | See the table above. |

## Tool changes and tests

- `tools/edition_checks.py`: new check E17 (link text equals the title of its target when it is close to it). E13 word list extended.
- `tools/fence_comments.py`: `to_english` maps a listed text that is not a comment (a placeholder such as `<your copy>`) anywhere in a line. Step k05 limited the mapping to the tail of a line. Check I13 failed on `<tu-copia>` and `src/<entrada>` in `lessons/exercises.md` and `lessons/respuestas.md` as soon as these files changed (the result of the fast check was cached). Test `test_placeholder_maps_back_inside_a_line`.
- Tests: `tools/test_edition_checks.py` (E17 pass and fail, 17 checks, E13 trailing). `python3 -m unittest discover -s tools -p 'test_*.py'`: 1609 tests, 1 error (`test_anchors` needs the untracked folder `translation/work`, absent in a worktree).

## Gate checks run

- Text of the two PDFs: no hit of the patterns of the gate.
- `python3 -I tools/edition_checks.py`: all 17 pass.
- `python3 -I tools/verify.py --fast`: OK.
