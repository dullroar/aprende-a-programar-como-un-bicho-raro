```json
{"juror_model":"gpt-6.1-terra","lens":"L2","mode":"packet","packets_or_files_reviewed":["P-critical-04"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"lessons/languages/forth.md","segment":"s-2062846e4955-0034","severity":"critical","category":"number-operator","english_excerpt":"`10 random 10 +` gives 10 to 19.","spanish_excerpt":"`10 random 10 +` da de 11 a 19.","problem":"El límite inferior cambió de 10 a 11.","learner_impact":"El lector creerá que una tarjeta de 10 horas es imposible.","evidence":"Si `random` devuelve 0, la expresión produce 10.","proposed_fix":"Cambia «de 11 a 19» por «de 10 a 19».","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/languages/javascript.md","segment":"s-0a5bc85bc419-0027","severity":"critical","category":"omission","english_excerpt":"`node:sqlite` is a Node.js API, outside the language standard (**implementation-permitted**).","spanish_excerpt":null,"problem":"Falta toda la oración que clasifica `node:sqlite` y explica su alcance.","learner_impact":"El lector pierde la distinción entre una API de Node y las garantías del estándar del lenguaje.","evidence":"El párrafo español termina después de la garantía de ECMAScript.","proposed_fix":"Restituye la oración y la etiqueta «permitido por la implementación».","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/languages/regex.md","segment":"s-dabc65bd5fbe-0027","severity":"critical","category":"meaning","english_excerpt":"are **guaranteed** by the Perl regex documentation.","spanish_excerpt":"como comportamiento **permitido por la implementación** `(?{ })`, `(??{ })` y el deshacimiento de `local`.","problem":"La traducción cambia la clase de garantía de documentada y garantizada a permitida por la implementación.","learner_impact":"El lector atribuirá una garantía menor a estas características de Perl.","evidence":"Las etiquetas fijas correspondientes son «garantizado» y «permitido por la implementación», respectivamente.","proposed_fix":"Usa «garantizado» para las tres características.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/languages/regex.md","segment":"s-80d9adae2848-0070","severity":"critical","category":"safety-warning","english_excerpt":"(a grep, not a sandbox).","spanish_excerpt":"(un grep, un entorno aislado).","problem":"Se omitió la negación de la advertencia de seguridad.","learner_impact":"El lector puede creer que la comprobación con grep aísla la ejecución.","evidence":"El original dice expresamente que no es un sandbox.","proposed_fix":"Cambia el paréntesis por «(un grep, no un entorno aislado)».","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-809da69ff036-0127","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** by the integer comparison in the trigger","spanish_excerpt":"**permitido por la implementación** por la comparación de enteros en el disparador","problem":"La comparación de enteros está clasificada como garantizada en el original, no como permitida por la implementación.","learner_impact":"El lector confundirá la garantía de la comparación con los requisitos separados de la cadena de disparadores.","evidence":"La fila conserva `NEW.running_total <= 40`, pero cambia su etiqueta.","proposed_fix":"Sustituye la etiqueta por «garantizado».","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-9b6914b3a2f9-0007","severity":"critical","category":"safety-warning","english_excerpt":"Failure experiments may leave half-written scratch files, so use a copy and a scratch data folder.","spanish_excerpt":null,"problem":"Falta la advertencia sobre archivos parcialmente escritos y el uso de una carpeta de datos de prueba.","learner_impact":"El lector puede ejecutar experimentos de fallo sin preparar un directorio de prueba separado.","evidence":"El párrafo español termina después de la instrucción de trabajar con copias.","proposed_fix":"Restituye la advertencia y la instrucción de usar una carpeta de datos de prueba.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-78a7d749b03d-0018","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Reunión`, `Coding`, `Debugging` y `Learning`.","problem":"La primera categoría protegida se cambia a `Reunión`, una forma no autorizada, y luego el mismo párrafo usa `Meetings`.","learner_impact":"El lector puede esperar una categoría que el programa no imprime o interpretar que son dos categorías distintas.","evidence":"Las formas autorizadas son `Meetings` o, en archivos de código localizado, `Reuniones`; no se permite mezclarlas.","proposed_fix":"Usa `Meetings` en la enumeración, coherente con la quinta tarjeta del mismo párrafo.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-63f3e2257c1c-0062","severity":"critical","category":"meaning","english_excerpt":"Commit is not correctness.","spanish_excerpt":"La confirmación es corrección.","problem":"Se pierde la negación y se invierte la conclusión técnica.","learner_impact":"El lector puede creer que confirmar datos demuestra que cumplen la regla.","evidence":"El ejemplo anterior confirma e imprime un total de 40 que el comprobador rechaza.","proposed_fix":"Sustituye la oración por «La confirmación no implica corrección».","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-3079f709622a-0084","severity":"critical","category":"meaning","english_excerpt":"| Perl unwinds `local` on backtracking, not prints | **guaranteed** |","spanish_excerpt":"| Perl desenrolla `local` en el retroceso, no las impresiones | **permitido por la implementación** |","problem":"La etiqueta garantizada cambia a permitida por la implementación.","learner_impact":"El lector clasificará incorrectamente la garantía del desenrollado de `local`.","evidence":"La misma propiedad se atribuye a Perl documentado en ambas versiones.","proposed_fix":"Sustituye la etiqueta por «garantizado».","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-73b57c54b104-0086","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** with SQLite constraint checks enabled","spanish_excerpt":"**permitido por la implementación** con las comprobaciones de restricciones de SQLite activadas","problem":"Se cambia la garantía de la restricción SQLite bajo la condición indicada.","learner_impact":"El lector puede tratar como dependiente de la implementación un rechazo garantizado bajo esa condición.","evidence":"Ambas filas especifican que las comprobaciones de restricciones están activadas.","proposed_fix":"Sustituye la etiqueta por «garantizado».","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-f4eabb7d63a0-0088","severity":"critical","category":"meaning","english_excerpt":"| tar ignores the checkpoint command's exit status | **accidentally exploited** |","spanish_excerpt":"| tar ignora el estado de salida del comando de punto de control | **garantizado** |","problem":"Un comportamiento observado y no prometido se presenta como garantizado.","learner_impact":"El lector puede depender de un comportamiento de tar que el texto original no garantiza.","evidence":"La última celda conserva que se observó en las versiones probadas.","proposed_fix":"Sustituye la etiqueta por «aprovechado por accidente».","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/languages/haskell.md","segment":"s-afcb746a5ac6-0008","severity":"major","category":"link-anchor","english_excerpt":"[L56-59](../../src/haskell/timecards.hs#L56-L59)","spanish_excerpt":"[L56-59](../../src/haskell/timecards.hs#L57-L59)","problem":"El destino del enlace pierde la línea 56, aunque su texto sigue indicando L56-59.","learner_impact":"El enlace puede ocultar la primera línea de la implementación citada.","evidence":"El ancla inglesa empieza en `#L56-L59`; la española, en `#L57-L59`.","proposed_fix":"Restituye el destino `../../src/haskell/timecards.hs#L56-L59`.","confidence":"high","type":"defect"}
{"id":"F013","file":"lessons/languages/make-cmake.md","segment":"s-95780a6ef2eb-0042","severity":"major","category":"number-operator","english_excerpt":"the literal 41-character test","spanish_excerpt":"la prueba literal de 42 caracteres","problem":"La longitud de la prueba literal cambia de 41 a 42 caracteres.","learner_impact":"El lector puede reconstruir incorrectamente la prueba del límite.","evidence":"La unidad s-976cafb92a33-0034 también describe un literal de 41 `x`.","proposed_fix":"Cambia «42 caracteres» por «41 caracteres».","confidence":"high","type":"defect"}
{"id":"F014","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-efa9ba95bc96-0100","severity":"major","category":"meaning","english_excerpt":"a subject, scaffold, tape or `cats:` list, now with `Meetings` repeated","spanish_excerpt":"una lista de sujetos, de andamios, de cintas o de `cats:`, ahora con `Meetings` repetido","problem":"La traducción convierte cuatro representaciones alternativas en listas de sujetos, andamios o cintas.","learner_impact":"El lector puede buscar listas de esas estructuras en vez de identificar el sujeto, el andamio, la cinta o la lista `cats:`.","evidence":"En inglés, «list» solo califica a `cats:`; «subject», «scaffold» y «tape» son alternativas.","proposed_fix":"Distingue el sujeto, el andamio, la cinta y la lista `cats:` como alternativas.","confidence":"high","type":"defect"}
{"id":"F015","file":"lessons/study-guides/README.md","segment":"s-f104b97444a0-0007","severity":"minor","category":"glossary-violation","english_excerpt":"what is out of scope.","spanish_excerpt":"lo que queda fuera del ámbito de la guía.","problem":"Para lo que cubre una guía, el glosario exige «alcance», no «ámbito».","learner_impact":"El lector encuentra un término distinto del fijado para el alcance de una guía.","evidence":"La entrada del glosario distingue «scope (what a guide covers)» de «scope» de programación.","proposed_fix":"Usa «lo que queda fuera del alcance de la guía».","confidence":"high","type":"defect"}
{"id":"F016","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-d33eb34bac66-0004","severity":"minor","category":"register","english_excerpt":"Fill in the seven-question worksheet for any entry:","spanish_excerpt":"Completar la hoja de trabajo de siete preguntas de cualquier entrada:","problem":"Los seis objetivos usan infinitivos en lugar de imperativos de tú.","learner_impact":"Las instrucciones no siguen el registro uniforme de la edición.","evidence":"Los puntos empiezan por «Completar», «Decir», «Agrupar», «Explicar», «Elegir» y «Etiquetar».","proposed_fix":"Convierte los seis verbos iniciales a imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F017","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-1e3cb5ca3b82-0004","severity":"minor","category":"register","english_excerpt":"Distinguish an effect that is *rolled back*","spanish_excerpt":"Distinguir un efecto *revertido*","problem":"Los seis objetivos usan infinitivos en lugar de imperativos de tú.","learner_impact":"Las instrucciones no siguen el registro uniforme de la edición.","evidence":"Los puntos empiezan por «Distinguir», «Explicar», «Explicar», «Explicar», «Decir» y «Etiquetar».","proposed_fix":"Convierte los seis verbos iniciales a imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F018","file":"lessons/study-guides/concepts/evaluation-demand-and-laziness.md","segment":"s-fd6eb3b63390-0004","severity":"minor","category":"register","english_excerpt":"Define eager, lazy by need, deferred and pull evaluation,","spanish_excerpt":"Definir la evaluación inmediata, la perezosa, la diferida y la de demanda","problem":"Los seis objetivos usan infinitivos en lugar de imperativos de tú.","learner_impact":"Las instrucciones no siguen el registro uniforme de la edición.","evidence":"Los puntos empiezan por «Definir», «decir», «Explicar», «Explicar», «Predecir» y «Etiquetar».","proposed_fix":"Convierte los seis verbos iniciales a imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F019","file":"lessons/languages/regex.md","segment":"s-9eb2a057aa33-0035","severity":"minor","category":"glossary-violation","english_excerpt":"**their exit codes steer the match**","spanish_excerpt":"**sus códigos de salida dirigen la coincidencia**","problem":"Para exit status, el glosario prescribe «estado de salida» y prohíbe «código de salida».","learner_impact":"El lector encuentra un término incompatible con el usado para el mismo concepto en las guías.","evidence":"El segmento s-80d9adae2848-0070 y la tabla s-8be8513dfeed-0087 tratan estados de salida.","proposed_fix":"Usa «sus estados de salida dirigen la coincidencia».","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Dónde terminó |
|---|---|---|
| P-critical-04: todos los segmentos suministrados | Revisado completamente | Hasta s-4d4d9d673cab-0004; revisión limitada a los extractos del paquete |
| Archivos completos del repositorio | No revisados | No incluidos en el paquete |

## What I checked

- Comparé las unidades EN y ES, incluidas las listas de varios puntos y las filas de tabla; busqué oraciones omitidas, duplicadas y cambios de orden.
- Conté la estructura visible, no la estructura de los archivos completos:

| Estructura visible | EN | ES |
|---|---:|---:|
| Listas numeradas completas de objetivos: puntos en cada una de las cuatro guías | 6 | 6 |
| Lista de estructura de la guía README: puntos | 11 | 11 |
| Autoevaluación comparativa: puntos | 4 | 4 |
| Autoevaluación de evaluación: puntos | 4 | 4 |
| Oraciones de etiquetas en s-0a5bc85bc419-0027 | 2 | 1 |
| Oraciones de seguridad en s-9b6914b3a2f9-0007 | 6 | 5 |

- Revisé las comparaciones con 40, los rangos de horas, las garantías, las advertencias de seguridad y las respuestas de ejercicios visibles.
- Comparé los enlaces y tokens protegidos dentro de cada unidad; comprobé los textos Mermaid suministrados.
- Revisé las órdenes de tú, el glosario y los pasajes lúdicos visibles.

## Systemic patterns

- Las etiquetas de garantía cambian de clase en varias tablas: F003, F005 y F009–F011.
- Los objetivos de las guías usan infinitivos en lugar de imperativos: F016–F018; también ocurre en `events-callbacks-and-reactive-control.md`, s-4d4d9d673cab-0004.
- Dos omisiones eliminan información completa de garantía o seguridad: F002 y F006.

## Top 10 risks

1. F004 — La comprobación con grep se presenta erróneamente como entorno aislado.
2. F006 — Falta una advertencia sobre experimentos de fallo y archivos parcialmente escritos.
3. F011 — Un comportamiento accidental de tar se presenta como garantizado.
4. F008 — Se afirma que confirmar datos implica corrección.
5. F001 — Se excluyen incorrectamente las tarjetas de 10 horas.
6. F007 — Se altera una categoría protegida.
7. F002 — Se omite la clasificación de `node:sqlite`.
8. F003 — Se rebaja la garantía de las características de regex de Perl.
9. F005 — Se clasifica mal la garantía de la comparación del disparador.
10. F009–F010 — Dos propiedades garantizadas se clasifican como permitidas por la implementación.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `lessons/languages/forth.md` | FAIL | Rango numérico incorrecto. |
| `lessons/languages/haskell.md` | PASS-WITH-FIXES | Ancla de línea modificada. |
| `lessons/languages/javascript.md` | FAIL | Falta una clasificación de garantía. |
| `lessons/languages/lisp.md` | PASS | Sin defectos detectados en los extractos. |
| `lessons/languages/m4.md` | PASS | Sin defectos detectados en los extractos. |
| `lessons/languages/make-cmake.md` | FAIL | Longitud incorrecta de la prueba literal. |
| `lessons/languages/regex.md` | FAIL | Negación de seguridad y etiqueta de garantía incorrectas. |
| `lessons/languages/tar.md` | PASS | Sin defectos detectados en los extractos. |
| `lessons/languages/tcl.md` | PASS | Sin defectos detectados en los extractos. |
| `lessons/patterns.md` | PASS | Sin defectos detectados en los extractos. |
| `lessons/problems-overcome.md` | PASS | Sin defectos detectados en los extractos. |
| `lessons/study-guides/README.md` | PASS-WITH-FIXES | Término de alcance no conforme al glosario. |
| `lessons/study-guides/concepts/comparative-machine-design.md` | FAIL | Etiqueta de garantía incorrecta y representación técnica alterada. |
| `lessons/study-guides/concepts/effects-errors-and-commitment.md` | FAIL | Advertencia omitida, negación invertida y garantías incorrectas. |
| `lessons/study-guides/concepts/evaluation-demand-and-laziness.md` | PASS-WITH-FIXES | Objetivos en infinitivo. |
| `lessons/study-guides/concepts/events-callbacks-and-reactive-control.md` | PASS-WITH-FIXES | Objetivos en infinitivo, como en F016–F018. |

## What I could not verify

- Los archivos completos, el número total de secciones, bloques de código, diagramas, admoniciones y enlaces fuera de los extractos.
- Los destinos reales de los enlaces ni la ejecución de los programas: el paquete no incluye el repositorio.
- Las fases BICHO en contexto: el paquete aporta los hechos de edición, pero no unidades de currículo que permitan contrastarlas.
- El límite de palabras para cada oración de los archivos completos.

## Confidence

**Alta** para los defectos citados y las comparaciones de estructura visibles; la cobertura de los archivos completos no puede inferirse de este paquete.
