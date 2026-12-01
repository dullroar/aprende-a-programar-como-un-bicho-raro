# c10: Spanish card categories in the study guides

Finding F03. Decision D11. Step `c10-categories-guides`.

## Method

- Each guide is in both lists of `translation/part2/` (`category-localized-prose.txt` and `category-localized-md.txt`), except where the table says "frozen".
- `python3 -I tools/apply.py <English key> --write` applied the category passes to each guide.
- The sandbox container was not available in this run. No trace block was run again.
- Every trace block was changed by word only: the four category words, nothing else. The numbers, the hours and the totals are unchanged.
- The shared-challenge paragraph ("El reto compartido") is the catalog text `study_guides.shared_challenge`. All 21 guides now carry it. Check I11 passes for all of them.

## Rows

| Guide | Entries | Family status | Blocks run again | Blocks changed by word only |
| --- | --- | --- | --- | --- |
| `lenguajes/apl.md` | `apl`, `apl-weird` | localizing | none | prose, one table label |
| `lenguajes/cobol.md` | `cobol`, `cobol-weird` | localizing | none | state diagram, output rows, tables |
| `lenguajes/common-lisp.md` | `lisp`, `lisp-weird` | localizing | none | prose, tables |
| `lenguajes/csharp-linq-xaml-y-adaptaciones.md` | `ModernChallenge1`, `LinqChallenge1`, `LinqChallenge2`, `xaml` | frozen | none | one table label only; the trace table and the answer keep English (4 allow lines) and the D11 note is an edition block |
| `lenguajes/ed-y-ex.md` | `ed-weird`, `ex-weird` | localizing | none | buffer listings, tables |
| `lenguajes/forth.md` | `forth`, `forth-weird` | localizing | none | prose, one table label |
| `lenguajes/haskell.md` | `haskell`, `haskell-weird` | localizing | none | output rows, tables |
| `lenguajes/javascript.md` | `javascript`, `javascript-weird`, `javascript-events` | localizing | none | JSON trace lines, tables |
| `lenguajes/m4.md` | `m4` | localizing | none | prose, one table label |
| `lenguajes/make-y-cmake.md` | `make-gnu`, `cmake` | localizing | none | prose, one table label |
| `lenguajes/motores-de-regex-y-sed.md` | `regex-perl`, `regex-pcre2` (frozen), `regex-pcre2grep`, `regex-dotnet` (frozen), `regex-sed` | mixed | none | sed and Perl blocks and the callout table; the PCRE2 callout trace keeps English (3 allow lines) with an edition block for the D11 note |
| `lenguajes/tar.md` | `tar-gnu`, `tar-gnu-weird` | localizing | none | prose, trace table |
| `lenguajes/tcl.md` | `tcl`, `tcl-weird` | localizing | none | prose, one table label |
| `conceptos/diseno-comparativo-de-maquinas.md` | cross-entry | localizing | none | one table label |
| `conceptos/efectos-errores-y-confirmacion.md` | cross-entry | localizing | none | one table label |
| `conceptos/estado-y-control-mas-alla-de-las-variables.md` | cross-entry | localizing | none | prose, one table label |
| `conceptos/evaluacion-demanda-y-pereza.md` | cross-entry | localizing | none | one table label |
| `conceptos/eventos-retrollamadas-y-control-reactivo.md` | `javascript-events` | localizing | none | prose, trace line, table rows |
| `conceptos/lectura-de-programas-adversariales.md` | cross-entry | localizing | none | one table label |
| `conceptos/lenguajes-formales-y-maquinas-raras.md` | cross-entry | localizing | none | one table label |
| `conceptos/portabilidad-abstraccion-y-costo.md` | cross-entry | localizing | none | one table label |

## Tool changes (rule 13)

| File | Change | Reason | Test |
| --- | --- | --- | --- |
| `tools/apply.py` | A table row label `\| **Debugging** \|` gets the Spanish word in every file (`localize_row_labels`). The prose pass no longer keeps a bold-only word. | The concept tables of the guides name the activity; the other row labels are Spanish. | `tools/test_apply.py` |
| `tools/apply.py` | An English gloss after the same Spanish word, `**Depuración** (Debugging)`, is dropped. A word in parentheses in running text (`(Meetings)`, `(Meetings, ...)`, `(otra vez Meetings)`) follows the map; `(Coding, Learning)` and code spans stay. | The program prints the Spanish word, so the gloss and the English word in parentheses were wrong. | `tools/test_apply.py` |
| `tools/apply.py` | The fence pass accepts the ed buffer line (`Meetings 15\|(15 x)` and the second column of a listing), the JSON `"category":"..."` and a trace line after `(`, `: ` or before `.`. | Copied output of the localized entries. | `tools/test_apply.py` |
| `tools/invariants.py` | I11 maps the English DNT category words of the msgstr to the Spanish ones before it compares with the catalog. The masked helper writes the Spanish catalog names over the placeholders. | The catalog paragraph is Spanish since c09. | `tools/test_invariants.py` |
| `tools/invariants.py` | I13 skips a line of `translation/category-english-allow.txt`. | A guide may show the English output of a frozen family and Spanish output of a localized one. | `tools/test_invariants.py` |
| `tools/segment.py` | A segment with only a Spanish category word and numbers is not a translatable segment, like the English DNT word. | Table rows of numbers and a category word broke I2. | `tools/test_segment.py` |

| `tools/apply.py`, `tools/test_apply.py` | The identity check strips the declared edition blocks before it compares. The test `Identity.test_every_authored_file` reads the pinned English text, not the Spanish working file. | The test failed at the start of this step for `lessons/book/VERSIONS.md`: the anchors of edition blocks are English segment ids, so a Spanish file and an inserted block can never match. | `tools/test_apply.py` |

## Known failures that this step did not cause

- None left in `verify --fast`.

## Allow list note

The 4 allow lines of the C# guide are prose lines. Check E09 blanks the code spans before it compares a prose line, so the spans are blanks in those keys.
