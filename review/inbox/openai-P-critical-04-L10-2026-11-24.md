```json
{"juror_model":"gpt-6.1-terra","lens":"L10","mode":"packet","packets_or_files_reviewed":["P-critical-04"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"lessons/languages/regex.md","segment":"s-80d9adae2848-0070","severity":"critical","category":"safety-warning","english_excerpt":"`check.sh` rejects them (a grep, not a sandbox).","spanish_excerpt":"`check.sh` los rechaza (un grep, un entorno aislado).","problem":"La traducción elimina la negación y presenta la comprobación como un entorno aislado.","learner_impact":"El lector puede confiar en una protección de seguridad que el comprobador no ofrece.","evidence":"El original dice explícitamente \"not a sandbox\"; la versión española afirma lo contrario.","proposed_fix":"Sustituir el paréntesis por \"(un grep, no un entorno aislado)\".","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-9b6914b3a2f9-0007","severity":"critical","category":"safety-warning","english_excerpt":"Failure experiments may leave half-written scratch files, so use a copy and a scratch data folder.","spanish_excerpt":"Trabaja con copias ([Ejecutar cosas con seguridad](../../exercises.md#running-things-safely)).","problem":"Falta la advertencia final sobre archivos parcialmente escritos y la instrucción de usar un directorio de datos de prueba.","learner_impact":"El lector puede hacer experimentos de fallo sin separar los datos de trabajo.","evidence":"La oración inglesa sigue a \"Work on copies\"; no tiene correspondencia en el segmento español.","proposed_fix":"Restituir la advertencia y la instrucción de usar un directorio de datos de prueba.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-63f3e2257c1c-0062","severity":"critical","category":"meaning","english_excerpt":"Commit is not correctness.","spanish_excerpt":"La confirmación es corrección.","problem":"Se invierte la conclusión central al omitir la negación.","learner_impact":"El lector puede creer que confirmar los datos prueba que se cumplió la regla.","evidence":"El ejemplo anterior confirma e imprime un total de 40 que el comprobador rechaza.","proposed_fix":"La confirmación no garantiza la corrección.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/languages/regex.md","segment":"s-dabc65bd5fbe-0027","severity":"critical","category":"meaning","english_excerpt":"`(?{ })`, `(??{ })` and `local` unwinding are **guaranteed** by the Perl regex documentation.","spanish_excerpt":"la documentación de regex de Perl establece como comportamiento **permitido por la implementación** `(?{ })`, `(??{ })` y el deshacimiento de `local`.","problem":"La etiqueta cambia de garantizado a permitido por la implementación.","learner_impact":"El lector atribuye una garantía más débil a estas características documentadas.","evidence":"La fila de la guía sobre `local` en s-3079f709622a-0084 repite el mismo cambio de etiqueta.","proposed_fix":"Usar la etiqueta **garantizado** en ambos segmentos.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-809da69ff036-0127","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** by the integer comparison in the trigger","spanish_excerpt":"**permitido por la implementación** por la comparación de enteros en el disparador","problem":"La comparación entera pasa de garantizada a permitida por la implementación.","learner_impact":"El lector confunde la garantía de la comparación con los requisitos separados de la cadena de disparadores.","evidence":"La fila distingue explícitamente la comparación de los demás requisitos previos.","proposed_fix":"Cambiar la etiqueta a **garantizado**.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-73b57c54b104-0086","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** with SQLite constraint checks enabled","spanish_excerpt":"**permitido por la implementación** con las comprobaciones de restricciones de SQLite activadas","problem":"La garantía condicionada de SQLite cambia de clase.","learner_impact":"El lector puede creer que el rechazo de la inserción depende de una decisión no garantizada de la implementación.","evidence":"El original califica el comportamiento como garantizado cuando están activadas las comprobaciones.","proposed_fix":"Cambiar la etiqueta a **garantizado**.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-f4eabb7d63a0-0088","severity":"critical","category":"meaning","english_excerpt":"| tar ignores the checkpoint command's exit status | **accidentally exploited** |","spanish_excerpt":"| tar ignora el estado de salida del comando de punto de control | **garantizado** |","problem":"Un comportamiento observado y aprovechado por accidente se presenta como garantizado.","learner_impact":"El lector puede depender de un comportamiento que el texto inglés no promete.","evidence":"La propia fila española dice que se observó en las versiones probadas.","proposed_fix":"Cambiar la etiqueta a **aprovechado por accidente**.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/languages/javascript.md","segment":"s-0a5bc85bc419-0027","severity":"critical","category":"omission","english_excerpt":"`node:sqlite` is a Node.js API, outside the language standard (**implementation-permitted**).","spanish_excerpt":"Etiquetas: el comportamiento de la semántica de `for`, `?:`, `&&`, el operador coma y las clausuras es **garantizado** por la especificación ECMAScript.","problem":"Falta la oración que clasifica `node:sqlite` fuera del estándar del lenguaje y como permitido por la implementación.","learner_impact":"El lector pierde una distinción de garantías relevante para la portabilidad.","evidence":"El párrafo inglés contiene dos afirmaciones de garantía; el español solo conserva la primera.","proposed_fix":"Restituir la oración sobre `node:sqlite` y su etiqueta.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/languages/forth.md","segment":"s-2062846e4955-0034","severity":"critical","category":"number-operator","english_excerpt":"`10 random 10 +` gives 10 to 19.","spanish_excerpt":"`10 random 10 +` da de 11 a 19.","problem":"El extremo inferior cambia de 10 a 11 y contradice el rango `0..n-1` de la misma frase.","learner_impact":"El lector descarta una salida posible y puede calcular mal los casos límite.","evidence":"Si `10 random` produce 0, sumar 10 produce 10.","proposed_fix":"Cambiar \"de 11 a 19\" por \"de 10 a 19\".","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-78a7d749b03d-0018","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Reunión`, `Coding`, `Debugging` y `Learning`.","problem":"La primera categoría se cambia a `Reunión`, que no es una de las formas permitidas, y se mezcla con categorías inglesas.","learner_impact":"El lector puede esperar un valor de salida distinto del usado en el resto del pasaje.","evidence":"El mismo segmento identifica la quinta categoría como `Meetings`.","proposed_fix":"Sustituir `Reunión` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/languages/make-cmake.md","segment":"s-95780a6ef2eb-0042","severity":"major","category":"number-operator","english_excerpt":"the literal 41-character test","spanish_excerpt":"la prueba literal de 42 caracteres","problem":"La longitud de la prueba literal cambia de 41 a 42 caracteres.","learner_impact":"El lector puede construir una prueba que no corresponde al umbral descrito.","evidence":"La fila s-976cafb92a33-0034 también describe un literal de 41 `x`.","proposed_fix":"Cambiar \"42 caracteres\" por \"41 caracteres\".","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/languages/haskell.md","segment":"s-afcb746a5ac6-0008","severity":"major","category":"link-anchor","english_excerpt":"[L56-59](../../src/haskell/timecards.hs#L56-L59)","spanish_excerpt":"[L56-59](../../src/haskell/timecards.hs#L57-L59)","problem":"El destino del enlace omite la línea 56 aunque el texto visible promete las líneas 56 a 59.","learner_impact":"El lector llega a un rango de código distinto del indicado.","evidence":"Los fragmentos del enlace son `#L56-L59` en inglés y `#L57-L59` en español.","proposed_fix":"Restaurar el fragmento `#L56-L59`.","confidence":"high","type":"defect"}
{"id":"F013","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-efa9ba95bc96-0100","severity":"major","category":"meaning","english_excerpt":"a subject, scaffold, tape or `cats:` list, now with `Meetings` repeated","spanish_excerpt":"una lista de sujetos, de andamios, de cintas o de `cats:`, ahora con `Meetings` repetido","problem":"La traducción convierte cuatro representaciones alternativas en listas de sujetos, andamios o cintas.","learner_impact":"El lector puede entender mal dónde están almacenados los nombres en cada implementación.","evidence":"En el original, \"list\" solo califica a `cats:`; las demás alternativas son un sujeto, un andamio o una cinta.","proposed_fix":"Distinguir un sujeto, un andamio, una cinta o una lista `cats:`.","confidence":"high","type":"defect"}
{"id":"F014","file":"lessons/languages/regex.md","segment":"s-9eb2a057aa33-0035","severity":"minor","category":"glossary-violation","english_excerpt":"**their exit codes steer the match**","spanish_excerpt":"**sus códigos de salida dirigen la coincidencia**","problem":"Se usa \"códigos de salida\" para el concepto cuyo término obligatorio es \"estado de salida\".","learner_impact":"El lector encuentra dos términos para el mismo concepto técnico.","evidence":"El glosario prohíbe expresamente \"código de salida\" para exit status.","proposed_fix":"Usar \"estados de salida\".","confidence":"high","type":"defect"}
{"id":"F015","file":"lessons/study-guides/README.md","segment":"s-f104b97444a0-0007","severity":"minor","category":"glossary-violation","english_excerpt":"what is out of scope.","spanish_excerpt":"lo que queda fuera del ámbito de la guía.","problem":"Para lo que cubre una guía, el glosario exige \"alcance\", no \"ámbito\".","learner_impact":"Se pierde la distinción terminológica entre alcance de una guía y ámbito de programación.","evidence":"El glosario asigna \"alcance\" a \"scope (what a guide covers)\".","proposed_fix":"Usar \"lo que queda fuera del alcance de la guía\".","confidence":"high","type":"defect"}
{"id":"F016","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-d33eb34bac66-0004","severity":"minor","category":"register","english_excerpt":"Fill in the seven-question worksheet for any entry:","spanish_excerpt":"Completar la hoja de trabajo de siete preguntas de cualquier entrada:","problem":"Los seis resultados de aprendizaje usan infinitivos en lugar de las formas imperativas de tú exigidas por el perfil.","learner_impact":"Las instrucciones no mantienen el registro del resto de la edición.","evidence":"La lista continúa con \"Decir\", \"Agrupar\", \"Explicar\", \"Elegir\" y \"Etiquetar\"; el mismo patrón aparece en otras guías.","proposed_fix":"Convertir los seis verbos iniciales a imperativos de tú.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Alcance |
|---|---|---|
| P-critical-04: todos los segmentos suministrados | Revisados íntegramente | Comparación de los fragmentos, no de los archivos completos |
| Destinos de enlaces y código fuente | No revisados | No incluidos en el paquete |

## What I checked

- Comparé los elementos y filas EN/ES suministrados, incluidas las omisiones dentro de párrafos.
- Revisé límites de 40, rangos, negaciones, advertencias y etiquetas de garantía.
- Comparé los destinos de enlaces visibles y las etiquetas Mermaid suministradas con sus originales.
- Revisé términos del glosario, categorías protegidas, registro y residuos de prosa inglesa.

## Systemic patterns

- Cambios de clase de garantía: regex, s-dabc65bd5fbe-0027; diseño comparativo, s-809da69ff036-0127; efectos, s-f4eabb7d63a0-0088.
- Infinitivos en listas de instrucciones: s-d33eb34bac66-0004, s-1e3cb5ca3b82-0004 y s-fd6eb3b63390-0004.

## Top 10 risks

1. F001: el comprobador se presenta falsamente como entorno aislado.
2. F002: falta una advertencia para experimentos de fallo.
3. F003: se afirma que la confirmación equivale a corrección.
4. F007: un comportamiento observado se presenta como garantizado.
5. F004: garantías de Perl rebajadas.
6. F005: garantía de la comparación rebajada.
7. F006: garantía de restricciones de SQLite rebajada.
8. F008: falta la clasificación de `node:sqlite`.
9. F009: rango incorrecto de horas en Forth.
10. F010: categoría de salida alterada.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `lessons/languages/forth.md` | FAIL | Rango numérico incorrecto. |
| `lessons/languages/haskell.md` | PASS-WITH-FIXES | Fragmento de enlace alterado. |
| `lessons/languages/javascript.md` | FAIL | Falta una clasificación de garantía. |
| `lessons/languages/lisp.md` | PASS | Sin hallazgos en los segmentos suministrados. |
| `lessons/languages/m4.md` | PASS | Sin hallazgos en los segmentos suministrados. |
| `lessons/languages/make-cmake.md` | PASS-WITH-FIXES | Longitud de prueba incorrecta. |
| `lessons/languages/regex.md` | FAIL | Advertencia de seguridad invertida y garantía cambiada. |
| `lessons/languages/tar.md` | PASS | Sin hallazgos en los segmentos suministrados. |
| `lessons/languages/tcl.md` | PASS | Sin hallazgos en los segmentos suministrados. |
| `lessons/patterns.md` | PASS | Sin hallazgos en los segmentos suministrados. |
| `lessons/problems-overcome.md` | PASS | Sin hallazgos en los segmentos suministrados. |
| `lessons/study-guides/README.md` | PASS-WITH-FIXES | Término de alcance inconsistente con el glosario. |
| `lessons/study-guides/concepts/comparative-machine-design.md` | FAIL | Garantía cambiada y representación técnica confusa. |
| `lessons/study-guides/concepts/effects-errors-and-commitment.md` | FAIL | Advertencia omitida, negación invertida y garantías cambiadas. |
| `lessons/study-guides/concepts/evaluation-demand-and-laziness.md` | PASS-WITH-FIXES | Lista inicial en infinitivo. |
| `lessons/study-guides/concepts/events-callbacks-and-reactive-control.md` | PASS-WITH-FIXES | Lista inicial en infinitivo. |

## What I could not verify

- La existencia y el contenido de los destinos internos, incluidos los encabezados y sus anclas.
- El contenido real de los archivos de código, la salida ejecutable y los diagramas Mermaid completos.
- Los recuentos estructurales de archivos completos: el paquete solo contiene segmentos seleccionados.

## Confidence

**Media**: las diferencias citadas son comprobables directamente, pero la integridad de enlaces, código y estructura completa requiere acceso al repositorio.
