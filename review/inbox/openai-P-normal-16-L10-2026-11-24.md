```json
{"juror_model":"gpt-6.1-terra","lens":"L10","mode":"packet","packets_or_files_reviewed":["P-normal-16"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"src/tcl-weird/README.md","segment":"s-9af3618d16e7-0069","severity":"critical","category":"safety-warning","english_excerpt":"this is not a pattern for data other people can edit.","spanish_excerpt":"Aquí el propio programa arma la tabla en memoria.","problem":"Se omitió la advertencia de no aplicar este patrón a datos editables por otras personas.","learner_impact":"El lector puede reutilizar el patrón con datos no confiables que `unknown` ejecutará.","evidence":"La frase inglesa excluye expresamente los datos editables por terceros; el texto español termina antes de esa advertencia.","proposed_fix":"Restituir la advertencia sobre datos editables por otras personas.","confidence":"high","type":"defect"}
{"id":"F002","file":"src/tar-gnu/README.md","segment":"s-dc1d24075fb0-0090","severity":"critical","category":"number-operator","english_excerpt":"The shortest legal run is three cards (19 + 19 + 19).","spanish_excerpt":"La ejecución válida más corta tiene tres tarjetas (20 + 19 + 19).","problem":"El ejemplo de ejecución válida contiene una tarjeta de 20 horas, fuera del límite permitido.","learner_impact":"El lector puede creer que una tarjeta de 20 horas es conforme.","evidence":"Los hechos de la edición fijan entre 10 y 19 horas enteras por tarjeta.","proposed_fix":"La ejecución válida más corta tiene tres tarjetas (19 + 19 + 19).","confidence":"high","type":"defect"}
{"id":"F003","file":"src/xaml/README.md","segment":"s-4405d39466fc-0035","severity":"major","category":"modal-logic","english_excerpt":"The call is passed through an `x:Array` so that XAML does not try to unwrap it first.","spanish_excerpt":"La llamada pasa por un `x:Array` para que XAML intente desenvolverla primero.","problem":"Se perdió la negación y se invirtió la finalidad del arreglo.","learner_impact":"El lector entenderá que el arreglo provoca justamente el desenvolvimiento que pretende evitar.","evidence":"El inglés dice \"does not try\"; el español dice \"intente\".","proposed_fix":"La llamada pasa por un `x:Array` para que XAML no intente desenvolverla primero.","confidence":"high","type":"defect"}
{"id":"F004","file":"src/regex-sed/README.md","segment":"s-736aa0f5c7eb-0088","severity":"major","category":"number-operator","english_excerpt":"Nothing ever adds 10 to 4.","spanish_excerpt":"El programa nunca suma 11 a 4.","problem":"Se cambió 10 por 11 en la explicación de cómo se forma 14.","learner_impact":"El contraste entre concatenar `1` y `4` y sumar 10 más 4 deja de ser claro.","evidence":"10 + 4 da 14; 11 + 4 da 15.","proposed_fix":"El programa nunca suma 10 a 4.","confidence":"high","type":"defect"}
{"id":"F005","file":"src/regex-sed/README.md","segment":"s-f6b3fcde7963-0114","severity":"major","category":"number-operator","english_excerpt":"the baffling part is that 137 of them in a row book one timecard.","spanish_excerpt":"Lo desconcertante es que hacen falta 136 seguidas para registrar una tarjeta de horas.","problem":"La cantidad de expresiones cambia de 137 a 136.","learner_impact":"El lector recibe un recuento incorrecto de la composición.","evidence":"El original indica 137; la traducción indica 136.","proposed_fix":"Cambiar 136 por 137.","confidence":"high","type":"defect"}
{"id":"F006","file":"src/xaml/README.md","segment":"s-d93d79683716-0048","severity":"major","category":"omission","english_excerpt":"and [`CHALLENGE.md`](../../CHALLENGE.md) if you want to write your own.","spanish_excerpt":"Consulta el [README de la raíz del repositorio](../../README.md) para comparar esta entrada con las demás.","problem":"Falta el enlace a `CHALLENGE.md` y su propósito.","learner_impact":"El lector no encuentra desde esta entrada la especificación para escribir su propia solución.","evidence":"El original contiene dos enlaces; la traducción solo conserva el primero.","proposed_fix":"Restituir la referencia y el enlace a `CHALLENGE.md`.","confidence":"high","type":"defect"}
{"id":"F007","file":"src/regex-sed/README.md","segment":"s-b07681da16d0-0094","severity":"major","category":"omission","english_excerpt":"the run id is tucked on after a newline for later:","spanish_excerpt":"La fila conserva el total en marcas de conteo.","problem":"Se omite que el identificador de ejecución se añade después de un salto de línea para usarlo luego.","learner_impact":"El lector no puede seguir de dónde sale el identificador usado al construir el `INSERT`.","evidence":"La unidad s-74ca54a95c44-0101 explica que se usa el identificador que sigue al salto de línea.","proposed_fix":"Restituir la explicación del identificador de ejecución y el salto de línea.","confidence":"high","type":"defect"}
{"id":"F008","file":"src/xaml/README.md","segment":"s-86aa48835075-0034","severity":"major","category":"omission","english_excerpt":"Document order becomes the program counter.","spanish_excerpt":"Se activa en cuanto el analizador lo procesa.","problem":"Falta la relación entre el orden del documento y el contador de programa.","learner_impact":"El lector pierde una explicación central del flujo de control del intérprete.","evidence":"La frase inglesa no tiene correspondencia en la unidad española.","proposed_fix":"Añadir la explicación de que el orden del documento actúa como contador de programa.","confidence":"high","type":"defect"}
{"id":"F009","file":"src/xaml/README.md","segment":"s-3dce06550184-0036","severity":"major","category":"omission","english_excerpt":"That is how a random number travels from `Random.Next` into a SQL parameter, an XML element, or an EF Core entity.","spanish_excerpt":"La siguiente llamada lee el arreglo.","problem":"Se omite el ejemplo concreto que conecta los arreglos portadores con los tres destinos del número aleatorio.","learner_impact":"El lector no ve cómo el mecanismo transporta valores entre llamadas y formatos.","evidence":"La unidad española termina después de indicar que la siguiente llamada lee el arreglo.","proposed_fix":"Restituir el ejemplo de `Random.Next` y sus tres destinos.","confidence":"high","type":"defect"}
{"id":"F010","file":"src/tar-gnu/README.md","segment":"s-3bea0248f462-0088","severity":"major","category":"omission","english_excerpt":"That keeps the bytes reproducible.","spanish_excerpt":"Un archivo pax también agrega `TAR_ATIME` y `TAR_CTIME`, así que esta entrada escribe archivos `ustar`.","problem":"Se omite por qué la elección de `ustar` importa para la reproducibilidad.","learner_impact":"El lector conoce la elección de formato, pero no su garantía pretendida sobre los bytes.","evidence":"La consecuencia explícita del original no aparece en la traducción.","proposed_fix":"Añadir que esto mantiene reproducibles los bytes.","confidence":"high","type":"defect"}
{"id":"F011","file":"src/tcl/README.md","segment":"s-4688a407b2fc-0042","severity":"major","category":"omission","english_excerpt":"without it the process hangs (this showed up under `xvfb-run`).","spanish_excerpt":"Por eso `showWindow` termina con `destroy .`.","problem":"Falta la consecuencia de omitir `destroy .` y el contexto en que se observó.","learner_impact":"El lector puede no anticipar que el proceso queda bloqueado, especialmente al ejecutar pruebas con `xvfb-run`.","evidence":"El original menciona el bloqueo y `xvfb-run`; la unidad española no.","proposed_fix":"Restituir la consecuencia y la referencia a `xvfb-run`.","confidence":"high","type":"defect"}
{"id":"F012","file":"src/regex-sed/README.md","segment":"s-deed37c3dc49-0104","severity":"minor","category":"dnt-violation","english_excerpt":"The third iteration books Debugging 14, for a total of 43.","spanish_excerpt":"La tercera iteración registra Debugging 14, para un total de 43.","problem":"La categoría de salida aparece sin formato de código, contrario a los hechos de la edición.","learner_impact":"La categoría no se distingue visualmente como texto literal de salida.","evidence":"La edición exige las categorías inglesas escritas como código.","proposed_fix":"Escribir la categoría entre acentos graves.","confidence":"high","type":"defect"}
```

## Coverage

| File or packet | Reviewed fully / partially / not reviewed | Where you stopped, if partial |
|---|---|---|
| P-normal-16: six README excerpts | Reviewed fully | All supplied units; the packet does not contain the complete files. |

## What I checked

- Compared each supplied EN/ES unit, including headings, list items, numbers, conditions, omissions and protected tokens.
- Checked the supplied links and link text against their English counterparts.
- Checked the visible stop-rule references, safety warnings, execution order and technical terminology.
- Looked for Mermaid diagrams, code fences, tables and admonitions in the supplied units; none were provided.

## Systemic patterns

- Technical explanations lose consequential sentences: `regex-sed` s-b07681da16d0-0094, `xaml` s-86aa48835075-0034 and `tar-gnu` s-3bea0248f462-0088.
- Numeric examples change without a corresponding change in the English: `regex-sed` s-736aa0f5c7eb-0088 and s-f6b3fcde7963-0114; `tar-gnu` s-dc1d24075fb0-0090.

## Top 10 risks

1. F001 — Missing warning about executable, externally editable data.
2. F002 — Invalid 20-hour card presented as valid.
3. F003 — XAML array purpose reversed.
4. F004 — Wrong addition in the digit explanation.
5. F005 — Wrong regex count.
6. F006 — Missing challenge link.
7. F007 — Missing explanation of the run ID.
8. F008 — Missing program-counter explanation.
9. F009 — Missing data-transport example.
10. F011 — Missing process-hang consequence.

## Per-file verdict

| File | Verdict | Reason |
|---|---|---|
| `src/regex-sed/README.md` | FAIL | Incorrect numbers and an omitted run-ID explanation. |
| `src/tar-gnu-weird/README.md` | PASS | No defect identified in the supplied units. |
| `src/tar-gnu/README.md` | FAIL | Invalid card example and omitted reproducibility explanation. |
| `src/tcl-weird/README.md` | FAIL | Security warning omitted. |
| `src/tcl/README.md` | PASS-WITH-FIXES | Process-hang consequence omitted. |
| `src/xaml/README.md` | FAIL | Reversed negation, missing technical explanations and missing link. |

## What I could not verify

- Link destinations, Spanish heading anchors and whether linked pages exist: destination files were not supplied.
- Full-file structure, omitted units, diagrams, actual code and runtime behavior.
- Cross-file claims outside the excerpts, including the complete timecard specification and assurance labels.

## Confidence

**High** for the quoted discrepancies; limited for repository-wide structure and link integrity because only excerpts were supplied.
