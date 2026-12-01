# v01 cold read: record

reader-model: claude-opus-5-5 (Claude Opus 5.5)
date: 2026-12-01
pages-read: programa-del-curso.pdf: 1-12 (all pages)
pages-read: aprende-a-programar-como-un-bicho-raro.pdf: 1-61 (front matter, contents, chapters 1 to 5); 238-251 (two lessons in full: COBOL, and ed y Ex); every third page of the rest: 63, 66, ..., 237 and 252, 255, ..., 414 (each page number that divides by 3)
pages-read: aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf: 1-21 (front matter, contents, introduction, concept guide "lectura de programas adversariales"); 38-50 (language guide COBOL); 64-74 (language guide Forth); 182-190 (concept guide "estado y control más allá de las variables"); every third page of the rest: 24, 27, ..., 36; 51, 54, ..., 63; 75, 78, ..., 180; 192, 195, ..., 243
findings: review/cold-read-2026-12-01.md

## Method

- The reader converted each PDF with `pdftotext -layout` into a scratch folder outside the repository, and read the text in parts.
- The reader used the Spanish brief of the step file. The reader did not read the plan, the decision records, the other records or the review files.
- For each technical error and each text-or-output mismatch, the reader compared the page with the English source at the matching commit (PDFs and Markdown). The note of each finding says "Spanish side at fault" or "Both".
- For three findings the reader also compared the text with the program source in `src/` (CR-02, CR-03, CR-04).
- The reader changed no text of the book, the guides or the course document.

## Counts

Total findings: 66.

By severity:

| severity | count |
| --- | --- |
| high | 3 |
| medium | 21 |
| low | 42 |

By kind:

| kind | meaning | count |
| --- | --- | --- |
| 1 | sounds translated from English | 23 |
| 2 | different terms for one thing | 16 |
| 3 | technical error or step that cannot be followed | 12 |
| 4 | joke that does not work | 2 |
| 5 | English that should not be there | 9 |
| 6 | text and program output (or source) do not agree | 4 |

By kind and severity:

| kind | high | medium | low |
| --- | --- | --- | --- |
| 1 | 0 | 4 | 19 |
| 2 | 0 | 4 | 12 |
| 3 | 1 | 9 | 2 |
| 4 | 0 | 0 | 2 |
| 5 | 0 | 2 | 7 |
| 6 | 2 | 2 | 0 |

Fault for the kind 3 and kind 6 findings (16):

- Spanish side at fault: CR-02, CR-03, CR-04, CR-06, CR-07, CR-08, CR-09, CR-21, CR-35 (9).
- Both (the English source has the same problem): CR-01, CR-05, CR-12, CR-13, CR-14, CR-15, CR-48 (7). CR-14 and CR-15 need a check against the tool documentation before a change.

## Overall

### Book (aprende-a-programar-como-un-bicho-raro.pdf)

- Authored in Spanish: mostly yes. The concept chapters and the lessons read as competent Spanish. The weak points are a fixed "Úsalo cuando / Evítalo cuando" frame that sometimes says the opposite of the intent (CR-20), many short sentences with the same subject (CR-22), section titles pasted into sentences (CR-11), and English left in some figures, tables and the index (CR-16, CR-17, CR-37 to CR-41).
- Humor: alive. The step titles ("Contempla el engendro", "Haz esto en producción y te despiden"), "un bug es un bicho", the "calefactor carísimo" and "Letra chica, pero honesta" work in Spanish. The humor is in the openings and the headings; the middle of the concept chapters is dry, as in the English.
- Level: right for an advanced undergraduate or graduate survey. The machine, evaluation and formal-language chapters use correct terms (Chomsky hierarchy, Rice, Markov algorithms, weak head normal form, idempotence as f(f(s)) = f(s)). The numbers that the reader checked agree (COBOL headroom, Park-Miller with Schrage, tar ticks, Forth offsets, UTF-8 bytes of U+200B).
- Security and "no constraints": visible. Chapter 4 opens the book with the threat model, sandbox, least privilege, Trojan Source and capability. Each lesson has "Haz esto en producción y te despiden". The motto "NO HAY BLOQUEOS, SOLO FALTA IMAGINACIÓN" and the chapters "Problemas superados" and "Problemas de bloqueo" carry the "no constraints" theme.
- Flow: good inside the book. The index sorts accented letters at the end (CR-21), and some exercise titles differ from the answer key (CR-23).

### Study guides (aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf)

- Authored in Spanish: mostly yes, and the traces are clear. The text is plainer than the book. English pseudo-code and placeholders remain in a few places (CR-42).
- Humor: little, by design. The one joke in the introduction ("La B es recursiva") has no setup (CR-65).
- Level: right, and the strongest part for a graduate reader. Each guide asks for a prediction, a trace, a negative control and an assurance label. The worked traces agree with the book and with each other.
- Security and "no constraints": visible. The adversarial-reading guide is the security model for the rest, and the "Antes de empezar" section of each guide repeats the sandbox rule. Some assurance labels contradict the book (CR-12, CR-13); this matters because labeling is a graded skill.
- Flow: weaker than the book. The concept-guide table uses chapter numbers that are not the printed numbers (CR-05). Several cross-references use titles that do not exist (CR-24). The regex guide shows Spanish category names in code that prints English names (CR-02, CR-03, CR-04).

### Course document (programa-del-curso.pdf)

- Authored in Spanish: yes, with short, clear sentences. Small marks only (CR-47, CR-49).
- Humor: light and it works ("En los límites se esconden los bichos"); the BICHO explanation is a little long (CR-66).
- Level: right. It states a graduate route with primary sources (Dijkstra, Hughes, Gray, Bratus and others) and a rubric.
- Security and "no constraints": very visible. It has a security axis by week, a section on reading adversarial programs, and a section on thinking without the usual constraints.
- Flow: it maps weeks to book chapters (printed numbers) and to guides, and the mapping that the reader checked agrees with the book. Week 1 does not name its guide (CR-48). The rubric arithmetic is wrong in both languages (CR-01).
