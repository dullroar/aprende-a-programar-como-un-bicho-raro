# Record of step 03a-term-rule: the callback rule for code-facing text

Owner decision: Jim chose "English first in code" on 2026-12-03, after he read the pilot (records/02-pilot.md). The pilot recommended Spanish first. The owner chose English first for code-facing text. The editor wrote the detailed rule below from that choice. The owner can change it before step 04a starts.

approved-on: 2026-12-03

## The rule (D3b, a scoped exception to D3)

D3 stays in force for all text outside the code-facing scope. D3b adds an exception for code-facing text only.

**Code-facing scope (by file).** These files are code-facing:

- `src/*/README.md` (the page of each program)
- `lessons/lenguajes/*.md` (the language pages)
- `lessons/guias-de-estudio/lenguajes/*.md` (the language study guides)

All other files keep D3: the concept chapters (`lessons/informatica/`, `lessons/cs-source/`), the concept guides, the indexes, `lessons/exercises.md`, `lessons/respuestas.md`, `docs/programa-del-curso.md`, `README.md` and the copyright pages.

**Form in code-facing files.**

| Item | Rule |
| --- | --- |
| Lead term | *callback*, in italics, masculine: *el callback*, *los callbacks*, *un callback*. |
| First use in each file | *callback* (retrollamada), in plain italics, followed by the short definition when the file explains the term. (Amended 2026-12-03 in step 04a: the first draft said bold italics, but invariant I11 counts bold italics as an extra bold span. Check E21 accepts both forms.) |
| After the first use | *callback* only. Do not use "retrollamada" again in that file, except in a link text or a file name. |
| Pronouns and agreement | Masculine: "*el callback* que registraste… lo llama…". Check each changed sentence for agreement. |
| Literal tokens | Unchanged: `addEventListener`, `on`, `emit`, API names, code, output and file names. |
| Headings, anchors and file names | Do not change file names or path names. Change a heading only if it is inside a code-facing file. Then run the anchor and link workflow. |

**Short definition (all files, both rules).** The current definition in `lessons/cs-source/concepts/callback.md` says the code is called "después". That is wrong for synchronous callbacks. Use this definition at each place that defines the term:

> una función que le pasas a otro código para que la llame cuando corresponda. Quien la llama decide cuándo y cuántas veces.
>
> (a function that you pass to other code so that it calls it when appropriate. The caller decides when and how many times.)

In a code-facing file, the gender changes: "un *callback* es una función que le pasas a otro código para que la llame cuando corresponda".

**Memory aid.** Use the aid only once, at the first use in `lessons/cs-source/concepts/callback.md`, in this form: "…te la llama de vuelta, enseguida o más tarde, una vez o muchas." Do not use "llamar de vuelta" or "llamada de vuelta" as a term anywhere.

## Example (code-facing)

Spanish:

> Un *callback* (retrollamada) es una función que le pasas a otro código para que la llame cuando corresponda. Registrar un oyente con `on` solo guarda *el callback*. Quien lo llama es el `EventEmitter`, cada vez que se emite ese evento con `emit`.

English back-translation:

> A *callback* (retrollamada) is a function that you pass to other code so that it calls it when appropriate. Registering a listener with `on` only stores the callback. The one that calls it is the `EventEmitter`, each time that event is emitted with `emit`.

## Why this scope

- A reader of a program page or a language page looks at code, API docs and error text. There, the English word matches what they will search for. This is the reader's point G1.
- A file-level scope can be checked by a script. A rule like "a paragraph next to code" cannot be checked.
- The concept chapters teach the idea in Spanish. D3 already gives the English word on first use there.

## Effects (step 04a does them)

The glossary (`translation/glossary.es.yaml`, entry `callback`) bans the word "callback" in all prose, and invariant I7 enforces the ban. Step 04a must scope that ban to non-code-facing files, add an edition check for the D3b form, and update `translation/decisions.md`, `translation/house-style.es.md` and `guia-de-estilo.md` in the same change.

Ask R1 in the short reread (step 05) whether the code-facing form is easier to follow. If R1 disagrees, return to this record.
