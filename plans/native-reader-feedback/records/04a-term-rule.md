# Record of step 04a-term-rule: apply D3b and fix the callback definition

Date: 2026-12-03. Editor: Claude. Rule source: `records/03a-term-rule.md` (approved, not reopened). Reader: R1.

## Result

All content, rule and tool changes are done and committed. The gate passes (see "Final gate"). The first run in this worktree failed only on I23, because the Mermaid CLI was missing here.

## Rule files

- `translation/decisions.md`: dated entry for D3b.
- `translation/glossary.es.yaml`, entry `callback`: new `def`; new key `scoped_forms` (form `callback`, three code-facing globs, Spanish working paths); the bare word stays in `banned` for all other files. Comment and `note` updated.
- `translation/house-style.es.md`: section 2.2 and the term table point to D3b; new section 2.3.
- `guia-de-estilo.md`: one sentence added through the PO of `house-style.md` (`translation/po/house-style.md.po`).
- `translation/edition-terms.yaml`: no change. Its callback rows ban only "función de devolución de llamada".

## Tools

| File | Change |
| --- | --- |
| `tools/glossary_check.py` | `glob_regex`, `path_in_scope`, `scoped_forms`; `check` validates `scoped_forms`. The path-name ban is not changed: "callback" is still banned in file and folder names. |
| `tools/invariants.py` | `Context.scoped`; `scoped_allowed`; in I7, a scoped form counts as an approved rendering and is removed from the banned list only for a file that matches the globs. Every other banned form and every other file are unchanged. |
| `tools/edition_checks.py` | New check E21 (see below). |
| `tools/test_glossary_check.py` | 4 new tests (real entry, globs, malformed `scoped_forms`). |
| `tools/test_invariants.py` | 4 new I7 tests (allowed in scope, not elsewhere, other bans stay, ban elsewhere still fires). |
| `tools/test_edition_checks.py` | E21 test, scope test, list test changed from 20 to 21 checks. |
| `tools/fixtures/edition/E21/{pass,fail}` | New fixtures. |

**E21 design.** The check reads the globs from the `callback` entry of the glossary (one source of truth). For each corpus file that matches, it reads the prose: no front matter, no code block, no code span, no link text or destination, no URL, and no generated block. Then:

1. Each "callback" must be inside an emphasis span (`*el callback*` counts).
2. The first "callback" must be inside `*callback* (retrollamada)` or `***callback*** (retrollamada)`. A plural is allowed.
3. "retrollamada" may appear once, inside that gloss. Any other "retrollamada" in prose fails.

A file with no "callback" and no "retrollamada" has no finding. A tree with no glossary has no scope and no finding.

## Definition sites changed (approved definition)

- `lessons/cs-source/concepts/callback.md` (via its PO): new definition and the memory aid once, in the approved form ("te la llama de vuelta, enseguida o más tarde, una vez o muchas"). The name is explained as *call* (llamar) and *back* (de vuelta). "llamar de vuelta" is not used as a term. The second paragraph (synchronous and asynchronous) is unchanged. `lessons/informatica/10-eventos-retrollamadas-y-flujo-de-control-reactivo.md` was regenerated.
- `translation/edition-blocks.yaml` and `docs/programa-del-curso.md` (the one-sentence definition under the course table).
- `lessons/guias-de-estudio/conceptos/eventos-retrollamadas-y-control-reactivo.md` (glossary row, via PO).
- `lessons/problemas-superados.md` (one clause, via PO).
- `translation/humor-register.jsonl`, row H089: its recorded Spanish text now equals the new paragraph. Without this, `test_humor_register` failed.

## Code-facing files changed (lines changed; each through the PO msgstr)

| File | Lines |
| --- | --- |
| `src/javascript/README.md` | 3 (accDescr, diagram label, definition bullet) |
| `src/javascript-weird/README.md` | 3 |
| `src/javascript-events/README.md` | 2 |
| `src/RustChallenge1/README.md` | 2 |
| `src/tar-gnu-weird/README.md` | 7 |
| `lessons/lenguajes/javascript.md` | 4 (2 PO lines, 2 regenerated: accDescr and label) |
| `lessons/lenguajes/tar.md` | 2 (1 PO line, 1 regenerated copy of the tar-gnu-weird paragraph) |
| `lessons/guias-de-estudio/lenguajes/javascript.md` | 7 |
| `lessons/guias-de-estudio/lenguajes/tar.md` | 10 |
| `lessons/guias-de-estudio/lenguajes/tcl.md` | 1 |
| `lessons/guias-de-estudio/lenguajes/motores-de-regex-y-sed.md` | 1 |
| `lessons/guias-de-estudio/lenguajes/csharp-linq-xaml-y-adaptaciones.md` | 1 |

The corresponding POs are under `translation/po/`. `translation/po/src/javascript-weird/README.md.po` was not in the form that polib writes. Saving it normalised the wrapping of about 40 diff lines (format only, no text).

Method: a scratch script (outside the repository) set the msgstr with polib, applied the PO to the English text, and patched only the changed lines of the working file. Then `build.py --generate` (Spanish) regenerated the copies. Before the edits, `--generate` produced no change.

## Uses of "retrollamada" that remain in the code-facing files

Only the first-use gloss "*callback* (retrollamada)" (one per file) and link text: "Eventos, retrollamadas y flujo de control reactivo", "Guía de estudio de eventos, retrollamadas y control reactivo", "Retrollamadas" (chapter title anchors). E21 passes on the real tree. Language pages `tcl.md`, `regex.md` and `csharp-linq-xaml.md` have only link text.

## Judgment calls

1. **First use is plain italics.** The record of 03a writes `***callback***`. Invariant I11 counts bold-italic as one more bold span than the English source. All ten affected segments failed I11. I did not change I11. The book uses `*callback* (retrollamada)`. E21 accepts both forms.
2. **Scoped I7 ban.** The bare word "callback" in I7 did not fire in practice when the English source also holds "callback" (a banned form counts only if it is absent from the English). The scope change is still needed for the "must be rendered" part of I7: a segment with *callback* and no "retrollamada" would fail. The scope applies to both parts.
3. **Generated blocks.** A language page copies README text into generated blocks, and the copy holds its own gloss. E21 skips generated blocks. A page can therefore show the gloss twice (once in its own prose, once in the copy). `lessons/lenguajes/tar.md` is an example.
4. **Diagram labels.** The two labels and the two accDescr that said "la retrollamada del temporizador" now say "el callback del temporizador" (no italics are possible in a label). They are inside fences, so E21 does not read them. The Mermaid render check could not run here.
5. **Definitions inside the code-facing files.** Where a file had a "después" or "más tarde" definition, it now has the approved one: `src/javascript/README.md`, `src/javascript-weird/README.md`, `src/javascript-events/README.md`, `src/tar-gnu-weird/README.md` (and its copy in `lessons/lenguajes/tar.md`). In `src/RustChallenge1/README.md` the existing clause "una función que GTK llama cuando necesita dibujar" stays: it describes this program and is true. In the events README the gloss sits at the first use (line 147). I did not add the events sentence of the record ("Registrar un oyente con `on` solo guarda *el callback*…"), because the English source has no such sentence. The program is consistent with it: `emit` calls the listeners at once, in the same turn.
6. **Chapter 10 line "registra retrollamadas (*callbacks*), funciones que se ejecutan cuando llega un evento"** is in the concept chapter (outside the code-facing scope). It is about event-driven programs, not a definition, so I left it.
7. **Bold lead-ins.** "**Otras entradas con *callbacks*.**" replaces "**Retrollamadas en otras entradas.**"; "**Hilos y *callbacks* (retrollamadas).**" carries the gloss in the plural.

## Commands and results

- `python3 -I tools/test_edition_checks.py`: OK.
- `python3 -I tools/test_invariants.py`: OK (159 tests).
- `python3 -I tools/test_glossary_check.py`: OK (31 tests).
- `python3 -I tools/glossary_check.py`: OK (234 terms).
- `python3 -I tools/edition_checks.py`: E01 to E21 all ok.
- `python3 -I tools/lock_code.py --verify`: ok.
- `python3 scripts/secret_guard.py --tracked`: 0 findings. `git diff --check`: clean.
- `python3 -I tools/test_humor_register.py`: OK after the H089 change.

## Gate

`python3 -I tools/verify.py --fast --since 9e29d9ee` reports only I23 findings: "Mermaid CLI is not installed". The worktree has no `lessons/book/diagrams/node_modules`. Every file with a diagram fails the same way, also on files that this step did not change (for example `docs/curriculum.md` before the first edit). I did not copy `node_modules` into the worktree. Adding the main checkout's `.bin` to PATH is not enough: the renderer cannot find `puppeteer`. No other finding is left in that run.

These tests fail in this worktree for reasons that do not come from this step: `test_negative` and `test_breakage_pilot` (their control run fails on I23; one copy is stale for the phase label), `test_code_inventory` (the `src/RustChallenge1/Cargo.lock` hash differs from the inventory; `lock_code --verify` passes).

## Follow-up edits (coordinator, 2026-12-03)

- `src/tar-gnu-weird/README.md` and its copy in `lessons/lenguajes/tar.md`: "Aquí la llama tar." became "Aquí ese otro código es tar." (the full sentence: "Los pulsos son llamadas a un *callback* (retrollamada): una función que le pasas a otro código para que la llame cuando corresponda. Aquí ese otro código es tar.").
- The bold lead "**Hilos y *callbacks* (retrollamadas).**" is in the C# guide (`lessons/guias-de-estudio/lenguajes/csharp-linq-xaml-y-adaptaciones.md`), not the tar guide. The gloss stays in the lead. That bullet is the only prose use of the term in the file, so a gloss in running prose would need a new sentence that the English source does not have.
- The first-use form is plain italics `*callback* (retrollamada)` because of I11 (the owner was informed by the plan manager).
- The diagram labels were verified by the I23 render in the gate run with `node_modules` linked in.
- `test_negative` also fails on the unchanged base (pre-existing).

## Final gate

Run with the main checkout's `node_modules` linked at `lessons/book/diagrams/node_modules` (untracked, ignored). Result in `evidence` of the step file.
