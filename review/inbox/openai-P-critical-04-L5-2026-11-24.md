```json
{"juror_model":"gpt-6.1-terra","lens":"L5","mode":"packet","packets_or_files_reviewed":["P-critical-04"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"lessons/languages/regex.md","segment":"s-80d9adae2848-0070","severity":"critical","category":"safety-warning","english_excerpt":"(a grep, not a sandbox)","spanish_excerpt":"(un grep, un entorno aislado)","problem":"Se elimina la negación de la advertencia y se presenta una comprobación con grep como un entorno aislado.","learner_impact":"El lector puede ejecutar código peligroso creyendo que la comprobación proporciona aislamiento.","evidence":"El original dice explícitamente que no es un sandbox; la traducción afirma lo contrario.","proposed_fix":"Sustituir por «(un grep, no un entorno aislado)».","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-9b6914b3a2f9-0007","severity":"critical","category":"safety-warning","english_excerpt":"Failure experiments may leave half-written scratch files, so use a copy and a scratch data folder.","spanish_excerpt":null,"problem":"Falta la advertencia sobre archivos parcialmente escritos y la instrucción de usar un directorio de datos de prueba.","learner_impact":"El lector puede realizar experimentos de fallo sin separar sus datos de trabajo.","evidence":"La oración final del original no aparece en la traducción.","proposed_fix":"Restituir la advertencia y la instrucción de usar una copia y un directorio de datos de prueba.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/languages/regex.md","segment":"s-dabc65bd5fbe-0027","severity":"critical","category":"meaning","english_excerpt":"are **guaranteed** by the Perl regex documentation.","spanish_excerpt":"establece como comportamiento **permitido por la implementación**","problem":"La traducción cambia la garantía documentada por una clase de assurance distinta.","learner_impact":"El lector clasificará erróneamente las construcciones y el desenrollado de `local`.","evidence":"El original usa guaranteed y la traducción permitido por la implementación.","proposed_fix":"Usar la etiqueta «garantizado».","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-809da69ff036-0127","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** by the integer comparison in the trigger","spanish_excerpt":"**permitido por la implementación** por la comparación de enteros en el disparador","problem":"La comparación entera garantizada se clasifica como permitida por la implementación.","learner_impact":"El lector confundirá la garantía de la comparación con los requisitos separados de la cadena de disparadores.","evidence":"La misma fila distingue la comparación de los requisitos previos de la cadena y la transacción.","proposed_fix":"Sustituir la etiqueta por «garantizado».","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-3079f709622a-0084","severity":"critical","category":"meaning","english_excerpt":"Perl unwinds `local` on backtracking, not prints | **guaranteed**","spanish_excerpt":"Perl desenrolla `local` en el retroceso, no las impresiones | **permitido por la implementación**","problem":"La etiqueta de assurance cambia de garantizado a permitido por la implementación.","learner_impact":"El lector clasificará incorrectamente el comportamiento documentado de Perl.","evidence":"Las etiquetas de ambas filas son distintas.","proposed_fix":"Usar «garantizado».","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-73b57c54b104-0086","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** with SQLite constraint checks enabled","spanish_excerpt":"**permitido por la implementación** con las comprobaciones de restricciones de SQLite activadas","problem":"La traducción rebaja la garantía de la restricción de SQLite a otra clase de assurance.","learner_impact":"El lector creerá que el rechazo de la inserción depende de un comportamiento meramente permitido.","evidence":"El original condiciona la garantía a que las comprobaciones estén activadas; no la clasifica como implementation-permitted.","proposed_fix":"Usar «garantizado» y conservar la condición.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-f4eabb7d63a0-0088","severity":"critical","category":"meaning","english_excerpt":"tar ignores the checkpoint command's exit status | **accidentally exploited**","spanish_excerpt":"tar ignora el estado de salida del comando de punto de control | **garantizado**","problem":"Un comportamiento observado y aprovechado por accidente se presenta como garantizado.","learner_impact":"El lector puede depender de que tar ignore el estado de salida en otras versiones.","evidence":"La propia fila española dice que se observó en las versiones probadas; el original no promete más.","proposed_fix":"Usar «aprovechado por accidente».","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/languages/javascript.md","segment":"s-0a5bc85bc419-0027","severity":"critical","category":"omission","english_excerpt":"`node:sqlite` is a Node.js API, outside the language standard (**implementation-permitted**).","spanish_excerpt":null,"problem":"Falta la clasificación de `node:sqlite` y su distinción respecto del estándar del lenguaje.","learner_impact":"El lector pierde una advertencia sobre portabilidad y una etiqueta de assurance.","evidence":"La segunda oración inglesa no tiene correspondencia en el párrafo español.","proposed_fix":"Restituir la oración y la etiqueta «permitido por la implementación».","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-63f3e2257c1c-0062","severity":"critical","category":"meaning","english_excerpt":"Commit is not correctness.","spanish_excerpt":"La confirmación es corrección.","problem":"Se invierte la conclusión: confirmar datos no demuestra que se haya cumplido la regla.","learner_impact":"El lector puede interpretar una confirmación exitosa como prueba de corrección.","evidence":"El ejemplo anterior confirma cuatro tarjetas con total 40, pero el comprobador las rechaza.","proposed_fix":"Sustituir por «La confirmación no garantiza la corrección».","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-78a7d749b03d-0018","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Reunión`, `Coding`, `Debugging` y `Learning`.","problem":"La primera categoría se cambia por una forma no autorizada y se mezcla con categorías inglesas.","learner_impact":"El lector esperará un valor de categoría distinto del indicado en el resto del mismo párrafo.","evidence":"La quinta tarjeta del mismo segmento se identifica como `Meetings`; `Reunión` tampoco es la forma localizada autorizada.","proposed_fix":"Sustituir `Reunión` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/languages/forth.md","segment":"s-2062846e4955-0034","severity":"critical","category":"number-operator","english_excerpt":"`10 random 10 +` gives 10 to 19.","spanish_excerpt":"`10 random 10 +` da de 11 a 19.","problem":"El mínimo cambia de 10 a 11, contradiciendo la expresión y la especificación.","learner_impact":"El lector excluirá una salida válida de 10 horas y puede construir pruebas incorrectas.","evidence":"Si `random` devuelve 0, sumar 10 produce 10.","proposed_fix":"Sustituir «de 11 a 19» por «de 10 a 19».","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/languages/make-cmake.md","segment":"s-95780a6ef2eb-0042","severity":"major","category":"number-operator","english_excerpt":"the literal 41-character test","spanish_excerpt":"la prueba literal de 42 caracteres","problem":"Se cambia la longitud de la prueba literal de 41 a 42 caracteres.","learner_impact":"El lector interpretará incorrectamente cómo se detecta el cruce del límite.","evidence":"La prueba de la regla de parada en s-976cafb92a33-0034 también indica 41 `x`.","proposed_fix":"Cambiar «42 caracteres» por «41 caracteres».","confidence":"high","type":"defect"}
{"id":"F013","file":"lessons/languages/haskell.md","segment":"s-afcb746a5ac6-0008","severity":"major","category":"link-anchor","english_excerpt":"[L56-59](../../src/haskell/timecards.hs#L56-L59)","spanish_excerpt":"[L56-59](../../src/haskell/timecards.hs#L57-L59)","problem":"El destino del enlace omite la línea 56 aunque el texto visible conserva el intervalo original.","learner_impact":"El lector no llegará al mismo fragmento de código que indica la referencia.","evidence":"El ancla inglesa empieza en L56; la española empieza en L57.","proposed_fix":"Restituir el ancla `#L56-L59`.","confidence":"high","type":"defect"}
{"id":"F014","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-efa9ba95bc96-0100","severity":"major","category":"terminology","english_excerpt":"a subject, scaffold, tape or `cats:` list","spanish_excerpt":"una lista de sujetos, de andamios, de cintas o de `cats:`","problem":"La traducción convierte cuatro representaciones alternativas en listas de esas representaciones. Además, «sujetos» no identifica con claridad la cadena sobre la que se aplica la expresión regular.","learner_impact":"El lector puede pensar que cada implementación usa una lista de sujetos, andamios o cintas.","evidence":"En el original, list modifica solo a `cats:`; subject, scaffold y tape son alternativas independientes.","proposed_fix":"Distinguir una cadena de entrada, un andamio, una cinta o una lista `cats:` como alternativas.","confidence":"high","type":"defect"}
{"id":"F015","file":"lessons/study-guides/README.md","segment":"s-f104b97444a0-0007","severity":"minor","category":"glossary-violation","english_excerpt":"what is out of scope","spanish_excerpt":"lo que queda fuera del ámbito de la guía","problem":"Para lo que cubre una guía, el glosario exige «alcance», no «ámbito».","learner_impact":"El lector encuentra el término reservado para otro sentido técnico de scope.","evidence":"La entrada del glosario «scope (what a guide covers)» prescribe «alcance».","proposed_fix":"Usar «lo que queda fuera del alcance de la guía».","confidence":"high","type":"defect"}
{"id":"F016","file":"lessons/languages/regex.md","segment":"s-9eb2a057aa33-0035","severity":"minor","category":"glossary-violation","english_excerpt":"**their exit codes steer the match**","spanish_excerpt":"**sus códigos de salida dirigen la coincidencia**","problem":"El glosario exige «estado de salida» y prohíbe «código de salida».","learner_impact":"La terminología difiere de la usada para el mismo concepto en las guías.","evidence":"La entrada vinculante «exit status» prescribe «estado de salida».","proposed_fix":"Usar «sus estados de salida dirigen la coincidencia».","confidence":"high","type":"defect"}
{"id":"F017","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-d33eb34bac66-0004","severity":"minor","category":"register","english_excerpt":"Fill in the seven-question worksheet for any entry:","spanish_excerpt":"Completar la hoja de trabajo de siete preguntas de cualquier entrada:","problem":"Los seis resultados se expresan con infinitivos en lugar de los imperativos de tú exigidos por el perfil.","learner_impact":"Las instrucciones de aprendizaje no siguen el registro prescrito por la edición.","evidence":"La lista continúa con «Decir», «Agrupar», «Explicar», «Elegir» y «Etiquetar».","proposed_fix":"Convertir los verbos de la lista en imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F018","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-1e3cb5ca3b82-0004","severity":"minor","category":"register","english_excerpt":"Distinguish an effect that is *rolled back*","spanish_excerpt":"Distinguir un efecto *revertido*","problem":"La lista usa infinitivos para instrucciones en vez de imperativos de tú.","learner_impact":"El registro de los resultados de aprendizaje contradice el perfil de la edición.","evidence":"Los demás elementos empiezan también con infinitivos como «Explicar» y «Decir».","proposed_fix":"Convertir los verbos de la lista en imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F019","file":"lessons/study-guides/concepts/evaluation-demand-and-laziness.md","segment":"s-fd6eb3b63390-0004","severity":"minor","category":"register","english_excerpt":"Define eager, lazy by need, deferred and pull evaluation","spanish_excerpt":"Definir la evaluación inmediata, la perezosa, la diferida y la de demanda","problem":"Los resultados se formulan con infinitivos en vez de los imperativos de tú prescritos.","learner_impact":"El registro de la guía es inconsistente con las instrucciones de la edición.","evidence":"La lista continúa con «Explicar», «Predecir» y «Etiquetar».","proposed_fix":"Convertir los verbos de la lista en imperativos de tú.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Límite |
|---|---|---|
| P-critical-04 | Revisado completamente | Todos los segmentos proporcionados; no los archivos completos del repositorio |

## What I checked

- Comparé los segmentos EN y ES, sus elementos y filas visibles; identifiqué las omisiones y el cambio de ancla señalados.
- Revisé límites de 40, rangos de horas, categorías, negaciones y etiquetas de assurance.
- Revisé advertencias de seguridad, respuestas de ejercicios, etiquetas Mermaid y terminología frente al glosario.
- Contrasté las referencias y afirmaciones repetidas entre los segmentos disponibles.

## Systemic patterns

- Etiquetas de assurance cambiadas: F003, F004 y F005; también F006 y F007.
- Resultados de aprendizaje redactados en infinitivo: F017–F019; también `events-callbacks-and-reactive-control.md`, s-4d4d9d673cab-0004.

## Top 10 risks

1. F001 — Una comprobación con grep se presenta como aislamiento.
2. F002 — Falta una advertencia sobre experimentos de fallo.
3. F007 — Un comportamiento observado se presenta como garantizado.
4. F009 — Se afirma que confirmar equivale a corrección.
5. F010 — Una categoría protegida cambia de nombre.
6. F011 — El rango de horas excluye indebidamente 10.
7. F003 — La garantía de Perl cambia de clase.
8. F004 — La comparación de `tcl-weird` cambia de clase.
9. F005 — El desenrollado de `local` cambia de clase.
10. F006 — La garantía de la restricción de SQLite cambia de clase.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `lessons/languages/forth.md` | FAIL | Rango de horas incorrecto. |
| `lessons/languages/haskell.md` | FAIL | Ancla modificada. |
| `lessons/languages/javascript.md` | FAIL | Falta una clasificación de assurance. |
| `lessons/languages/lisp.md` | PASS | Sin defectos identificados en los segmentos recibidos. |
| `lessons/languages/m4.md` | PASS | Sin defectos identificados en los segmentos recibidos. |
| `lessons/languages/make-cmake.md` | FAIL | Longitud de prueba incorrecta. |
| `lessons/languages/regex.md` | FAIL | Advertencia de seguridad invertida y etiqueta cambiada. |
| `lessons/languages/tar.md` | PASS | Sin defectos identificados en los segmentos recibidos. |
| `lessons/languages/tcl.md` | PASS | Sin defectos identificados en los segmentos recibidos. |
| `lessons/patterns.md` | PASS | Sin defectos identificados en los segmentos recibidos. |
| `lessons/problems-overcome.md` | PASS | Sin defectos identificados en los segmentos recibidos. |
| `lessons/study-guides/README.md` | PASS-WITH-FIXES | Término de alcance contrario al glosario. |
| `lessons/study-guides/concepts/comparative-machine-design.md` | FAIL | Etiqueta de assurance y representación técnica incorrectas. |
| `lessons/study-guides/concepts/effects-errors-and-commitment.md` | FAIL | Advertencia omitida, negación invertida y etiquetas incorrectas. |
| `lessons/study-guides/concepts/evaluation-demand-and-laziness.md` | PASS-WITH-FIXES | Registro de instrucciones. |
| `lessons/study-guides/concepts/events-callbacks-and-reactive-control.md` | PASS-WITH-FIXES | Registro de instrucciones. |

## What I could not verify

- Los archivos completos, el código ejecutable y los destinos reales de los enlaces no están incluidos.
- No se pueden contar encabezados, diagramas o secciones completos a partir de fragmentos seleccionados.
- No se comprobó mediante ejecución el comportamiento de las implementaciones.

## Confidence

Alta en los defectos citados; limitada a los segmentos del paquete y a la comparación con sus originales.
