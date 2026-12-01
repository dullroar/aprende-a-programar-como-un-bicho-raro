```json
{"juror_model":"gpt-6.1-terra","lens":"L4","mode":"packet","packets_or_files_reviewed":["P-high-07"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"lessons/goals.md","segment":"s-3614aec4a8ef-0029","severity":"major","category":"meaning","english_excerpt":"The parser can run arbitrary methods, which declarative formats are not meant to do","spanish_excerpt":"El analizador sintáctico puede ejecutar métodos arbitrarios, algo que los formatos declarativos están pensados para hacer","problem":"La traducción elimina la negación e invierte la explicación de los formatos declarativos.","learner_impact":"El lector entenderá que ejecutar métodos arbitrarios es una finalidad prevista de esos formatos.","evidence":"EN dice \"not meant to do\"; ES dice \"están pensados para hacer\".","proposed_fix":"El analizador sintáctico puede ejecutar métodos arbitrarios, algo que los formatos declarativos no están pensados para hacer.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/languages/awk.md","segment":"s-35cb0c0d64f4-0003","severity":"major","category":"meaning","english_excerpt":"the \"loop\" in the weird entry is not in the program","spanish_excerpt":"el \"bucle\" de la entrada rara está en el programa","problem":"Se perdió la negación: la traducción sitúa el bucle en el programa, en vez de en el comportamiento implícito de awk.","learner_impact":"El lector buscará un bucle explícito y malinterpretará el mecanismo de la entrada rara.","evidence":"EN dice \"is not in the program\"; ES dice \"está en el programa\".","proposed_fix":"el \"bucle\" de la entrada rara no está en el programa","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/languages/apl.md","segment":"s-1a6edf151dc8-0027","severity":"major","category":"omission","english_excerpt":"Every other card is a function that the card before it **wrote**.","spanish_excerpt":"El anfitrión define exactamente una función, `Card0`.","problem":"Falta la explicación de que cada tarjeta posterior es una función escrita por la tarjeta anterior.","learner_impact":"El lector no recibe el mecanismo que conecta las tarjetas generadas.","evidence":"El párrafo español termina tras `Card0`; el inglés contiene una segunda oración.","proposed_fix":"Agrega la oración omitida sobre la función escrita por cada tarjeta anterior.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/languages/cobol.md","segment":"s-5bda6c1a2868-0015","severity":"major","category":"omission","english_excerpt":"The loop is one paragraph that holds one `GO TO` ([`cobol-weird/timecards.cob` L150-151](../../src/cobol-weird/timecards.cob#L150-L151)):","spanish_excerpt":"Los párrafos se ejecutan en el orden en que están escritos, a menos que un `GO TO` los redirija.","problem":"Se omiten la identificación del párrafo que constituye el bucle y el enlace a sus líneas.","learner_impact":"El lector pierde el contexto necesario para interpretar el fragmento que sigue y localizarlo en el código.","evidence":"La segunda oración inglesa y su enlace no aparecen en la unidad española.","proposed_fix":"Restituye la oración sobre el bucle y su enlace original.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/languages/awk.md","segment":"s-392466c92b25-0005","severity":"major","category":"link-anchor","english_excerpt":"[`awk/timecards.awk` L14](../../src/awk/timecards.awk#L14)","spanish_excerpt":"[`awk/timecards.awk` L14](../../src/awk/timecards.awk#L15)","problem":"El destino cambia de la línea 14 a la 15, aunque el texto visible sigue indicando L14.","learner_impact":"El lector abre una línea distinta de la referida.","evidence":"El ancla inglesa es `#L14`; la española es `#L15`.","proposed_fix":"Restituye el ancla `#L14`.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/languages/awk.md","segment":"s-2520c90c2c7e-0008","severity":"major","category":"link-anchor","english_excerpt":"[L84](../../src/awk/timecards.awk#L84)","spanish_excerpt":"[L84](../../src/awk/timecards.awk#L85)","problem":"El destino apunta a L85 mientras la etiqueta y el original indican L84.","learner_impact":"El lector abre una línea distinta de la que se explica.","evidence":"El ancla cambió de `#L84` a `#L85`.","proposed_fix":"Restituye el ancla `#L84`.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-6ac76b71d59e-0013","severity":"major","category":"link-anchor","english_excerpt":"[L106-130](../../src/ModernChallenge1/Program.cs#L106-L130)","spanish_excerpt":"[L106-130](../../src/ModernChallenge1/Program.cs#L107-L130)","problem":"El destino del rango comienza en L107, aunque la etiqueta y el original comienzan en L106.","learner_impact":"El lector puede omitir el comienzo del iterador al consultar el código.","evidence":"El ancla cambió de `#L106-L130` a `#L107-L130`.","proposed_fix":"Restituye el ancla `#L106-L130`.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/languages/find.md","segment":"s-e7877eb380cf-0030","severity":"minor","category":"glossary-violation","english_excerpt":"The entry makes it in a scratch folder and removes the folder on exit, even on Ctrl-C.","spanish_excerpt":"La entrada la crea en una carpeta temporal y elimina la carpeta al salir, incluso con Ctrl-C.","problem":"La unidad usa \"carpeta\" para el directorio temporal, término prohibido por el glosario.","learner_impact":"El lector encuentra un sinónimo distinto del término usado para directorios en el resto de la explicación.","evidence":"El glosario fija \"directorio\" y prohíbe \"carpeta\".","proposed_fix":"Sustituye ambas apariciones de \"carpeta\" por \"directorio\".","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-6f0b1a39f5c3-0079","severity":"minor","category":"clarity","english_excerpt":"before the production bug that teaches them.","spanish_excerpt":"antes* de que te lo enseñe un bicho en producción.","problem":"\"Bicho\" traduce literalmente el juego con \"bug\", pero puede confundirse con el bicho raro del título y no identifica claramente un error de software.","learner_impact":"Un principiante puede no entender que la advertencia trata de un fallo en producción.","evidence":"El inglés usa el término técnico \"production bug\"; la versión española usa \"bicho en producción\".","proposed_fix":"Usa una expresión lúdica que identifique explícitamente el error de software.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/languages/apl.md","segment":"s-f5fde7d4d56a-0042","severity":"minor","category":"grammar-agreement","english_excerpt":"the program recursed until killed","spanish_excerpt":"el programa recursionó hasta que lo mataron","problem":"\"Recursionó\" no es una forma verbal adecuada en este contexto.","learner_impact":"La formulación distrae y dificulta la lectura de la explicación de la recursión.","evidence":"La oración intenta expresar que el programa continuó ejecutándose recursivamente.","proposed_fix":"el programa siguió ejecutándose de forma recursiva hasta que lo detuvieron","confidence":"high","type":"defect"}
```

## Coverage

| File or packet | Review status | Where stopped |
|---|---|---|
| P-high-07: all supplied units | Reviewed fully | All supplied units compared; complete files not supplied. |

## What I checked

- Compared each supplied EN/ES unit for matching content, conditions, numbers and negations.
- Checked the supplied Mermaid labels and compared link targets and line anchors.
- Checked terminology against the glossary, sentence clarity, register and playful passages.
- Checked the supplied stop-rule references; no complete general timecard specification was included.
- Compared the kinds of units supplied on both sides; each unit has an EN and ES counterpart. Missing sentences are reported above.

## Systemic patterns

- Line anchors drift by one line: F005–F007. Additional occurrences appear in `csharp-linq-xaml.md`, segments `s-31647e0aaf4e-0032` and `s-dd6d6037b099-0033`, and `forth.md`, segment `s-458a6d77c79b-0006`.
- Lost or inverted technical statements: F001–F004, across the goals, AWK, APL and COBOL passages.

## Top 10 risks

1. F002 — AWK loop location is reversed.
2. F001 — XAML declarative-format explanation is reversed.
3. F003 — APL card-generation mechanism is omitted.
4. F004 — COBOL loop description and source link are omitted.
5. F005 — AWK function link points to another line.
6. F006 — AWK pipe link points to another line.
7. F007 — C# iterator link omits the first referenced line.
8. F009 — Literal “bicho” obscures a production bug.
9. F008 — “Carpeta” violates the directory terminology.
10. F010 — Invalid verb form interrupts the recursion explanation.

## Per-file verdict

| File | Verdict | Reason |
|---|---|---|
| `lessons/goals.md` | FAIL | Declarative-format claim is reversed. |
| `lessons/intro.md` | PASS | No defect found in supplied units. |
| `lessons/languages/README.md` | PASS | No defect found in supplied units. |
| `lessons/languages/apl.md` | FAIL | A generation mechanism is omitted. |
| `lessons/languages/awk.md` | FAIL | Loop explanation is reversed and anchors drift. |
| `lessons/languages/cobol.md` | FAIL | Loop description and link are omitted. |
| `lessons/languages/csharp-linq-xaml.md` | PASS-WITH-FIXES | Anchors drift and one technical joke is unclear. |
| `lessons/languages/editors.md` | PASS | No defect found in supplied units. |
| `lessons/languages/find.md` | PASS-WITH-FIXES | Directory terminology violates the glossary. |
| `lessons/languages/forth.md` | PASS-WITH-FIXES | A supplied line-range anchor drifts. |

## What I could not verify

- Complete file structure, omitted packet segments, code contents and actual link destinations were not supplied.
- Full timecard specification, assurance labels, curriculum phases and exercise answers were not included in these units.
- The line-anchor findings establish divergence from the protected original anchors; the source files were unavailable for checking their contents.

## Confidence

**High** for the quoted inversions, omissions, glossary violation and anchor discrepancies; the assessment covers only the supplied excerpts.
