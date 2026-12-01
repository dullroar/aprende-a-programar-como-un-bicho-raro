# Record: c23-pdf-findings

Date: 2026-12-01.

hashes-equal: yes
open-high: 0

Two builds ran into two scratch folders outside the repository (Spanish locale, the method of `b01-rebuild.md`). The six files are byte-equal. The first build was copied to the root. The PDF lint gave 0 errors. The book PDF has the same 3 advisory warnings as in b01 (PDF-006 on pages 165 and 166, PDF-009 on page 201).

| File | SHA-256 |
| --- | --- |
| `aprende-a-programar-como-un-bicho-raro.pdf` | `6f36b91b3dc7346337bedb7bde025c495f856d0b06ae0a3f85d437ab9c6fbbad` |
| `aprende-a-programar-como-un-bicho-raro.epub` | `a7043a5054af50da57aae17bfceb9272a6cde2968ff9155431b8115a1b5172eb` |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf` | `9e1a405abb56a53e5fd72f7d470c9a51fc2b45444accfd8352462980c1cbb369` |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.epub` | `2252652cbb11c47ab4e31eac95cc76b11d225070b0f0d2f75fc0e25dd9132a1f` |
| `programa-del-curso.pdf` | `2842039044bba296a03ba0111b0b5d68a8a3be6aae5428a70557192d3ac7be77` |
| `programa-del-curso.epub` | `0f27cf2f7e29bcf07ec6b195c540c5085ba377092dcd2b168367a4271d40ee8e` |

## Findings

| ID | Class | Result | What changed, where, or why not |
| --- | --- | --- | --- |
| F1 | medium | corrected | The credit and the license note print as formatted text. `lessons/book/build.py` (`front_html`) turns the Markdown paragraphs after the last `</section>` of the front matter into HTML paragraphs. |
| F2 | medium | corrected | The sentence about the binding license is said once. It is in the license note. The credit blocks of the book and of the guides in `translation/edition-blocks.yaml` no longer repeat it. The course document has no license note, so its credit keeps the sentence. |
| F3 | medium | corrected | `front_html` puts the paragraphs inside the last section. This is the copyright page for the book and the guides, and the title page for the course document. The credit is on page 2 (book, guides) and page 1 (course) and not on the contents page. Style: `.edition-note` in `lessons/book/book.es.css`. |
| F4 | high | corrected | The generated tables showed the raw frontmatter values (`eager`, `lazy`, `deferred`, and also `idiomatic`, `weird`, `port`). `lessons/book/cs.py` now maps them through new catalog words `cs.evaluation.*` and `cs.kind.*` (`locale/es.yaml`, `locale/en.yaml`): inmediata, perezosa, diferida, reescritura, búsqueda, declarativa; idiomático, raro, adaptación. The English words stay in the frontmatter and in the code. Test `test_enum_values_in_tables_show_the_spanish_term` replaces the old test that wanted English. No other table cell with an English prose word was found in the concept sources. |
| F5 | high | corrected | The lessons of ed, Haskell, Lisp and tar now say `Reuniones`, `Programación` and so on. Cause: the four files were not on `translation/part2/category-localized-prose.txt`. They are now (`lessons/languages/editors.md`, `haskell.md`, `lisp.md`, `tar.md`), and `tools/apply.py` rewrote them. The C# guide (frozen family ModernChallenge1) says the Spanish names and quotes the English word that the program prints, with one note sentence. The standard paragraph for that guide changed in `lessons/book/study_guides.py` and in check I11 (`tools/invariants.py`). The guide table of the trace keeps the English output, under the existing note. |
| F6 | medium | corrected | Backticks and asterisks removed from Mermaid labels and captions: `around`, `or`, `MainLoop.run`, `find`, `-exec`, `(*fold*)`, `*a*`. Sources: the PO files of `src/lisp-weird`, `src/RustChallenge1`, `src/find-posix`, `src/LinqChallenge1`, `src/regex-dotnet` and the guides. The asterisks of `*sql*` stay: they are the name of a Lisp variable. The `accDescr` text is not printed, so its `*commit*` stays. I searched all Markdown files for labels with these marks. |
| F7 | high | not a defect, hardened | The glyph U+2395 is in the embedded subset of `DejaVu Sans Mono` on book page 205 (read with `pymupdf` and `fontTools`: `uni2395`). Every APL glyph that the entries use is in `DejaVu Sans Mono`. The quad is a box by design. All 57 uses in the book PDF are in the mono font. As a safeguard, `book.es.css` adds `DejaVu Sans Mono` as a fallback to the text and heading fonts. The CI package is `fonts-dejavu-core`; the workflow is not changed. |
| F8 | medium | corrected | 22 comments that the book wrote are Spanish now. They are on `translation/fence-comments.json` and in the lessons (exercises, respuestas, awk, apl, lisp, cs-source chapter 10 and closure, and the generated pages). Not changed: program output in `text` blocks and comments of the guides that the programs print (`# PUNCH had 5 OR methods ...`, tcl and make notes). Comments in `SANDBOX-SETUP.md`, `CONTRIBUTING.md` and `lessons/book/README.md` are tool documents, not teaching code: not changed. No comment of a localized family was found in English. |
| F9 | medium | corrected | The first use of `DEMO ONLY` says (en español, "solo demostración") once in each document: `lessons/intro.md`, the first guide (C#), `docs/curriculum.md` (PO files). |
| F10 | low | corrected | "(Más una cola de pulso.)" is now "(Además, un fragmento final que marca el pulso.)" (regex lesson). |
| F11 | medium | checked | Step c22 did the rename. The README links to `programa-del-curso` resolve (check E02 and the link checks pass). |
| F12 | not a defect | no change | Decision D7 is the subtitle of the book. The study guides and the course document keep their own subtitle lines. |
| F13 | low | left | A frame line touches a label. The text is readable. The fix needs a diagram layout change that is not worth the risk. |
| F14 | low | corrected in part | The diagram label "Miembros de un archivo tar: ..." starts with a capital letter. The blank space at the end of page 11 is layout and stays. |
| F15 | low | corrected | The word "conocimiento" in front of the label "aprovechado por accidente" is removed (portability guide). |
| F16 | low | left | `thunks` and `callouts` are accepted tool terms. A gloss adds a long sentence that breaks the sentence limit. Left for step v01. |
| F17 | low | no change needed | The decided wordings are already at the source: "SQLite es pura plomería." in `src/tar-gnu/README.md` and "Pst, oye, tú" in the root `README.md`. They are in no PDF because the documents do not include these files. |

## Tool and check changes, with tests

- Check E09 (`tools/edition_checks.py`) did not see the lines because `scan()` blanks inline code spans, and the lessons of the four families were not on the localized list. E09 now reads the code spans of lesson files. Test: `test_e09_reads_code_spans_of_lesson_files` (fixture `tools/fixtures/edition/E09/span`). Allow list: the frozen C# guide lines are listed with a reason in `translation/category-english-allow.txt`.
- Check E13 did not see the lines because it skipped `text` blocks and blocks without a language, looked only at lines that start with a comment mark, needed three English stop words, and did not read the guides. E13 now reads trailing comments, APL `⍝` and `<-` notes in output blocks (the `#` lines of output stay exempt), uses a longer word list with a minimum of two, and reads the guides. Test: `test_e13_sees_trailing_comments_and_notes` (fixture `tools/fixtures/edition/E13/trailing`).
- Check I11 and the study-guide lint accept the frozen-guide form of the standard paragraph.
- `lessons/book/test_cs.py`: the enum test changed (F4).

## Checks run

- `python3 -I tools/edition_checks.py`: all 14 pass.
- `python3 -I tools/verify.py --fast`: OK.
- `python3 -m unittest discover -s tools -p 'test_*.py'`: 3 failures that also occur on the base commit (`test_code_inventory` locked paths, two `test_glossary_check` path-word tests). They are not caused by this step.
- `lessons/book/test_cs.py`: 3 failures that also occurred before the step (checked on the stashed tree).
