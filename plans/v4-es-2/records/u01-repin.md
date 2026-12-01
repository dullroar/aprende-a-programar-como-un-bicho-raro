# Record of step u01-repin

old-pin: 48a4429c0a22b2aac628b256a50c07d1816bcb80
new-pin: b5fd037486b2045c829d3a2bbe414d3c3b352223
changed-units: 193
reused-units: 2986
English-book-version: v5 (was v4)

## What the numbers mean

- A unit is one PO segment (one paragraph, list item, table row or diagram label).
- `changed-units: 193` is 192 PO segments with new English text plus 1 code comment (`src/awk/timecards.awk`, line 37). Each was written in Spanish by hand and fed through `tools/translate.py --drafts`. No model backend was called.
- `reused-units: 2986` is the number of PO segments whose English text did not change. Their Spanish stays byte for byte. The ids of these segments changed because the id holds the position in the file. The tool `tools/impact.py` counts section units, not PO segments, and gives 270 to translate (about 150 of them are English plan files) and 1092 to reuse. The two counts use different units.
- One reused segment was also edited: `CONTRIBUTING.md` segment 1 lost its extra sentence that pointed to `TRADUCTORIO.md`. The new English text has its own pointer (segment 3), so the old sentence broke the link check I4.
- 9 of the 192 segments are written but still marked `fuzzy` in the PO, so the Markdown shows the English there. See "Open items".

## Changed files

PO files (58, all under `translation/po/`, each with its Markdown file):

- `CONTRIBUTING.md` -> `CONTRIBUTING.md`
- `README.md` -> `README.md`
- `docs/curriculum.md` -> `docs/plan-de-estudios.md`
- `lessons/book/VERSIONS.md` -> `lessons/book/VERSIONS.md`
- `lessons/cs-source/chapters/01-reading-an-adversarial-program.md` -> `lessons/cs-source/chapters/01-reading-an-adversarial-program.md`
- `lessons/cs-source/chapters/02-what-counts-as-a-machine.md` -> `lessons/cs-source/chapters/02-what-counts-as-a-machine.md`
- `lessons/cs-source/chapters/03-control-flow-and-continuations.md` -> `lessons/cs-source/chapters/03-control-flow-and-continuations.md`
- `lessons/cs-source/chapters/04-evaluation-and-demand.md` -> `lessons/cs-source/chapters/04-evaluation-and-demand.md`
- `lessons/cs-source/chapters/05-formal-languages-as-computational-substrates.md` -> `lessons/cs-source/chapters/05-formal-languages-as-computational-substrates.md`
- `lessons/cs-source/chapters/06-state-beyond-variables.md` -> `lessons/cs-source/chapters/06-state-beyond-variables.md`
- `lessons/cs-source/chapters/07-effects-errors-and-commitment.md` -> `lessons/cs-source/chapters/07-effects-errors-and-commitment.md`
- `lessons/cs-source/chapters/08-abstraction-leaks-and-implementation-dependence.md` -> `lessons/cs-source/chapters/08-abstraction-leaks-and-implementation-dependence.md`
- `lessons/cs-source/chapters/09-comparative-case-studies.md` -> `lessons/cs-source/chapters/09-comparative-case-studies.md`
- `lessons/cs-source/chapters/10-events-callbacks-and-reactive-control-flow.md` -> `lessons/cs-source/chapters/10-events-callbacks-and-reactive-control-flow.md`
- `lessons/cs-source/concepts/compiler-optimization.md` -> `lessons/cs-source/concepts/compiler-optimization.md`
- `lessons/cs-source/concepts/event-loop.md` -> `lessons/cs-source/concepts/event-loop.md`
- `lessons/cs-source/concepts/monoid-and-fold.md` -> `lessons/cs-source/concepts/monoid-and-fold.md`
- `lessons/cs-source/concepts/program-counter.md` -> `lessons/cs-source/concepts/program-counter.md`
- `lessons/cs-source/concepts/referential-transparency.md` -> `lessons/cs-source/concepts/referential-transparency.md`
- `lessons/cs-source/concepts/scope-and-binding.md` -> `lessons/cs-source/concepts/scope-and-binding.md`
- `lessons/curriculum/front-matter.md` -> `lessons/plan-de-estudios/preliminares.md`
- `lessons/front-matter.md` -> `lessons/preliminares.md`
- `lessons/goals.md` -> `lessons/objetivos.md`
- `lessons/intro.md` -> `lessons/introduccion.md`
- `lessons/languages/apl.md` -> `lessons/lenguajes/apl.md`
- `lessons/languages/awk.md` -> `lessons/lenguajes/awk.md`
- `lessons/languages/cobol.md` -> `lessons/lenguajes/cobol.md`
- `lessons/languages/csharp-linq-xaml.md` -> `lessons/lenguajes/csharp-linq-xaml.md`
- `lessons/languages/editors.md` -> `lessons/lenguajes/editores.md`
- `lessons/languages/find.md` -> `lessons/lenguajes/find.md`
- `lessons/languages/forth.md` -> `lessons/lenguajes/forth.md`
- `lessons/languages/haskell.md` -> `lessons/lenguajes/haskell.md`
- `lessons/languages/javascript.md` -> `lessons/lenguajes/javascript.md`
- `lessons/languages/lisp.md` -> `lessons/lenguajes/lisp.md`
- `lessons/languages/m4.md` -> `lessons/lenguajes/m4.md`
- `lessons/languages/make-cmake.md` -> `lessons/lenguajes/make-cmake.md`
- `lessons/languages/regex.md` -> `lessons/lenguajes/regex.md`
- `lessons/languages/tar.md` -> `lessons/lenguajes/tar.md`
- `lessons/languages/tcl.md` -> `lessons/lenguajes/tcl.md`
- `lessons/patterns.md` -> `lessons/patrones.md`
- `lessons/study-guides/concepts/comparative-machine-design.md` -> `lessons/guias-de-estudio/conceptos/diseno-comparativo-de-maquinas.md`
- `lessons/study-guides/concepts/evaluation-demand-and-laziness.md` -> `lessons/guias-de-estudio/conceptos/evaluacion-demanda-y-pereza.md`
- `lessons/study-guides/concepts/formal-languages-and-weird-machines.md` -> `lessons/guias-de-estudio/conceptos/lenguajes-formales-y-maquinas-raras.md`
- `lessons/study-guides/concepts/portability-abstraction-and-cost.md` -> `lessons/guias-de-estudio/conceptos/portabilidad-abstraccion-y-costo.md`
- `lessons/study-guides/concepts/state-and-control-beyond-variables.md` -> `lessons/guias-de-estudio/conceptos/estado-y-control-mas-alla-de-las-variables.md`
- `lessons/study-guides/front-matter.md` -> `lessons/guias-de-estudio/preliminares.md`
- `lessons/study-guides/languages/apl.md` -> `lessons/guias-de-estudio/lenguajes/apl.md`
- `lessons/study-guides/languages/forth.md` -> `lessons/guias-de-estudio/lenguajes/forth.md`
- `lessons/study-guides/languages/tcl.md` -> `lessons/guias-de-estudio/lenguajes/tcl.md`
- `src/JavaChallenge1/README.md` -> `src/JavaChallenge1/README.md`
- `src/KotlinChallenge1/README.md` -> `src/KotlinChallenge1/README.md`
- `src/LinqChallenge1/README.md` -> `src/LinqChallenge1/README.md`
- `src/LinqChallenge2/README.md` -> `src/LinqChallenge2/README.md`
- `src/ModernChallenge1/README.md` -> `src/ModernChallenge1/README.md`
- `src/PythonChallenge1/README.md` -> `src/PythonChallenge1/README.md`
- `src/forth/README.md` -> `src/forth/README.md`
- `src/regex-pcre2/README.md` -> `src/regex-pcre2/README.md`
- `src/tcl-weird/README.md` -> `src/tcl-weird/README.md`

Other files changed:

- `translation/source.json` (the pin), `translation/locked-code.sha256`, `translation/localized-code.sha256`, `translation/manifest.json`, `translation/anchors.json`, `translation/source-issues.md` (37 rows now `fixed-upstream (b5fd037)`), `translation/ledger/v4-es.0-rc1.jsonl` and `.notes.jsonl` (192 new rows).
- `src/awk/timecards.awk` and `translation/po/code/src/awk/timecards.awk.po` (comment on line 37, applied with `tools/loc_apply.py`; the oracle for `src/awk` gave PASS).
- `lessons/book/metadata.yaml`, `lessons/guias-de-estudio/metadata.yaml`, `lessons/plan-de-estudios/metadata.yaml` (v5, date 2026-11-30), `lessons/book/test_repo_links.py` (literal title v5), `lessons/book/link-hosts.txt` (four new hosts of the graduate track).
- `lessons/book/__pycache__/build.cpython-312.pyc` removed (the English repository no longer tracks it).
- Generated Spanish pages rebuilt with `build.py --generate` (language `es`): `lessons/informatica/*.md`, `lessons/lenguajes/*.md`, `lessons/objetivos.md`, `lessons/patrones.md`.

## English files that are not part of the edition

The English tree at the new pin adds `plans/archive/es-review-upstream/**`, `scripts/prit-*.sh`, `scripts/prit-lib.sh`, `.agents/skills/prit/**`, `.claude/skills/prit/**` and `docs/prit.md`. They are the English repository's own plan and tooling. The edition has its own `plans/`, `scripts/`, `.agents/`, `.claude/` and `docs/prit.md` from the template. They were not imported and not translated. The manifest was built from the English tree without them. The PDF and EPUB files of the English tree were not imported either. The English `.gitignore` change (ignore `__pycache__/` and `*.pyc`) was not applied, because `.gitignore` is not in the `touches` of this step. `TRANSLATING.md` is new in the English tree; the edition already owns its own `TRANSLATING.md` and `TRADUCTORIO.md`. They were not changed (see "Open items").

## Open items

Closed on 2026-11-30 (session 10, after the plan added `translation/exception-register.jsonl`, `translation/source-map.jsonl` and `loop/CONFIG.yaml` to `touches`):

- `loop/CONFIG.yaml` now holds the new pin. `python3 tools/lock_code.py --verify` reports no problem.
- Register: the 42 old waivers were re-keyed in place (same row, new segment id; no dead row remains). The 9 segments were waived with `tools/waive_po.py` (14 new rows, one for each invariant). No fuzzy segment is left. The PO files were applied again, `BOOK_LANG=es python3 -B lessons/book/build.py --generate` runs without a problem, and `src/ModernChallenge1/README.md` and the copyright pages are Spanish. The copyright page of the book is translated, and the study-guides copyright page keeps the English license text, as at the old pin.
- `translation/source-map.jsonl` was rebuilt with `tools/impact.py --build` (English tree at the new pin without the plan and tooling files); `translation/manifest.json` came from the same run.
- `python3 -I tools/verify.py --fast` on all changed files shows no finding that the old-pin baseline did not show.

Still open (owned by step c04, not changed here):

1. `python3 tools/pathmap.py --check` fails before and after this step: `TRADUCTORIO.md` and `TRANSLATING.md` have no row in `translation/path-names.es.yaml`. The path map still lists the removed `.pyc` file.
2. `python3 -I tools/anchors.py --check` fails before and after this step on `TRADUCTORIO.md`, and now also on `TRANSLATING.md` (10 headings in English, 9 in the edition's copy). `translation/anchors.json` was generated with both files left out.
3. `TRANSLATING.md`, `TRADUCTORIO.md` and `.gitignore` were not changed. `CONTRIBUTING.md` points to `TRANSLATING.md`, as the English text does.
4. `edition_label` in `translation/source.json` is `v4-es.0-rc1`. It names an edition release candidate, not the English book version, so it was not changed.
5. The reused Spanish text still has the findings of the decisions of plan v4-es-2 that the steps `c*` fix (for example `función de devolución de llamada`, `en local`, `Rarezas`).
