# Record of h01-harvest

## Inputs

- `review/findings-2026-11-24.jsonl`: present. It holds 79 findings. F001 to F033 were decided earlier (see `translation/review-decisions-2026-11-24-openai-batch.md`). F034 to F079 were open: 45 minor and 1 suggestion. This step decided all 46.
- Replies of wave W0 in the batch folder outside the repository: skipped. `tools/jury_ingest.py` reads reply files from `review/inbox/` and checks the quotes against `review/units.index.jsonl`. That index file is not present. The raw replies of the second model are API files, not reply files. The packets are older than the text, so the replies cannot be matched. No batch job was run.

## Method

Each finding was checked against the current Spanish file. The English source and the glossary (`translation/glossary.es.yaml`) and the style guide (`translation/house-style.es.md`) were used for the rule.
Fixes were made in the PO files. The Markdown of the three study guides and `src/xaml/README.md` was regenerated with `tools/apply.py --write`. `lessons/lenguajes/regex.md` and `lessons/lenguajes/find.md` hold generated diagram blocks, and `apply.py` and `apply.py --relink` reset those blocks to English. So the same one-line changes were made by hand in these two files, as in the earlier batch run. The anchors were regenerated (`anchors.py --generate`) and the four links to the changed heading were fixed by hand (`lessons/patrones.md` twice, `lessons/objetivos.md`, `src/regex-pcre2grep/README.md`). `anchors.py --check` passes.

## Count of decisions

| Decision | Count | Findings |
| --- | --- | --- |
| fixed | 6 | F034, F035, F040, F059, F069, F078 |
| stale | 9 | F036, F039, F046, F052, F053, F057, F058, F067, F068 |
| rejected | 19 | F037, F038, F043, F044, F047, F048, F049, F050, F051, F056, F060, F061, F065, F066, F070, F071, F072, F073, F079 |
| source-issue | 0 | none |
| needs-native | 12 | F041, F042, F045, F054, F055, F062, F063, F064, F074, F075, F076, F077 |

Total: 46.

## Fixed

- F034: "códigos de salida" is now "estados de salida" in `lessons/languages/regex.md` (the heading and the sentence). The glossary bans "código de salida". The heading changed, so the anchors and the links were regenerated (`lessons/goals.md`, `lessons/patterns.md`, `src/regex-pcre2grep/README.md`). Two segments got an I7 waiver (EXC rows): the English word "code" is not rendered.
- F035: "fuera del ámbito de la guía" is now "fuera del alcance de la guía" in the study guide README. The glossary term `scope-coverage` fixes "alcance". One I7 waiver (the check cannot tell the two senses of "scope").
- F040: "carpeta" is now "directorio" in `lessons/languages/find.md`. The glossary bans "carpeta".
- F078: "carpeta" is now "directorio" in `src/xaml/README.md` (four places, same rule as F040).
- F059: "todas extracciones" is now "todas las extracciones" in the evaluation guide.
- F069: "Programación documentada" is now "Planificación documentada" in the events guide. The English says scheduling.

## Stale

- F036, F039, F046, F053, F067, F068: the card categories are now Spanish in the prose (rule 13 of the style guide, decision d11). The English words are gone.
- F052: the term is now "retrollamada" (decision d03). The English word in the gloss is the first-use gloss.
- F057, F058: the quoted Spanish text is gone.

## Rejected

- F037, F038, F043, F044, F047, F048, F051, F060, F061, F070, F071, F072, F073: the lists follow "Cuando termines, deberías poder:". Rule 5 of the style guide allows the infinitive after a result formula.
- F049, F050: the meaning is exact. The proposed wording is a calque ("horneado") or a taste change. The owner approved the humor wordings in step c18.
- F056, F066: `verify.py` (check I12) passes on both files. The 29-word limit applies to a descriptive sentence. A table cell and a sentence with one causal chain keep their order of facts.
- F065: "bicho" is the house word for "bug" (decision d08, `d01-decisions.md`).
- F079: the label "Ahora rómpelo tú" is the fixed label of the edition. The proposal is optional.

## Needs native

All 12 are comments in example code under `src/`. Each finding is valid or arguable. The fix is in `translation/po/code/` and applies to `src/`. This step may not change `src/` (outside `touches`), so a later step with `src/**` in `touches` must do it. Step z01 lists them for the native reader.

- F041, F054: "corre", "corrida" for the glossary term "ejecutar", "ejecución" (`src/tcl/check.sh`, `src/cmake/check.sh`).
- F042: "cañería" for "plumbing" (`src/tcl/timecards.tcl`). The approved humor form is "plomería" (H044).
- F055: "regex" as a noun in a comment (`src/cmake/timecards.cmake`). Use "expresión regular".
- F045, F077: the path in the comment of `src/tcl/check.sh` is translated ("/ruta/a/tclsh"). Decide if a path in a comment stays in English.
- F062, F075: the fixed label "DEMO ONLY" is translated as "SOLO DEMO" in the comment of `src/awk-weird/timecards.awk`. The program prints "DEMO ONLY".
- F063, F074: two comments in `src/awk-weird/timecards.awk` keep English prose.
- F064, F076: long sentences in a comment of `src/cmake/timecards.cmake`.

## Notes for later steps

- Do not run `apply.py --relink --write` without a file list. It resets the generated blocks of every language page to English.
- The generated copy of the diagram of `regex-pcre2grep` in `regex.md` still says "su código de salida". Its source is the entry README. Fix it there and regenerate.
- The same banned forms ("código de salida", "carpeta", "ámbito" for coverage) occur in other files that the findings did not name. A check over the whole book (edition check) should find them. Only the named files were changed here.
- Mermaid CLI was missing in the worktree. `npm ci` in `lessons/book/diagrams` fixed it (the folder `node_modules` is not tracked).

open-after-triage: 0
