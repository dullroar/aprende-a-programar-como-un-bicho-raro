```json
{"juror_model":"OpenAI o3","lens":"L5","mode":"packet","packets_or_files_reviewed":["P-high-07"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"lessons/languages/cobol.md","segment":"s-1e07ee0438c4-0025","severity":"critical","category":"protected-token","english_excerpt":"That complaint is what got `ALTER` removed.","spanish_excerpt":"Esa queja es lo que hizo que se eliminara `ALTERs`.","problem":"The COBOL keyword `ALTER` was changed to `ALTERs` inside code formatting. This is critical because a protected code token was altered.","learner_impact":"A learner may search for or attempt to use the nonexistent keyword `ALTERs`.","evidence":"The English token is `ALTER`; the Spanish token has an extra `s`.","proposed_fix":"Restore `ALTER`.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/languages/apl.md","segment":"s-be5d0c8b8af6-0012","severity":"major","category":"link-anchor","english_excerpt":"[README's \"Seeing the glyphs\"](../../src/apl/README.md#seeing-the-glyphs)","spanish_excerpt":"[\"Cómo ver los glifos\" del README](../../src/apl/README-roto.md#seeing-the-glyphs)","problem":"The Spanish link changes the protected filename from `README.md` to `README-roto.md`. It no longer points to the English passage's target.","learner_impact":"A learner following the link may not find the instructions for displaying APL glyphs.","evidence":"The two link destinations differ in the filename.","proposed_fix":"Restore `../../src/apl/README.md#seeing-the-glyphs`.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/languages/apl.md","segment":"s-0a800cef3e4e-0023","severity":"major","category":"omission","english_excerpt":"The straight entry never assumes it; the weird one sets `⎕IO←0` and relies on it.","spanish_excerpt":"`⎕IO` (origen de los índices) es un ajuste a nivel del lenguaje.","problem":"The comparison between the two entries' handling of index origin is missing.","learner_impact":"A learner cannot tell that the weird entry sets and relies on `⎕IO←0`, while the straight entry makes no such assumption.","evidence":"The English unit has a second sentence describing both entries; the Spanish unit ends after the first sentence.","proposed_fix":"Restore the comparison, including the exact token `⎕IO←0`.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-dd2a682da5d9-0011","severity":"major","category":"link-anchor","english_excerpt":"[L37-58](../../src/ModernChallenge1/Program.cs#L37-L58)","spanish_excerpt":"[L37-58](../../src/ModernChallenge1/Program.cs#L44-L58)","problem":"The displayed range says L37–58, but the Spanish target starts at L44. The protected anchor also differs from the English.","learner_impact":"The learner is sent past the beginning of the initializer being discussed.","evidence":"The targets use `#L37-L58` and `#L44-L58`, respectively.","proposed_fix":"Restore `#L37-L58`.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-b944b4e999ac-0077","severity":"major","category":"link-anchor","english_excerpt":"[`main.rs` L19](../../src/RustChallenge1/src/main.rs#L19)","spanish_excerpt":"[`main.rs` L19](../../src/RustChallenge1/src/main.rs#L26)","problem":"The Spanish link displays L19 but targets L26, unlike the English link.","learner_impact":"The learner is directed to a different line from the cited Rust loop.","evidence":"The displayed label says L19; the Spanish destination ends in `#L26`.","proposed_fix":"Restore `#L19`.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/languages/forth.md","segment":"s-458a6d77c79b-0006","severity":"major","category":"link-anchor","english_excerpt":"[`forth/timecards.fs` L34-36](../../src/forth/timecards.fs#L34-L36)","spanish_excerpt":"[`forth/timecards.fs` L34-36](../../src/forth/timecards.fs#L41-L36)","problem":"The Spanish target changes the beginning of the range from L34 to L41, placing it after the stated end of L36.","learner_impact":"The cited definition may not be highlighted or located correctly.","evidence":"The label remains L34–36, while the destination is `#L41-L36`.","proposed_fix":"Restore `#L34-L36`.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/goals.md","segment":"s-4bdb2ab684fa-0018","severity":"major","category":"meaning","english_excerpt":"the standard stops short of regex `RS` and `RT`, which are gawk extensions","spanish_excerpt":"el estándar no incluye las expresiones regulares `RS` y `RT`, que son extensiones de gawk","problem":"The Spanish calls both `RS` and `RT` regular expressions. They are variables: the extension concerns regex-valued `RS` and the additional `RT` variable.","learner_impact":"A learner may think `RT` is itself a regular expression rather than the variable holding the matched record terminator.","evidence":"The English distinguishes “regex `RS`” from `RT`; the Spanish groups both under “expresiones regulares”.","proposed_fix":"Distinguish an `RS` with a regular-expression value from the `RT` variable.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-04effa219b20-0038","severity":"major","category":"meaning","english_excerpt":"is the same demo as nearly all `from`/`where`/`let`/`select`","spanish_excerpt":"aparece la misma demostración que en casi todos los `from`/`where`/`let`/`select`","problem":"The English says the same demonstration is written almost entirely using query syntax. The Spanish instead compares it with demonstrations supposedly found in almost all those operators.","learner_impact":"The learner misses the distinction between the demonstration and its near-complete use of query syntax.","evidence":"“as nearly all” describes the form of the demo; “la misma demostración que en casi todos” describes a comparison with other instances.","proposed_fix":"State that the same demonstration is expressed almost entirely with `from`/`where`/`let`/`select`.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/languages/forth.md","segment":"s-b105b53624e4-0024","severity":"major","category":"meaning","english_excerpt":"`>in` is the parse position of the current input line.","spanish_excerpt":"`>in` es la posición de análisis de la línea actual de entrada de datos.","problem":"“Entrada de datos” narrows the current input line to data input, although the line can contain Forth source being interpreted.","learner_impact":"A learner may think `>in` tracks only data input rather than the input text containing the words being interpreted.","evidence":"The same unit discusses top-level and `evaluate`/`included` text; the English says input line without restricting it to data.","proposed_fix":"Use “línea de entrada actual” here.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/languages/awk.md","segment":"s-0bbc74c8ca96-0010","severity":"minor","category":"register","english_excerpt":"See below.","spanish_excerpt":"Mire más abajo.","problem":"The instruction uses the usted imperative instead of the required tú register.","learner_impact":"The reader encounters an inconsistent form of address.","evidence":"“Mire” is the usted imperative.","proposed_fix":"Use “Mira más abajo.”","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/languages/find.md","segment":"s-e7877eb380cf-0030","severity":"minor","category":"glossary-violation","english_excerpt":"The entry makes it in a scratch folder and removes the folder on exit, even on Ctrl-C.","spanish_excerpt":"La entrada la crea en una carpeta temporal y elimina la carpeta al salir, incluso con Ctrl-C.","problem":"The glossary requires “directorio” for the filesystem directory concept and disallows “carpeta”.","learner_impact":"The same filesystem concept has a different name from the one learners are taught elsewhere.","evidence":"The sentence uses “carpeta” twice for the temporary directory.","proposed_fix":"Use “directorio temporal” and “directorio”.","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/languages/README.md","segment":"s-e246f6c8333e-0012","severity":"minor","category":"style-profile","english_excerpt":"The original's bodiless `for` in Node.js; no loop at all, in two ways:","spanish_excerpt":"El `for` sin cuerpo del original en Node.js; ningún bucle, de dos maneras: las clausuras recuerdan el estado y un iterador perezoso tira de las tarjetas, o diez escuchadores de eventos en un `EventEmitter` se emiten el paso siguiente unos a otros","problem":"This descriptive table-cell sentence exceeds the 29-word limit and combines both alternatives into a long sentence.","learner_impact":"A learner must untangle two different mechanisms in one dense description.","evidence":"The Spanish cell contains more than 29 words before its end.","proposed_fix":"Split the description into shorter sentences while preserving both alternatives.","confidence":"high","type":"defect"}
{"id":"F013","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-6f0b1a39f5c3-0079","severity":"minor","category":"clarity","english_excerpt":"before the production bug that teaches them.","spanish_excerpt":"antes de que te lo enseñe un bicho en producción.","problem":"“Bicho” preserves a playful sound but does not clearly identify a software bug in neutral technical Spanish.","learner_impact":"A learner may not understand that a production error is what would otherwise teach the lesson.","evidence":"The English explicitly says “production bug”; the Spanish gives no technical gloss for “bicho”.","proposed_fix":"Keep the playful effect while explicitly identifying an error in production.","confidence":"high","type":"defect"}
```

## Coverage

Counts below compare the supplied units, not complete files. Each listed English unit has a corresponding Spanish unit of the same stated kind.

| File or packet | Status | Supplied-unit inventory |
|---|---|---|
| `lessons/goals.md` | Partially reviewed | 1 heading, 1 paragraph, 12 table rows |
| `lessons/intro.md` | Partially reviewed | 4 Mermaid labels, 2 paragraphs, 10 table rows |
| `lessons/languages/README.md` | Partially reviewed | 15 table rows |
| `lessons/languages/apl.md` | Partially reviewed | 5 list items, 1 paragraph |
| `lessons/languages/awk.md` | Partially reviewed | 3 paragraphs, 6 table rows, 5 list items |
| `lessons/languages/cobol.md` | Partially reviewed | 3 paragraphs, 5 table rows, 4 list items |
| `lessons/languages/csharp-linq-xaml.md` | Partially reviewed | 4 paragraphs, 21 table rows, 4 list items |
| `lessons/languages/editors.md` | Partially reviewed | 1 paragraph, 6 table rows, 4 list items |
| `lessons/languages/find.md` | Partially reviewed | 3 paragraphs, 5 table rows, 3 list items |
| `lessons/languages/forth.md` | Partially reviewed | 2 paragraphs, 3 table rows, 1 list item |

All supplied units were reviewed. Coverage stops at the packet boundaries; intervening and surrounding file content was not supplied.

## What I checked

- Compared supplied EN/ES units and their stated kinds; checked for missing content within units.
- Compared visible numerical conditions, negations, ordering, modal claims and timecard-related descriptions.
- Checked terminology against the supplied glossary, especially programmer-facing explanations.
- Compared protected inline tokens and visible link destinations; checked supplied Mermaid labels.
- Checked register, conspicuously long sentences and playful passages in the supplied units.
- Looked across the supplied files for recurring terminology and link problems.

## Systemic patterns

- Link destinations drift while their displayed labels remain unchanged: F004, F005 and F006. F002 also changes a filename.
- Technical scope can shift during translation: F007 changes the classification of AWK variables; F009 narrows Forth input to data.
- These are patterns within the supplied excerpts, not evidence of their frequency in the complete edition.

## Top 10 risks

1. F001 — altered COBOL keyword.
2. F002 — changed APL README destination.
3. F003 — omitted APL index-origin distinction.
4. F004 — incorrect C# source range.
5. F005 — incorrect Rust source line.
6. F006 — reversed Forth source range.
7. F007 — misleading AWK variable terminology.
8. F008 — misleading description of LINQ query syntax.
9. F009 — narrowed meaning of Forth input.
10. F013 — production bug rendered unclearly.

## Per-file verdict

| File | Verdict | Reason |
|---|---|---|
| `lessons/goals.md` | FAIL | AWK `RS` and `RT` are mischaracterized. |
| `lessons/intro.md` | PASS | No defect found in supplied units. |
| `lessons/languages/README.md` | PASS-WITH-FIXES | One overlong descriptive cell. |
| `lessons/languages/apl.md` | FAIL | Changed link and omitted technical distinction. |
| `lessons/languages/awk.md` | PASS-WITH-FIXES | Usted imperative. |
| `lessons/languages/cobol.md` | FAIL | Protected COBOL keyword altered. |
| `lessons/languages/csharp-linq-xaml.md` | FAIL | Incorrect anchors and misleading query-syntax description. |
| `lessons/languages/editors.md` | PASS | No defect found in supplied units. |
| `lessons/languages/find.md` | PASS-WITH-FIXES | Binding directory terminology violated. |
| `lessons/languages/forth.md` | FAIL | Incorrect anchor and narrowed input scope. |

Verdicts apply only to supplied units.

## What I could not verify

- Complete files, omitted units, code fences, full Mermaid diagrams, admonitions and whole-file structure were not supplied.
- Link targets and rendered anchors could not be opened; findings identify discrepancies visible in the packet.
- The complete timecard specification, assurance-label tables, exercises, study guide and curriculum were not supplied.
- No runnable source or program output was supplied to test against the prose.

## Confidence

**High** for the quoted discrepancies and terminology findings; **limited for whole-file verdicts** because the packet contains excerpts only.
