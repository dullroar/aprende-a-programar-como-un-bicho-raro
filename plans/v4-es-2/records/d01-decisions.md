# Decisions for the Spanish edition (step d01)

The owner fills this file. Each decision has a recommended answer already written on its `dNN-...:` line.
Change the line if you want another answer. Then write the date on the last line (`approved-on: 2026-12-01`).
The agents read the `dNN-...:` lines. They do not read the explanations.

Each Spanish wording has a back-translation in English in parentheses.

## D1. The acronym BICHO and the five phase names

Today: "Bicho raro, Interpreta, Camino indirecto, Hallazgos y Octetos" (Weirdo, Interprets, Indirect path, Findings and Octets).
Problem: "Interpreta" is a verb among nouns. "Hallazgos" does not fit its phase question "What survives the failure?".
Recommended: "Bicho raro, Impulso, Camino indirecto, Huellas y Octetos" (Weirdo, Drive, Indirect path, Traces and Octets).
"Impulso" answers "What makes it go forward?". "Huellas" (the traces that a run leaves) answers "What survives the failure?".
The joke line after the acronym, today "Claro que no." (Of course not.), becomes "Mentira, claro." (A lie, of course.).

d01-acronym: Bicho raro, Impulso, Camino indirecto, Huellas y Octetos
d01-acronym-aside: Mentira, claro.

## D2. The marker `DEMO ONLY`

It is program output. 562 places in the entries and every check script test for it.
Recommended: keep `DEMO ONLY` as a literal marker, and gloss it once in each document as "solo demostración".
Other answer: `localize` (print `SOLO DEMO` in the 30 localized families). That is a code change in each family with a new proof run, and the 10 frozen families would still print English.

d02-demo-only: keep

## D3. The word for "callback"

Today: "función de devolución de llamada" (96 uses, 5 words, in headings) and "retrollamada" (49 uses and 3 file names).
An earlier decision retired "retrollamada". The Spanish Wikipedia article and most Spanish textbooks use "retrollamada".
Recommended: "retrollamada", with "(*callback*)" on first use in each chapter. It is one word and it matches the file names.

d03-callback: retrollamada

## D4. The name of the course document

Today: "Plan de estudios" (that is the curriculum of a whole degree).
Recommended: "Programa del curso" (course syllabus). The file names change with it: `docs/programa-del-curso.md`, `programa-del-curso.pdf`, `programa-del-curso.epub`, `lessons/programa-del-curso/`.
Other answer: `keep`.

d04-course-name: Programa del curso

## D5. Links to the Spanish Wikipedia

192 links have a Spanish title and open an English Wikipedia page.
Recommended: allow the host `es.wikipedia.org` (and the `es` pages of MDN). Link to the Spanish article when one exists. Keep the English link, marked "(en inglés)", when none exists.
This adds a host to `lessons/book/link-hosts.txt`. Your link policy asks for your approval of a new host.

d05-es-wikipedia: yes

## D6. The credit to the English source

Recommended text for the copyright page of all three documents:
"Edición en español de *Learn Programming the Weird Way!* (v4), de Jim Lehmer y Ken Astl. Traducción y adaptación hechas con modelos de lenguaje y revisadas por personas. El texto vinculante de la licencia es el archivo `LICENSE`, en inglés."
(Spanish edition of *Learn Programming the Weird Way!* (v4), by Jim Lehmer and Ken Astl. Translation and adaptation made with language models and reviewed by people. The binding text of the license is the file `LICENSE`, in English.)
Change the sentence about models if you want a different statement. Write `none` to print no statement about how the translation was made.
The words "y revisadas por personas" are true only after a native reader has read the edition (step z01). Step c02 prints the sentence without those four words. Step z01 adds them when the reader has finished.

d06-credit: Edición en español de *Learn Programming the Weird Way!* (v4), de Jim Lehmer y Ken Astl. Traducción y adaptación hechas con modelos de lenguaje y revisadas por personas. El texto vinculante de la licencia es el archivo `LICENSE`, en inglés.

## D7. The subtitle

Four forms exist today. Two of them say "Funciones" (functions), which is wrong for "language features".
Recommended, everywhere: "Programas que no deberías escribir. Características de los lenguajes que sí deberías entender."
(Programs that you should not write. Features of the languages that you should understand.)

d07-subtitle: Programas que no deberías escribir. Características de los lenguajes que sí deberías entender.

## D8. "bicho" as the house word for "bug"

The text already says "bicho" for "bug" 14 times. It is never introduced.
Recommended: keep it, and add one sentence to the introduction. The English has no such sentence.
"En este libro, un *bug* es un bicho. El bicho raro eres tú." (In this book, a bug is a "bicho". The weird one is you.)
Other answer: `no` (then "bicho" becomes "error" in technical prose).

d08-bicho-house-word: yes

## D9. One name for the discipline

Today: "informática" (55), "ciencias de la computación" (26).
Recommended: "informática" for the discipline, everywhere. It is the name of the folder and of 10 of the 15 lesson headings. "Cómputo" stays for the act of computing.

d09-discipline: informática

## D10. Humor wordings

Recommended changes. Write `yes`, `no`, or a list of the letters that you accept.

- a. "Contempla la monstruosidad" becomes "Contempla el engendro" (Behold the abomination; "engendro" is a misbegotten creature, shorter and funnier). 21 headings.
- b. "Haz esto en producción y estás despedido" becomes "Haz esto en producción y te despiden" (Do this in production and they fire you; the natural way to say the threat). 21 headings.
- c. "SQLite se encarga de cómo viaja el dato." becomes "SQLite es pura plomería." (SQLite is pure plumbing; the English is "SQLite is plumbing." and the present text lost the joke).
- d. "Letra pequeña, pero honesta" becomes "Letra chica, pero honesta" (Latin American form of "fine print").
- e. "Psst, oye, chico" becomes "Pst, oye, tú" (Psst, hey, you).

d10-humor: yes

## D11. Card categories in the 10 frozen families

Those families print the English words and cannot be changed safely.
Recommended: the prose always uses the Spanish words. Where the text shows the literal output of a frozen family, it keeps the English output and the first such place in each chapter says: "Esta entrada imprime las categorías en inglés." (This entry prints the categories in English.)

d11-frozen-categories: spanish-prose-with-note

## D12. File names that a student sees, and the scaffolding in the root

Recommended: (a) rename `lessons/exercises.md` to `lessons/ejercicios.md`, `SANDBOX-SETUP.md` to `ENTORNO-AISLADO.md`, and `docs/running-with-gradle.md` to `docs/ejecutar-con-gradle.md`, if no frozen file needs the old name. (b) Move `SYNTHESIZED-TRANSLATION-PLAN-es-bicho-raro.md`, `TRANSLATING.md`, `TRADUCTORIO.md` and `ralph-kit-es/` under `translation/`.
Write `yes`, `no`, `a` or `b`.

d12-renames: yes

## Approval

approved-on: 2026-11-30
