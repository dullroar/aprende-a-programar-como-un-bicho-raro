```json
{"juror_model":"gpt-6.1-terra","lens":"L10","mode":"packet","packets_or_files_reviewed":["P-critical-05"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"lessons/study-guides/languages/apl.md","segment":"s-3894643a82b3-0038","severity":"critical","category":"mermaid","english_excerpt":"A boolean Alive is 1 while the total is 40 or less.","spanish_excerpt":"Un booleano Alive vale 1 mientras el total pase de 40.","problem":"La descripción accesible invierte la condición de Alive: dice que vale 1 cuando el total supera 40.","learner_impact":"El lector entenderá que la cadena continúa después de superar el límite, en lugar de continuar hasta superarlo.","evidence":"Con total 40, EN indica Alive = 1; ES indica que la condición todavía no se cumple. Con 41 ocurre lo contrario.","proposed_fix":"Un booleano Alive vale 1 mientras el total no pase de 40.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/languages/apl.md","segment":"s-78a7d749b03d-0019","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Reunión`, `Coding`, `Debugging` y `Learning`.","problem":"La primera categoría usa un valor distinto tanto del original como de la forma localizada autorizada, y se mezcla con tres valores ingleses.","learner_impact":"El lector puede esperar o buscar una categoría de salida que no corresponde a la especificación del archivo.","evidence":"En el mismo párrafo la quinta categoría es `Meetings`; la edición tampoco autoriza `Reunión` como valor localizado.","proposed_fix":"Sustituye `Reunión` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-ae09976e8fec-0073","severity":"critical","category":"cross-file","english_excerpt":"| `find-posix` visits a directory created while traversal is in progress | **accidentally exploited** |","spanish_excerpt":"| `find-posix` visita un directorio creado mientras el recorrido está en curso | **garantizado** |","problem":"La etiqueta convierte un comportamiento aprovechado por accidente en uno garantizado.","learner_impact":"El lector puede confiar en que el recorrido observará directorios creados durante su ejecución.","evidence":"La explicación de la misma fila dice que POSIX no promete nada sobre ese cambio; el recuento de la entrada también la clasifica como aprovechada por accidente.","proposed_fix":"Sustituye **garantizado** por **aprovechado por accidente**.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-44ce4fa9edaa-0075","severity":"critical","category":"meaning","english_excerpt":"| The `pcre2grep` callout script feature | **implementation-permitted** |","spanish_excerpt":"| La función de script de *callout* `pcre2grep` | **aprovechado por accidente** |","problem":"La función permitida por la implementación se etiqueta como aprovechada por accidente.","learner_impact":"El lector confundirá una opción de compilación con un comportamiento que nadie prometió.","evidence":"La fila inglesa dice implementation-permitted y explica que es una opción de compilación.","proposed_fix":"Sustituye **aprovechado por accidente** por **permitido por la implementación**.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-be081fd76b8c-0077","severity":"critical","category":"cross-file","english_excerpt":"| A sed regex used as a clock | **accidentally exploited** |","spanish_excerpt":"| Una expresión regular de sed usada como reloj | **garantizado** |","problem":"La etiqueta presenta como garantizado un reloj que aprovecha accidentalmente un precipicio de rendimiento.","learner_impact":"El lector puede esperar una temporización garantizada entre máquinas.","evidence":"La misma fila advierte que varía según la CPU; formal-languages-and-weird-machines.md, s-c3c4959e89b3-0063, lo clasifica como aprovechado por accidente.","proposed_fix":"Sustituye **garantizado** por **aprovechado por accidente**.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/languages/apl.md","segment":"s-698d7f9c4523-0020","severity":"major","category":"omission","english_excerpt":"The program counts the cards for which it is true and then adds one, to include the card that crosses.","spanish_excerpt":"Es verdadera para 40.","problem":"Falta la explicación de que el programa suma una tarjeta al conteo para conservar la que cruza el límite.","learner_impact":"En este punto el lector no recibe la operación que explica cómo se incluye la tarjeta final.","evidence":"La unidad española termina después de afirmar que la comparación es verdadera para 40; la oración final inglesa no aparece.","proposed_fix":"Añade la explicación del conteo y de la suma de una tarjeta.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-6199dfca85fb-0048","severity":"major","category":"omission","english_excerpt":"This program has no fixed list of four names, so it continues.","spanish_excerpt":"Con cuatro tarjetas de 10 horas el total es 40, y `40 > 40` es falso, así que `total-updated` programa una quinta `generate`.","problem":"Se omitió la explicación de por qué una lista fija de cuatro nombres no impide continuar.","learner_impact":"El lector pierde una distinción relevante frente a las implementaciones que sí agotan su suministro de nombres.","evidence":"La unidad española termina con la programación de la quinta generación; la oración inglesa sobre la lista no tiene equivalente.","proposed_fix":"Añade que este programa no tiene una lista fija de cuatro nombres y por eso continúa.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-5f09ec557f43-0049","severity":"major","category":"omission","english_excerpt":"Source, manuals and tests support the individual claims.","spanish_excerpt":"La clave `assurance` del README de cada entrada registra la dependencia más débil del mecanismo.","problem":"Falta la oración que identifica las fuentes de evidencia de las afirmaciones individuales.","learner_impact":"El lector no recibe la distinción entre la etiqueta del README y la evidencia que respalda cada afirmación.","evidence":"La unidad española solo contiene la primera de las dos oraciones inglesas.","proposed_fix":"Añade que el código fuente, los manuales y las pruebas respaldan las afirmaciones individuales.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-035bc06951b0-0019","severity":"minor","category":"protected-token","english_excerpt":"The category of card *n* is `(n - 1) % 4`, so a fifth card is Meetings again.","spanish_excerpt":"La categoría de la tarjeta *n* es `(n - 1) % 4`, así que una quinta tarjeta vuelve a ser Meetings.","problem":"El valor de categoría aparece sin el formato de código exigido por la edición.","learner_impact":"El lector recibe una presentación inconsistente del valor literal de salida.","evidence":"En la especificación del mismo archivo la categoría aparece como `Meetings`.","proposed_fix":"Escribe `Meetings` como código.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/state-and-control-beyond-variables.md","segment":"s-47f65dc793ba-0007","severity":"minor","category":"register","english_excerpt":"Read the source first and run it in the sandbox first","spanish_excerpt":"Lea primero el código fuente y ejecútalo antes","problem":"La instrucción mezcla el imperativo de usted con el tratamiento de tú exigido.","learner_impact":"La instrucción cambia de tratamiento dentro de la misma frase.","evidence":"«Lea» es de usted; «ejecútalo» es de tú.","proposed_fix":"Sustituye «Lea» por «Lee».","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-54afffd395e7-0038","severity":"minor","category":"omission","english_excerpt":"That is the whole subject in one incident: authority comes from how you run the program.","spanish_excerpt":"El script se restauró desde Git, y el README de sed ahora trae una advertencia: ejecútalo solo mediante su envoltorio o con un destino `3>` explícito.","problem":"Se omite la conclusión que conecta el incidente con el concepto de autoridad.","learner_impact":"El lector recibe el incidente y la advertencia, pero no su conclusión explícita sobre la autoridad.","evidence":"La unidad española termina con la advertencia; la última oración inglesa no aparece.","proposed_fix":"Añade la conclusión de que la autoridad depende de cómo se ejecuta el programa.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Revisión | Límite |
|---|---|---|
| P-critical-05: cinco guías de conceptos y la guía de APL | Completamente revisado como extracto | Solo las unidades suministradas; no se revisaron los archivos completos ni los destinos de los enlaces. |

## What I checked

- Comparé las unidades EN y ES, incluidos los elementos de lista, las filas de tabla y las oraciones finales.
- Verifiqué las cinco especificaciones de tarjetas presentes, el caso de exactamente 40 y las etiquetas de garantía.
- Comparé los cuatro textos Mermaid suministrados, incluida la descripción accesible de APL.
- Revisé los destinos y fragmentos de enlace visibles en busca de cambios respecto al inglés; comprobé también los identificadores, comandos y valores de categoría visibles.
- Revisé las advertencias de seguridad, las respuestas de ejercicios y las trazas suministradas.
- Busqué problemas de glosario, registro, legibilidad y voz en los extractos.

## Systemic patterns

- **Etiquetas de garantía invertidas:** tres filas de `portability-abstraction-and-cost.md` clasifican de forma incorrecta `find-posix`, `pcre2grep` y el reloj de sed (F003–F005).
- **Oraciones explicativas omitidas:** faltan explicaciones sobre el suministro de nombres, la evidencia y el conteo de APL (F006–F008).

## Top 10 risks

1. F001 — La descripción Mermaid invierte la condición de parada de APL.
2. F002 — La especificación de APL mezcla valores de categoría y cambia `Meetings`.
3. F003 — `find-posix` se presenta como garantizado sin garantía POSIX.
4. F005 — El reloj de sed se presenta como garantizado pese a depender del rendimiento.
5. F004 — La opción de `pcre2grep` recibe una clase de garantía incorrecta.
6. F006 — Falta el paso que incluye la tarjeta que cruza el límite.
7. F007 — Falta la explicación del suministro de nombres en eventos.
8. F008 — Falta la identificación de las fuentes de evidencia.
9. F011 — Falta la conclusión de seguridad sobre la autoridad.
10. F009 — Un valor de categoría no está marcado como código.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `concepts/events-callbacks-and-reactive-control.md` | PASS-WITH-FIXES | Omisión explicativa y formato de categoría. |
| `concepts/formal-languages-and-weird-machines.md` | PASS | No encontré defectos verificables en las unidades suministradas. |
| `concepts/portability-abstraction-and-cost.md` | FAIL | Tres clases de garantía incorrectas y una omisión. |
| `concepts/reading-adversarial-programs.md` | PASS-WITH-FIXES | Falta la conclusión de un incidente de seguridad. |
| `concepts/state-and-control-beyond-variables.md` | PASS-WITH-FIXES | Mezcla de tratamientos en una instrucción. |
| `languages/apl.md` | FAIL | Condición invertida en Mermaid, categoría incorrecta y explicación omitida. |

## What I could not verify

- La existencia, el contenido y los anclajes de las secciones de destino: el paquete no incluye esos archivos.
- La estructura completa de los documentos, los diagramas Mermaid completos ni la integridad de código o compilación fuera de las unidades suministradas.
- Si los entornos aislados citados limitan efectivamente el acceso al sistema anfitrión.
- Las fases BICHO en otros archivos: no aparecen unidades de currículo en este paquete.

## Confidence

**Alta** para las diferencias citadas entre las unidades EN y ES; limitada al extracto para los veredictos y la revisión de enlaces.
