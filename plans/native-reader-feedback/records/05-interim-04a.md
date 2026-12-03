# Record of step 05, interim check of the 04a changes

Date: 2026-12-03. Editor: Claude. Scope: print-layer check of the D3b changes (step 04a) before step 04 (the reader's notes) runs. This record is not the final verification. `records/05-verified.md` does not exist yet and the status of step 05 is unchanged. Reader: R1.

Base: the plan branch at `535c8df8`, with one fix (see "Defect fixed").

## Build

Scratch directory (outside the repository): `<repo-work>/native-reader-feedback/build-interim/` (`b1` build 1, `b2` build 2, `b3` guides after the fix). Tool venv: the main checkout `.venv/bin` on PATH. Each command ran from the worktree root with `BOOK_LANG=es` in the environment:

- `python3 -B lessons/book/build.py --artifacts-dir <scratch>/b1`
- `python3 -B lessons/guias-de-estudio/build.py --artifacts-dir <scratch>/b1`
- `python3 -B lessons/programa-del-curso/build.py --artifacts-dir <scratch>/b1`

The same three commands ran again into `b2`. The build writes its post-build PDF lint (`lessons/book/lint_pdf.py`, Spanish profile). I ran the lint on the book PDF again by hand with `--profile book`: same result.

The tracked PDFs and EPUBs in the repository root were not touched. `git status` was clean after both builds.

Build 1 equals build 2 for all six files (byte for byte). The hashes are before the fix:

| File | Pages | SHA-256 (b1 = b2) |
| --- | ---: | --- |
| `aprende-a-programar-como-un-bicho-raro.pdf` | 421 | `cb87764b60e60f78a02b82295618f2b205276bb695fbcfb3b93e870234afe759` |
| `aprende-a-programar-como-un-bicho-raro.epub` | n/a | `b253af1c32f8320201bba9b4802ddee3fb086be541637352417ffdd1781a7f90` |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf` | 245 | `6aa6af13c332bcfb8de0041fc1cba434ecc41ea142ad78a995a48462074a3ca4` |
| `aprende-a-programar-como-un-bicho-raro-guias-de-estudio.epub` | n/a | `fd3eb8cb502685b03781c5c1c6c889853961772f75590ba83d6ee394f64b1161` |
| `programa-del-curso.pdf` | 12 | `41a1379aeecf95ad8083282ce61f5c029622b2951d792dc941942d16fb78f4ee` |
| `programa-del-curso.epub` | n/a | `ecd85438208afa8e1db198f97067bf8dfaf0267779fcf3d895c764f7d1770d4b` |

After the fix, the guides PDF has 245 pages and SHA-256 `9c8eca202eea448b59b5a5ed64fb7bea0088bff140b9a78d03de108da4354f7b` (one build only; its EPUB and the other files were not rebuilt).

PDF lint results: book 0 errors, 7 warnings (advisory: PDF-009 sparse pages 25, 201, 204, 340, 371; PDF-006 pages 166 and 167, +5.43 pt past the right margin). Guides 0 errors, 0 warnings, sentinels 6/6. Course 0 errors, 0 warnings. The warnings are on pages that 04a did not change. The v4-es-2 build had similar advisory warnings.

Method for the page check: `pdftotext -layout` for the text and line breaks, PyMuPDF (`fitz`) for the font of each "callback" (italic or not), and `pdftoppm` at 80 dpi for the diagram pages.

## Changed passages in the rebuilt PDFs

Pages are PDF page numbers. B is the book (421 pages), G the study guides (245), C the course document (12).

| Passage | Where | Page |
| --- | --- | ---: |
| Definition, "10.10 Retrollamadas" (new definition and memory aid) | B | 194 |
| Definition in the glossary row, "Retrollamada" (guide 21) | G | 226 |
| One-sentence definition under the course table (closure and callback) | C | 8 |
| JavaScript page, bullet "Un turno es la unidad de planificación" (first use, gloss) | B | 288 |
| JavaScript page, bullet "Los errores suben por la pila de llamadas" | B | 288 |
| JavaScript page, diagram label "el callback del temporizador" | B | 289 |
| tar page, bullet "Si falla un *callback* (retrollamada)" (first use) | B | 328 |
| tar page, "Por qué importa este mecanismo" (generated copy of the README paragraph, second gloss) | B | 331 |
| "Problemas superados", `tar-gnu-weird` row (D3 file, gloss "retrollamada (callback)") | B | 355 |
| C# guide, lead "Hilos y callbacks (retrollamadas)" | G | 36 |
| Regex guide, "El diagrama de .NET no tiene ningún callback (retrollamada)" | G | 94 |
| JavaScript guide, diagram label "el callback del temporizador" | G | 117 |
| JavaScript guide, table row on `reduce` (first prose use, gloss) | G | 123 |
| JavaScript guide, "Una excepción lanzada en un callback programado" | G | 124 |
| JavaScript guide, "Fronteras de turno y reentrada" and "Otras entradas con callbacks" | G | 125 |
| Tcl guide, row "Costo" (gloss) | G | 154 |
| tar guide, goal 5 (first use, gloss) and "Límites del alcance" | G | 171 |
| tar guide, glossary row "Punto de control" | G | 172 |
| tar guide, "Qué se repite" | G | 173 |
| tar guide, "El segundo muestra un callback…" | G | 175 |
| tar guide, "tar es una fuente de eventos…" | G | 178 |
| tar guide, row "El estado de salida del callback se ignora" | G | 179 |
| tar guide, "Un callback invertido" | G | 180 |
| tar guide, answer to question 2 and question 4 ("Evidencia") | G | 181 |

## Checks

- **Italics.** All 44 prose uses of "callback" in the three PDFs are in an italic face (the book's serif oblique, bold oblique in bold leads). The only roman uses are the two diagram labels (no italics are possible in a label).
- **First-use gloss.** Every code-facing file has "callback (retrollamada)" at its first prose use: B 288 (JavaScript), B 328 (tar), G 36, 94, 123, 154, 171. No "retrollamada" follows in those files, except in link text (for example "Guía de estudio de eventos, retrollamadas y control reactivo") and chapter titles.
- **Hyphenation and line breaks.** No line in the three text extractions ends in a part of "callback" or "retrollamada", and none begins with a stray fragment. The word does not break.
- **Headings.** "10.10 Retrollamadas" and the lead-in headings are unchanged and do not break across a page. The bold lead "Hilos y callbacks (retrollamadas)." fits on one line block.
- **Links.** The build link check passes (`study guides: template, diagrams, links and index ok`, `curriculum: ... links ... ok`). I did not click links in the PDF.
- **Diagram labels.** On B 289 and G 117 the label "El bucle de eventos ejecuta el callback del temporizador: pulsa la línea DEMO ONLY" is in three lines, in a normal sans face, with no clipping. It is legible.
- **Duplicate gloss on the tar page.** Confirmed in B. The page gives the gloss at B 328 (a bullet, first use) and again at B 331 (the generated copy of the README paragraph "Los pulsos son llamadas a un *callback* (retrollamada)…"). This is the known effect of 04a judgment 3. It is not a defect of the build: the copy is generated and the README paragraph must keep its own gloss. It costs the reader one repeated gloss. Option for the owner: accept it, or place the definition sentence in the language page and drop the bullet gloss. I changed nothing.
- **Order on the JavaScript pages.** In B the gloss (288) comes before the diagram label (289). In G the diagram (117) comes before the first prose use (123, in a table row). The label cannot carry a gloss. I left it.
- **Agreement.** I read each changed sentence in the PDF text. One defect found (next section). The others agree: "Nadie lo espera", "nadie lo captura", "El del pulso", "un callback invertido", "el estado de salida del callback".

## Defect fixed

`lessons/guias-de-estudio/lenguajes/javascript.md` line 227 (G 123): "`Array.prototype.reduce` ejecuta el *callback* (retrollamada) para cada elemento presente… La entrada simple **la** llama en cada comprobación de la condición." The pronoun "la" referred to the feminine "retrollamada" before 04a. With the masculine *callback* it does not agree. Changed to "**lo** llama". I made the change by the PO workflow (msgstr in `translation/po/lessons/study-guides/languages/javascript.md.po`, same text in the guide; no other line). I kept the PO file's wrapping (a polib save re-wrapped 800 lines, so I patched the one line in text).

Re-ran after the fix: `tools/edition_checks.py` (E01 to E21 ok), `tools/test_edition_checks.py` ok, `tools/test_invariants.py` ok, `tools/lock_code.py --verify` ok, `tools/verify.py --fast --since 9e29d9ee` ok (26 checks, including I23 with `node_modules` linked), `scripts/secret_guard.py --tracked` 0 findings, `git diff --check` clean. I did not re-run `test_glossary_check.py` or the other tests of the 04a gate, because the change touches no glossary or tool file.

## Reread excerpt

`records/05-reread-excerpt.md`: three passages, old and new, in Spanish, with four questions. Sample 3 (the course paragraph) is marked "propuesta, aún no aplicada". The owner sends it to R1.

## Not verified

- No visual check of every changed page. I looked at the two diagram pages and read the text of the others.
- No second build of the study guides after the fix (one build only).
- EPUB output was hashed, not opened.
- The reader's marked PDFs and notes (step 04) are not in scope. Native reread result: pending.

## Plan manager decisions (2026-12-03)

- Duplicate gloss on the tar language page (book pages 328 and 331): accepted. The second gloss is in the generated copy of the tar-gnu-weird README, which must equal its source. The language page is a separate reading unit, and the README paragraph defines the term where it is used.
- JavaScript diagram label before the first prose use (guides pages 117 and 123): accepted. A diagram label cannot carry a gloss.
- The excerpt: "el texto de la izquierda" changed to "el texto actual" (the layout is not side by side), and "Hemos añadido" changed to "Agregamos" (es-419 prefers the simple past here).
