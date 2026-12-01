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

## Open items (need a file outside `touches`, or the owner)

1. **Exception register.** `translation/exception-register.jsonl` is not in the `touches` of this step, so it was not changed. Two things are needed.

   a. A waiver row is keyed by the segment id, and the id holds the position. The new English text inserted segments, so 42 old waivers no longer match. Append these 42 lines unchanged (they are the old rows with the new ids; ids EXC-595 to EXC-636). In a scratch copy, this makes `verify --fast` on all changed files show no finding that the baseline at the old pin did not already show.

   b. Nine new segments are translated but kept `fuzzy`, because the check I7, I9 or I12 gives a false positive (a verb such as `states` or `builds` read as the noun, the English MIT license wording, and the label `v5`). Run `python3 -I tools/waive_po.py PO u01-repin RULES.json` once for each invariant listed (it clears the flag and appends the rows). Then run the regeneration (`apply.py` through the scratch script of `memory/po-edits-and-waivers.md`) for the nine files and `BOOK_LANG=es python3 -B lessons/book/build.py --generate`. Until then `build.py --generate` stops with "src/ModernChallenge1/README.md ... Qué muestra" and the copyright page of the book shows the English license text.

   Waivers (PO, segment, invariants, reason):

   - `translation/po/lessons/book/VERSIONS.md.po`, `s-5ba6c1338d34-0004`, I7: 'states' is the verb (declarar, to declare), not the noun 'state' (estado).
   - `translation/po/lessons/book/VERSIONS.md.po`, `s-ee8616502dd0-0002`, TRANSLATE: The heading 'v5' names the book version. It is a label and stays 'v5' as 'v4' and 'v3' do.
   - `translation/po/lessons/cs-source/chapters/01-reading-an-adversarial-program.md.po`, `s-518d122d714f-0006`, I7: 'state what the stunt costs' uses the verb (decir, to say), not the noun 'state' (estado).
   - `translation/po/lessons/front-matter.md.po`, `s-64c1fd02217f-0001`, I7, I7: 'IN NO EVENT' and 'ANY CLAIM' belong to the wording of the MIT license; 'EN NINGÚN CASO' and 'RECLAMACIÓN' are the legal Spanish, not the glossary terms event and claim.
   - `translation/po/lessons/study-guides/front-matter.md.po`, `s-e5aad20b832e-0001`, I7, I7, I7, I9, I12: The segment keeps the English MIT license text on the copyright page (legal wording, as in the study guides before the pin move); the title and credit lines are Spanish.
   - `translation/po/lessons/study-guides/languages/apl.md.po`, `s-4b7e14a7478a-0024`, I7: 'builds' is a verb (construye, to construct text), not the noun 'build' (compilación).
   - `translation/po/src/JavaChallenge1/README.md.po`, `s-c1d8ba5254f6-0046`, I7: 'builds the window' is a verb (construye, to create), not the noun 'build' (compilación).
   - `translation/po/src/ModernChallenge1/README.md.po`, `s-69e1769bdaaa-0027`, I7: 'builds and shows the window' is a verb (crea, to create), not the noun 'build' (compilación).
   - `translation/po/src/ModernChallenge1/README.md.po`, `s-2294b559dc19-0033`, I7: 'builds every piece of state' is a verb (construye, to create), not the noun 'build' (compilación).

   Rows to append for 1a:

```jsonl
{"id":"EXC-595","segment":"s-5312daf6a7d1-0003","invariant":"I7","reason":"'pull request' is the GitHub term for a proposed change, not the demand-driven 'pull' of the glossary entry; rendered 'solicitud de cambios (pull request)'. Re-keyed from EXC-493: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-596","segment":"s-cc5dd9c4b3b2-0008","invariant":"I7","reason":"English 'build' is a verb here (compile or construct), not the noun 'compilación'; the glossary rendering applies to the noun. Re-keyed from EXC-494: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-597","segment":"s-acb8429b4da8-0010","invariant":"I7","reason":"'Windows Sandbox' is a product name and stays literal; the generic sandbox is glossed in the first segment that names it. Re-keyed from EXC-495: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-598","segment":"s-422414b67837-0011","invariant":"I7","reason":"'pull request' is the GitHub term for a proposed change, not the demand-driven 'pull' of the glossary entry; rendered 'solicitud de cambios (pull request)'. 'Windows Sandbox' is a product name and stays literal; the generic sandbox is glossed in the first segment that names it. Re-keyed from EXC-496: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-599","segment":"s-8996e850c89b-0012","invariant":"I7","reason":"English 'build' is a verb here (compile or construct), not the noun 'compilación'; the glossary rendering applies to the noun. Re-keyed from EXC-497: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-600","segment":"s-a8aad10b81f7-0013","invariant":"I7","reason":"'Windows Sandbox' is a product name and stays literal; the generic sandbox is glossed in the first segment that names it. Re-keyed from EXC-498: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-601","segment":"s-d6fd2db55cc4-0024","invariant":"I7","reason":"'pull request' is the GitHub term for a proposed change, not the demand-driven 'pull' of the glossary entry; rendered 'solicitud de cambios (pull request)'. Re-keyed from EXC-499: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-602","segment":"s-962c84be2213-0038","invariant":"I7","reason":"'pull request' is the GitHub term for a proposed change, not the demand-driven 'pull' of the glossary entry; rendered 'solicitud de cambios (pull request)'. Re-keyed from EXC-500: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-603","segment":"s-76fdb6695f84-0040","invariant":"I7","reason":"'statement' is the ordinary English noun (an assertion), not the programming 'sentencia'. Re-keyed from EXC-501: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-604","segment":"s-6fd96fd952f5-0066","invariant":"I7","reason":"'pull request' is the GitHub term for a proposed change, not the demand-driven 'pull' of the glossary entry; rendered 'solicitud de cambios (pull request)'. English 'build' is a verb here (compile or construct), not the noun 'compilación'; the glossary rendering applies to the noun. Re-keyed from EXC-502: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-605","segment":"s-48331de6f77a-0068","invariant":"I7","reason":"'pull request' is the GitHub term for a proposed change, not the demand-driven 'pull' of the glossary entry; rendered 'solicitud de cambios (pull request)'. Re-keyed from EXC-503: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-606","segment":"s-31cf039c8754-0069","invariant":"I7","reason":"'pull request' is the GitHub term for a proposed change, not the demand-driven 'pull' of the glossary entry; rendered 'solicitud de cambios (pull request)'. Re-keyed from EXC-504: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-607","segment":"s-8ffeaa69724f-0070","invariant":"I7","reason":"'Windows Sandbox' is a product name and stays literal; the generic sandbox is glossed in the first segment that names it. Re-keyed from EXC-505: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-608","segment":"s-57fdd24a5268-0073","invariant":"I7","reason":"'pull request' is the GitHub term for a proposed change, not the demand-driven 'pull' of the glossary entry; rendered 'solicitud de cambios (pull request)'. Re-keyed from EXC-506: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-609","segment":"s-8f93b9f61614-0119","invariant":"I7","reason":"'State when you would use it' is the verb (indicar, to say), not the noun 'state' (estado). Re-keyed from EXC-011: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-610","segment":"s-085950519a5d-0136","invariant":"I7","reason":"'did not state' is the verb (indicar, to say), not the noun 'state' (estado). Re-keyed from EXC-012: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-611","segment":"s-b073f6c68ef8-0138","invariant":"I7","reason":"The English heading 'Scope' names what the document covers, not lexical binding; glossary decision C (review-decisions-2026-11-20 Part C) assigns alcance to that sense and ambito to binding. The scope-coverage term carries a parenthesized en, so I7 cannot tell the senses apart. Re-keyed from EXC-082: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-612","segment":"s-8e38a1ea5c68-0008","invariant":"TRANSLATE","reason":"v4 is an edition number and stays as the heading Re-keyed from EXC-288: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-613","segment":"s-e0d2747b9ab7-0020","invariant":"TRANSLATE","reason":"v3 is an edition number and stays as the heading Re-keyed from EXC-289: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-614","segment":"s-4c1397e4ee6f-0027","invariant":"I7","reason":"The occurrence of 'card' belongs to the literal event identifier card-created or card-saved. Neither identifier may be translated. Re-keyed from EXC-223: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-615","segment":"s-e69868ea2ef7-0030","invariant":"I7","reason":"The occurrence of 'card' belongs to the literal event identifier card-created or card-saved. Neither identifier may be translated. Re-keyed from EXC-224: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-616","segment":"s-59e6f88635ba-0031","invariant":"I7","reason":"The occurrence of 'card' belongs to the literal event identifier card-created or card-saved. Neither identifier may be translated. Re-keyed from EXC-225: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-617","segment":"s-528800cd5b54-0033","invariant":"I7","reason":"The occurrence of 'card' belongs to the literal event identifier card-created or card-saved. Neither identifier may be translated. Re-keyed from EXC-226: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-618","segment":"s-75754c602534-0034","invariant":"I7","reason":"The occurrence of 'card' belongs to the literal event identifier card-created or card-saved. Neither identifier may be translated. Re-keyed from EXC-227: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-619","segment":"s-35cb0c0d64f4-0007","invariant":"I7","reason":"'entry' in the English segment refers to the weird entry (entrada rara); 'registro' here is the awk record (the thing the loop reads), not a ledger entry. Re-keyed from EXC-380: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-620","segment":"s-971e3ad80ea0-0016","invariant":"I7","reason":"Build here means construct a window at runtime, not compile; construye preserves the verb. Re-keyed from EXC-428: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-621","segment":"s-31647e0aaf4e-0036","invariant":"I21","reason":"SaveChanges is preserved inside the protected code placeholder; the checker cannot see it in the masked target. Re-keyed from EXC-429: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-622","segment":"s-dd6d6037b099-0037","invariant":"I21","reason":"SelectMany is preserved inside a protected code placeholder; the checker cannot see it in the masked target. Re-keyed from EXC-430: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-623","segment":"s-920459831906-0038","invariant":"I7","reason":"Build means construct the window at runtime, not compilation; construye preserves the verb. Re-keyed from EXC-431: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-624","segment":"s-1967b7982af5-0039","invariant":"I21","reason":"Aggregate is preserved inside the protected code placeholder; the checker cannot see it in the masked target. Re-keyed from EXC-432: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-625","segment":"s-0d7e13605312-0012","invariant":"I7","reason":"The source uses build as a verb meaning construct data; the glossary term compilación denotes a software build and does not apply. Re-keyed from EXC-433: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-626","segment":"s-2062846e4955-0038","invariant":"I22","reason":"The range describes the numeric result of a Forth random expression; the English gives no unit, and this is not the card-hours rule. Re-keyed from EXC-450: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-627","segment":"s-5360790f71a3-0020","invariant":"I7","reason":"'builds the state' is the verb 'construye', not the noun 'build' (compilación); see glossary note and EXC-027. Re-keyed from EXC-451: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-628","segment":"s-f0710b47523a-0013","invariant":"I7","reason":"The English verb builds means constructs a SQL script, not a software compilation; construye preserves the intended sense. Re-keyed from EXC-444: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-629","segment":"s-7cc0d617130c-0024","invariant":"I7","reason":"The verb builds describes constructing a circular list, not software compilation; construye preserves the meaning. Re-keyed from EXC-445: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-630","segment":"s-36a23cc3fe8c-0007","invariant":"TRANSLATE","reason":"GNU Make is the unchanged product name and the entire heading. Re-keyed from EXC-447: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-631","segment":"s-f52a4910bed0-0035","invariant":"I7","reason":"English 'builds' means constructs the regex subject and pattern, not a software compilation; construye preserves the verb's meaning. Re-keyed from EXC-448: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-632","segment":"s-f4d65de2a65f-0041","invariant":"I7","reason":"The word condición translates condition, not state; estado correctly translates state in the same segment. Re-keyed from EXC-449: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-633","segment":"s-54b5664f5c87-0051","invariant":"TRANSLATE","reason":"GNU sed is the unchanged product name and must remain in English. Re-keyed from EXC-452: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-634","segment":"s-312f4619ed92-0075","invariant":"I7","reason":"Here build means constructing SQL text, not the noun compilation; construyen preserves the verb's meaning. Re-keyed from EXC-453: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-635","segment":"s-a4f6a78a8d4a-0035","invariant":"I7","reason":"'in step' is an idiom meaning synchronized, not the noun step; sincronizados preserves the meaning. Re-keyed from EXC-455: the segment moved when the English pin moved.","task":"u01-repin"}
{"id":"EXC-636","segment":"s-236ade4aa777-0023","invariant":"I7","reason":"The source uses builds as a verb for constructing a Tcl procedure from a database row, not the noun build or compilación. Re-keyed from EXC-456: the segment moved when the English pin moved.","task":"u01-repin"}
```

2. **Tool configuration.** `loop/CONFIG.yaml` still holds `english_commit: 48a4429...` and is not in `touches`. Every tool in `tools/` reads the pin from that file. Set it to `b5fd037486b2045c829d3a2bbe414d3c3b352223` (one line). All checks of this step were run with that value in the working tree, then it was restored. Until it is changed, `python3 tools/lock_code.py --verify` reports two problems (it still reads the English tree at the old pin).
3. **Source map.** `translation/source-map.jsonl` is not in `touches`. `python3 tools/impact.py --build --en TREE --es .` rewrites it and `translation/manifest.json` together. Run it with the English tree at the new pin without the files listed above, then commit the result.
4. **Path map.** `python3 tools/pathmap.py --check` fails before and after this step, because `TRADUCTORIO.md` and `TRANSLATING.md` have no row in `translation/path-names.es.yaml` (not in `touches`). The path map still lists the removed `.pyc` file.
5. **Anchors check.** `python3 -I tools/anchors.py --check` fails before and after this step on `TRADUCTORIO.md` ("not in the English commit"). It also fails on `TRANSLATING.md` now: the English file has 10 headings and the edition's own copy has 9. `translation/anchors.json` was generated with both files left out (same scope as before the step).
6. **`TRANSLATING.md`.** The new English file starts with a paragraph that credits the Spanish edition, and has one more heading than the edition's copy. The edition's `TRANSLATING.md` and `TRADUCTORIO.md` are not in `touches` and were not changed. `CONTRIBUTING.md` now points to `TRANSLATING.md`, as the English text does.
7. **Edition label.** `edition_label` in `translation/source.json` is `v4-es.0-rc1`. It names a release candidate of the edition, not the English book version, so it was not changed.
8. **Old text still in the reused segments.** The reused Spanish has the findings of the decisions of plan v4-es-2 that the steps `c*` fix (for example `función de devolución de llamada`, `en local`, `Rarezas`). They were not touched, so each sentence is edited once.
