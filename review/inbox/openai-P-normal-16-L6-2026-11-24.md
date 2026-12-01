```json
{"juror_model":"gpt-6.1-terra","lens":"L6","mode":"packet","packets_or_files_reviewed":["P-normal-16"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"src/tcl-weird/README.md","segment":"s-9af3618d16e7-0069","severity":"critical","category":"safety-warning","english_excerpt":"Here the table is built by the program itself in memory; this is not a pattern for data other people can edit.","spanish_excerpt":"Aquí el propio programa arma la tabla en memoria.","problem":"Se omite la advertencia de no aplicar este patrón a datos que otras personas puedan editar.","learner_impact":"El lector podría ejecutar texto editable por terceros y exponer el programa a ejecución de código.","evidence":"La oración anterior indica que `unknown` ejecuta cualquier texto de la tabla; falta la restricción sobre datos editables por otros.","proposed_fix":"Añade la advertencia de que este patrón no es apropiado para datos que otras personas puedan editar.","confidence":"high","type":"defect"}
{"id":"F002","file":"src/tar-gnu/README.md","segment":"s-dc1d24075fb0-0090","severity":"critical","category":"number-operator","english_excerpt":"The shortest legal run is three cards (19 + 19 + 19).","spanish_excerpt":"La ejecución válida más corta tiene tres tarjetas (20 + 19 + 19).","problem":"El ejemplo de ejecución válida atribuye 20 horas a una tarjeta, fuera del intervalo permitido de 10 a 19.","learner_impact":"El lector puede creer que una tarjeta de 20 horas es válida.","evidence":"La regla de la edición establece un máximo de 19 horas por tarjeta.","proposed_fix":"La ejecución válida más corta tiene tres tarjetas (19 + 19 + 19).","confidence":"high","type":"defect"}
{"id":"F003","file":"src/xaml/README.md","segment":"s-4405d39466fc-0035","severity":"major","category":"meaning","english_excerpt":"The call is passed through an `x:Array` so that XAML does not try to unwrap it first.","spanish_excerpt":"La llamada pasa por un `x:Array` para que XAML intente desenvolverla primero.","problem":"Se pierde la negación y se invierte el propósito del arreglo.","learner_impact":"El lector entenderá que el arreglo provoca el desenvolvimiento previo, en vez de evitarlo.","evidence":"El inglés dice “does not try”; el español dice “intente”.","proposed_fix":"La llamada pasa por un `x:Array` para que XAML no intente desenvolverla primero.","confidence":"high","type":"defect"}
{"id":"F004","file":"src/regex-sed/README.md","segment":"s-736aa0f5c7eb-0088","severity":"major","category":"number-operator","english_excerpt":"Nothing ever adds 10 to 4.","spanish_excerpt":"El programa nunca suma 11 a 4.","problem":"La cifra 10 se cambia por 11 en la explicación de cómo se forma 14.","learner_impact":"El lector no verá correctamente la distinción entre concatenar 1 y 4 y sumar 10 y 4.","evidence":"10 + 4 produce 14; 11 + 4 produce 15.","proposed_fix":"El programa nunca suma 10 a 4.","confidence":"high","type":"defect"}
{"id":"F005","file":"src/regex-sed/README.md","segment":"s-f6b3fcde7963-0114","severity":"major","category":"number-operator","english_excerpt":"the baffling part is that 137 of them in a row book one timecard.","spanish_excerpt":"Lo desconcertante es que hacen falta 136 seguidas para registrar una tarjeta de horas.","problem":"El número de expresiones regulares consecutivas cambia de 137 a 136.","learner_impact":"El lector recibe una cifra incorrecta sobre la composición del programa.","evidence":"El inglés indica 137 y el español 136.","proposed_fix":"Lo desconcertante es que hacen falta 137 seguidas para registrar una tarjeta de horas.","confidence":"high","type":"defect"}
{"id":"F006","file":"src/regex-sed/README.md","segment":"s-b07681da16d0-0094","severity":"major","category":"omission","english_excerpt":"The row still has the total in tally marks, and the run id is tucked on after a newline for later:","spanish_excerpt":"La fila conserva el total en marcas de conteo.","problem":"Falta que el identificador de ejecución se añade tras un salto de línea para usarlo después.","learner_impact":"El lector no puede seguir de dónde sale el identificador usado al construir el `INSERT`.","evidence":"El paso posterior en s-74ca54a95c44-0101 usa el id que sigue al salto de línea.","proposed_fix":"Añade que el identificador de ejecución queda después de un salto de línea para usarlo más tarde.","confidence":"high","type":"defect"}
{"id":"F007","file":"src/xaml/README.md","segment":"s-86aa48835075-0034","severity":"major","category":"omission","english_excerpt":"Document order becomes the program counter.","spanish_excerpt":"Se activa en cuanto el analizador lo procesa.","problem":"Se omite la explicación de que el orden del documento funciona como contador de programa.","learner_impact":"El lector pierde la relación entre orden de análisis y control de la ejecución.","evidence":"La última oración inglesa no tiene equivalente en la unidad española.","proposed_fix":"Añade: El orden del documento hace de contador de programa.","confidence":"high","type":"defect"}
{"id":"F008","file":"src/xaml/README.md","segment":"s-3dce06550184-0036","severity":"major","category":"omission","english_excerpt":"That is how a random number travels from `Random.Next` into a SQL parameter, an XML element, or an EF Core entity.","spanish_excerpt":"La siguiente llamada lee el arreglo.","problem":"Se omite el ejemplo que explica cómo un número aleatorio llega a los tres destinos.","learner_impact":"El lector pierde una explicación concreta del transporte de valores entre llamadas.","evidence":"La unidad española termina después de indicar que la siguiente llamada lee el arreglo.","proposed_fix":"Restituye el recorrido desde `Random.Next` hasta un parámetro SQL, un elemento XML o una entidad EF Core.","confidence":"high","type":"defect"}
{"id":"F009","file":"src/xaml/README.md","segment":"s-d93d79683716-0048","severity":"major","category":"omission","english_excerpt":"and [`CHALLENGE.md`](../../CHALLENGE.md) if you want to write your own.","spanish_excerpt":"Consulta el [README de la raíz del repositorio](../../README.md) para comparar esta entrada con las demás.","problem":"Se omite la referencia y el enlace al reto para escribir una entrada propia.","learner_impact":"El lector pierde el acceso directo a las instrucciones del reto.","evidence":"El párrafo español conserva solo el primer enlace del inglés.","proposed_fix":"Añade la referencia a [`CHALLENGE.md`](../../CHALLENGE.md) para quien quiera escribir su propia entrada.","confidence":"high","type":"defect"}
{"id":"F010","file":"src/tcl/README.md","segment":"s-4688a407b2fc-0042","severity":"major","category":"omission","english_excerpt":"without it the process hangs (this showed up under `xvfb-run`).","spanish_excerpt":"Por eso `showWindow` termina con `destroy .`.","problem":"Se omiten la consecuencia de retirar `destroy .` y el contexto en que se observó.","learner_impact":"El lector puede no anticipar que el proceso queda bloqueado sin esa llamada.","evidence":"La unidad española termina sin mencionar el bloqueo ni `xvfb-run`.","proposed_fix":"Añade que sin esa llamada el proceso queda bloqueado y que se observó con `xvfb-run`.","confidence":"high","type":"defect"}
{"id":"F011","file":"src/tar-gnu/README.md","segment":"s-3bea0248f462-0088","severity":"minor","category":"omission","english_excerpt":"That keeps the bytes reproducible.","spanish_excerpt":"Un archivo pax también agrega `TAR_ATIME` y `TAR_CTIME`, así que esta entrada escribe archivos `ustar`.","problem":"Se omite el motivo final: mantener reproducibles los bytes.","learner_impact":"El lector ve la elección de `ustar`, pero no su consecuencia para la reproducibilidad.","evidence":"La oración final inglesa no aparece en el español.","proposed_fix":"Añade: Así los bytes son reproducibles.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Límite de la revisión |
|---|---|---|
| `P-normal-16`: cinco archivos `README.md` | Revisado completamente en los segmentos suministrados | El paquete contiene fragmentos, no los archivos completos. |

## What I checked

- Comparé las unidades EN y ES suministradas por tipo: encabezados, párrafos, elementos de lista y frontmatter.
- Revisé números, negaciones, condiciones, orden temporal y advertencias de seguridad.
- Comparé identificadores, comandos y enlaces visibles; revisé los términos del glosario presentes.
- Leí el español desde las perspectivas de México, España y Argentina. No encontré un regionalismo que justifique un hallazgo concreto.
- Revisé el humor y la claridad de las explicaciones suministradas.

## Systemic patterns

- Omisiones de explicaciones o consecuencias: `regex-sed` s-b07681da16d0-0094, `xaml` s-86aa48835075-0034 y `tcl` s-4688a407b2fc-0042.
- Cifras alteradas: `regex-sed` s-736aa0f5c7eb-0088 y s-f6b3fcde7963-0114; `tar-gnu` s-dc1d24075fb0-0090.

## Top 10 risks

1. F001 — Falta la advertencia sobre ejecutar datos editables por terceros.
2. F002 — Una tarjeta inválida de 20 horas aparece como válida.
3. F003 — Se invierte el propósito de `x:Array`.
4. F004 — Se altera el ejemplo de suma y concatenación.
5. F005 — Cambia el número de expresiones regulares.
6. F006 — Falta el origen del id usado en el `INSERT`.
7. F007 — Falta la relación entre orden del documento y contador de programa.
8. F008 — Falta el recorrido del valor aleatorio.
9. F009 — Falta el enlace al reto.
10. F010 — Falta la consecuencia de omitir `destroy .`.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `src/regex-sed/README.md` | FAIL | Dos cifras alteradas y una explicación incompleta. |
| `src/tar-gnu-weird/README.md` | PASS | Sin defectos concretos en los segmentos suministrados. |
| `src/tar-gnu/README.md` | FAIL | Ejemplo de tarjeta inválida presentado como válido. |
| `src/tcl-weird/README.md` | FAIL | Se omite una advertencia de seguridad. |
| `src/tcl/README.md` | PASS-WITH-FIXES | Falta la consecuencia de omitir `destroy .`. |
| `src/xaml/README.md` | FAIL | Negación invertida y explicaciones y enlace omitidos. |

## What I could not verify

- No se suministraron los archivos completos, el código, las tablas ni los diagramas: no pude comprobar sus contenidos, los destinos de enlaces ni los recuentos estructurales de los archivos completos.
- No pude ejecutar los programas ni confirmar sus salidas.
- La regla completa de tarjetas, las fases y las etiquetas de garantía no aparecen íntegramente en los fragmentos revisados.

## Confidence

**Alta** para los hallazgos citados; la cobertura de cada archivo queda limitada a los segmentos incluidos en el paquete.
