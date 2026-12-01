# Record of step u01-repin

old-pin: b5fd037486b2045c829d3a2bbe414d3c3b352223
new-pin: 17b5785d1d43c4e10f8ec55412597ecb57667e19
English-book-version: v6 (was v5)
changed-units: 46
translated-units: 40
replaced-units: 3
authored-by-hand-units: 3
reused-units: 8927
waivers-rekeyed: 21
waivers-added: 1
fuzzy-left: 0

## What the numbers mean

- A unit is one PO segment (one paragraph, list item, table row, table of HTML lines or diagram label). The corpus has 8973 segments in the PO files of Markdown files.
- `changed-units: 46` is the number of segments whose English text is new at the new pin (19 PO files changed).
- `translated-units: 40`: written in Spanish by hand and fed through `tools/translate.py --drafts` (provider name `anthropic/claude-sonnet-5-5`, no model backend called). 36 were accepted at once. 4 were needs-revision (three license or rubric segments with recorded waivers, one comma rule that was fixed by rewording, one heading `v6` set with `tools/waive_po.py`). No fuzzy segment is left.
- `replaced-units: 3`: the three Spanish paragraphs of the English source that point to this edition (book, guides, course document). The edition prints a block in their place (see "The pointer paragraph"). Their `msgstr` stays empty on purpose.
- `authored-by-hand-units: 3`: the three segments of the root `README.md` that changed. The edition writes that file by hand (`translation/edition-authored.yaml`). Its PO file is a record only; it was filled with the same Spanish.
- `reused-units: 8927`: all other segments. Their Spanish stays byte for byte. 1424 of them are in the 19 changed files and got a new segment id (the id holds the position): `tools` re-keyed them by matching the English text. The rest are in files that did not change.
- `waivers-rekeyed: 21`: 17 rows moved to the new id of the same English text, 4 rows followed a segment whose English text changed slightly (the MIT license pages of the book and the guides, and the rubric sentence). One row was added (EXC-625, the heading `v6`, as EXC-596 does for `v5`).

## Changed English files

The English commit changes 59 files. Not taken into the edition: the English plan files (`plans/archive/bow/**`), the PDF and EPUB files, and `TRANSLATING.md` as a copy (see below). The others:

PO files with new text (all under `translation/po/`):

- `README.md` (edition-authored), `docs/curriculum.md`, `lessons/README.md`, `lessons/intro.md`, `lessons/problems-overcome.md`
- `lessons/front-matter.md`, `lessons/curriculum/front-matter.md`, `lessons/study-guides/front-matter.md`
- `lessons/book/README.md`, `lessons/book/VERSIONS.md`
- `lessons/cs-source/chapters/10-events-callbacks-and-reactive-control-flow.md` (the generated chapter `lessons/informatica/10-...` follows)
- `lessons/languages/javascript.md`, `lessons/languages/regex.md`
- `lessons/study-guides/concepts/formal-languages-and-weird-machines.md`, `reading-adversarial-programs.md`, `state-and-control-beyond-variables.md`
- `lessons/study-guides/languages/cobol.md`, `csharp-linq-xaml-and-ports.md`, `make-and-cmake.md`
- `lessons/study-guides/README.md`: the English text did not change, but the Spanish chapter numbers of the table (column "Book chapters") changed back to the English ones (see "Edition corrections that the English now has").

Tooling files (take the English logic, keep the edition's differences):

- `lessons/book/build.py`: merged with `git merge-file` (old English, edition, new English). New: `PARTS`, `MAPS`, `UNNUMBERED_EN`, `part_titles()`, `printed_numbers()`, `outline()`, `print_outline()`, `part_heading()`, `--outline`, and the marking in `prepare_document`. Edition differences: the file names are the English names and `cs.P()` gives this edition's names; the part titles and two words of `--outline` come from the locale catalog (`outline.*`); `front_html` puts a Markdown note into the section before it (see "Tool changes").
- `lessons/programa-del-curso/build.py` (English `lessons/curriculum/build.py`): the check of `Cap. N` uses `printed_numbers()` of the book build, with the catalog label.
- `lessons/book/test_curriculum.py`, `lessons/book/test_pdf_lint.py`: merged. `lessons/book/test_study_guides.py`: the English change is not needed (the edition test edits the title in any language).
- `lessons/book/test_outline.py`, `lessons/book/test_chapter_references.py`: new English tests, taken with this edition's file names (`cs.P`) and the Spanish part titles and the label `Cap.`. Both are rows in `translation/tooling-allowlist.txt`.
- `lessons/book/book.css`: copied (the English change adds the style of the part title and of the pointer section).
- `lessons/book/metadata.yaml`, `lessons/programa-del-curso/metadata.yaml`, `lessons/guias-de-estudio/metadata.yaml`, `lessons/book/test_repo_links.py`: v6 (decision D3).
- `src/regex-pcre2/timecards.c`: one English comment changed. The family is frozen, so the file is imported as it is. `translation/locked-code.sha256` has its new hash.

## The pointer paragraph (item 3 of the step)

Mechanism chosen: a declared replacement in `translation/edition-blocks.yaml` (a new entry field `replaces`), and no waiver on a `msgstr`.

Why not the English text in the `msgstr`: the segment is HTML. Its tags are placeholders that the tools restore from the English source. The `href` would point to the Spanish PDF, and `lang="es"` would stay on English text. Decision D1 asks for the English addresses. The `msgstr` cannot carry them.

How it works:

- An edition block with `replaces: <segment id>` (instead of `after:`) takes the place of that English segment. `tools/apply.py` does not print the segment (whatever its `msgstr` is) and prints the block lines there. The `msgstr` stays empty.
- `tools/edition_blocks.py strip_blocks()` gives the English lines of the replaced segment back, so every check that compares the finished file with the English text works as before. `check_po` and `translate.py` skip a replaced segment (no "untranslated" finding, nothing to translate).
- The three blocks: `pointer-book` (`lessons/front-matter.md`, segment `s-9d92aedf63ea-0002`), `pointer-guides` (`lessons/study-guides/front-matter.md`, `s-ee6adb9a8883-0002`), `pointer-course` (`lessons/curriculum/front-matter.md`, `s-b3ed3a95c3d6-0001`). Each block is the English paragraph of D1 as one `<section class="otheredition" lang="en">` (class and style from the English `book.css`). `lang="en"` is true for the text.
- The fourth place is the root `README.md`, which the edition writes by hand: the D1 paragraph `d01-readme` is directly after the line with the count of challenges and its comment. The Spanish credit sentence ("Esta es la edición en español de ...") stays.
- No Spanish paragraph "¿Prefieres leer en español?" is printed. The word of that paragraph is also not in `lessons/book/VERSIONS.md` (the English line that quotes it was written in other words).

The check exceptions are exact:

- The build check `foreign_repo_links` (a Spanish book must not link to the English repository) allows exactly the four URLs of D1. The URLs are the catalog value `identity.pointer_urls` (a string of four exact URLs; `en.yaml` has the four Spanish-edition URLs). A longer or different URL is still reported.
- New check E18 of `tools/edition_checks.py`: each of the four texts occurs once, with the exact text of D1 (the test compares the check with the `d01-...` lines of the decision record), the README one in its place, the three HTML ones in `<section class="otheredition" lang="en">`; the Spanish pointer occurs nowhere; the English pointer occurs only at the four places.
- No other check had to change: no existing check forbids English prose in the README or in the front matter pages.
- Tests: `tools/test_edition_blocks.py` (classes `Replace`, `ReplaceShape`), `tools/test_edition_checks.py` (E18, fixtures in `tools/fixtures/edition/E18`), `tools/test_translate.py` (a replaced segment is not exported), `lessons/book/test_repo_links.py` (the four URLs pass, a longer one fails), `lessons/book/test_outline.py` (`FrontMatter`).

## The outline (item 4)

`env BOOK_LANG=es PYTHONDONTWRITEBYTECODE=1 python3 -B lessons/book/build.py --outline` prints the Spanish outline. The numbers are the same as in `translation/work/upstream/outline-en.txt`. The part names are decision D2 and live in `lessons/book/locale/es.yaml` (`outline.part_1` to `outline.part_4`), with the English mirror in `en.yaml`.

```
Parte I: Conceptos        sin número | Por concepto de informática (mapa)   ; 1 a 10: concept chapters 01 to 10
Parte II: Lenguajes       sin número | Por lenguaje (mapa)                  ; 11 APL, 12 AWK, 13 C#/LINQ/XAML, 14 COBOL, 15 ed y Ex, 16 Common Lisp,
                                                                              17 find, 18 Forth, 19 Haskell, 20 JavaScript, 21 m4, 22 GNU Make y CMake,
                                                                              23 Expresiones regulares, 24 tar, 25 Tcl
Parte III: Patrones y problemas  sin número | Por patrón de solución (mapa) ; 26 Problemas superados, 27 Problemas de bloqueo
Parte IV: Práctica        28 Ejercicios, 29 Solucionario
inicio y final            sin número: Introducción, Por objetivo, Índice
```

(The command prints one line for each of the 34 files: part, number or `sin número`, title, source file.)

## Edition corrections that the English now has (item 5)

- The chapter table of the guides (`lessons/guias-de-estudio/README.md`, column "Book chapters"): the earlier plan wrote the old printed numbers (4, 5, 6, 9, 7, 8, 10, 11, 13, 12). The English table (1, 2, 3, 6, 4, 5, 7, 8, 10, 9) is now right under the new numbers. The eight `msgstr` follow the English numbers.
- The rubric sentence: "cinco dimensiones marcadas con B, ... hasta 10 puntos" (the English now says five dimensions and 10 points).
- The assurance labels: the XAML `ObjectDataProvider` row and the GNU Make remake row say `garantizado` everywhere (lesson and guides). The sentence "El truco es el uso ..." follows the English.
- The cross-reference sentences of chapter 10: "una corrutina (mira ...)" and "una clausura (mira ...)".
- The sentence on the PCRE2 JIT, the `for` initializer of JavaScript and C#, and "tres sustratos".
- The week table of the course document: the numbers of `Cap.` and the section numbers 9.11 and 9.12 follow the English. The guide of week 1 is named as in the English.
- `lessons/book/test_curriculum.py`: the fixture takes the first concept chapter and its printed number from the outline (the map before it has no number).

## Version (item 6)

v6 in: the metadata of the three documents, the title page, the copyright pages, `VERSIONS.md` (new section `v6` with its Spanish text; the line of the edition block that names the followed English version now says v6 and stands under the v6 section), the credit blocks, `lessons/book/test_repo_links.py`, and the root README sentence on the versions.

## Source issues (item 7)

`translation/source-issues.md`: SI-040 to SI-048 are `fixed-upstream (17b5785)`. SI-007 and SI-027 stay `open` (the English did not change those lines).

## Other files

- `README.md` (authored): the D1 paragraph, the v6 sentence, the sentence on the four parts. `edition_authored.py --accept README.md` was run.
- `TRANSLATING.md` and `TRADUCTORIO.md`: the two new English sections for translators (the pointer paragraph and the outline), as English text in `TRANSLATING.md` and in Spanish in `TRADUCTORIO.md`.
- `translation/edition-blocks.yaml`: anchors re-keyed (credit and license blocks, the VERSIONS line); three new `replaces` entries.
- `translation/exception-register.jsonl`: see the counts above.
- `translation/anchors.json`, `translation/path-map.yaml`, `translation/path-map-report.md` (two new test files), `translation/manifest.json` and `translation/source-map.jsonl` (rebuilt with `tools/impact.py --build` on the English tree at the new pin without `plans/`, `.agents/`, `.claude/`, `scripts/prit*` and `docs/prit.md`), `translation/locked-code.sha256`, `translation/ledger/v4-es.0-rc1.jsonl` and `.notes.jsonl` (40 new rows), `translation/source.json` and `loop/CONFIG.yaml` (the pin).
- Generated pages rebuilt with `build.py --generate` (language `es`): `lessons/informatica/10-...`, `lessons/lenguajes/*.md`, `lessons/patrones.md`, `lessons/objetivos.md`, `lessons/indice.md`.

## Tool changes (item "list each tool change")

1. `tools/edition_blocks.py`: the entry field `replaces`, `replaced_ids()`, `english_lines()`; `strip_blocks()` gives the English segment back; `problems_for()` checks the new field. Reason: the pointer paragraph (see above).
2. `tools/segment.py` (`Segmentation.reassemble(..., replace=)`), `tools/apply.py` (passes the replacement), `tools/invariants.py` (`check_po` skips a replaced segment; `check_files` hands the English text to `strip_blocks`), `tools/translate.py` (a replaced segment is not exported or translated). Same reason.
3. `tools/edition_checks.py`: new check E18 (the four pointer paragraphs, exact). Fixtures `tools/fixtures/edition/E18/{pass,fail}`.
4. `lessons/book/build.py` `front_html()`: a Markdown note (the credit and the license note) goes into the section before it, whatever section follows. Reason: the pointer section now comes after the notes. Before, only a note after the last section was handled.
5. `lessons/book/repo_links.py`: `foreign_repo_links()` allows the exact URLs of `identity.pointer_urls`. Locale catalog keys: `identity.pointer_urls` and `outline.*` in `en.yaml` and `es.yaml`.
6. Tests: see the list under "The pointer paragraph". `translation/tooling-allowlist.txt` has two new rows (`test_outline.py`, `test_chapter_references.py`).

No check was relaxed or disabled.

## Commands

The order of the first repin: pin and import (`lock_code.py --write`, `inventory.py`, `git merge-file` for the tooling files), re-key the PO files by the English text (a scratch script outside the repository, with `apply.new_po`), the Spanish text through `translate.py --drafts`, `apply.py FILE --write`, then `anchors.py --generate`, `apply.py --relink --write`, `build.py --generate` (always last, because `--relink` writes the English text of a generated page), `anchors.py --generate`, `impact.py --build`.

## Open items

- The three PDFs and the EPUB files are not rebuilt here (step `b01-rebuild`). The root PDF and EPUB files still show v5.
- Every chapter reference in running text is checked in depth by step `a01-outline-es`. This step changed the references that the English changed and the 18 table rows that `test_chapter_references.py` finds.
- `lessons/book/test_document_links.py` has two errors that exist before this step (it looks for English headings in the answer key). Not changed.
- The workflow `.github/workflows/pdf-release-gate.yml` is outside `touches`. The English plan said it needs the line `python lessons/book/test_outline.py` (and the new `test_chapter_references.py`). Someone must add them there.
