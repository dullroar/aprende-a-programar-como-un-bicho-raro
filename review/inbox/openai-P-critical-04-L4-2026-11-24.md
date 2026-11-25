```json
{"juror_model":"gpt-6.1-terra","lens":"L4","mode":"packet","packets_or_files_reviewed":["P-critical-04"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"lessons/languages/regex.md","segment":"s-80d9adae2848-0070","severity":"critical","category":"safety-warning","english_excerpt":"(a grep, not a sandbox)","spanish_excerpt":"(un grep, un entorno aislado)","problem":"La traducción elimina la negación y presenta el filtro grep como un entorno aislado.","learner_impact":"Puede confiar en una protección que la comprobación no proporciona.","evidence":"El original dice explícitamente que grep no es un sandbox.","proposed_fix":"Sustituye el paréntesis por \"(un grep, no un entorno aislado)\".","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-9b6914b3a2f9-0007","severity":"critical","category":"safety-warning","english_excerpt":"Failure experiments may leave half-written scratch files, so use a copy and a scratch data folder.","spanish_excerpt":"Trabaja con copias ([Ejecutar cosas con seguridad](../../exercises.md#running-things-safely)).","problem":"Falta la advertencia sobre archivos parcialmente escritos y la instrucción de usar un directorio de datos de prueba.","learner_impact":"Puede hacer experimentos de fallo sin separar los datos de trabajo.","evidence":"La última oración inglesa no tiene correspondencia en español.","proposed_fix":"Restituye la advertencia y la instrucción de usar una copia y un directorio de datos de prueba.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-63f3e2257c1c-0062","severity":"critical","category":"meaning","english_excerpt":"Commit is not correctness.","spanish_excerpt":"La confirmación es corrección.","problem":"Se invierte la conclusión al eliminar la negación.","learner_impact":"Puede creer que confirmar datos demuestra que la ejecución cumple la regla.","evidence":"El ejemplo inmediatamente anterior confirma un total de 40 que el comprobador rechaza.","proposed_fix":"La confirmación no demuestra corrección.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/languages/forth.md","segment":"s-2062846e4955-0034","severity":"critical","category":"number-operator","english_excerpt":"`10 random 10 +` gives 10 to 19.","spanish_excerpt":"`10 random 10 +` da de 11 a 19.","problem":"El límite inferior cambia de 10 a 11.","learner_impact":"Descarta una duración válida y predice mal el resultado de la expresión.","evidence":"Si `random` devuelve 0, la suma produce 10.","proposed_fix":"Cambia \"de 11 a 19\" por \"de 10 a 19\".","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/languages/regex.md","segment":"s-dabc65bd5fbe-0027","severity":"critical","category":"meaning","english_excerpt":"Tags: `(?{ })`, `(??{ })` and `local` unwinding are **guaranteed** by the Perl regex documentation.","spanish_excerpt":"Etiquetas: la documentación de regex de Perl establece como comportamiento **permitido por la implementación** `(?{ })`, `(??{ })` y el deshacimiento de `local`.","problem":"La etiqueta cambia de garantizado a permitido por la implementación.","learner_impact":"Clasifica incorrectamente la garantía de los mecanismos de Perl.","evidence":"El original dice **guaranteed**; la traducción usa otra etiqueta fija.","proposed_fix":"Usa **garantizado** y el término del glosario para el desenrollado.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-809da69ff036-0127","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** by the integer comparison in the trigger","spanish_excerpt":"**permitido por la implementación** por la comparación de enteros en el disparador","problem":"La garantía de la comparación se cambia a otra clase de aseguramiento.","learner_impact":"Puede creer que continuar en 40 depende de un permiso de implementación.","evidence":"La comparación `NEW.running_total <= 40` incluye 40; el original la etiqueta **guaranteed**.","proposed_fix":"Sustituye la etiqueta por **garantizado**.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-3079f709622a-0084","severity":"critical","category":"meaning","english_excerpt":"| Perl unwinds `local` on backtracking, not prints | **guaranteed** |","spanish_excerpt":"| Perl desenrolla `local` en el retroceso, no las impresiones | **permitido por la implementación** |","problem":"La fila asigna a la misma afirmación una clase de aseguramiento distinta de la inglesa.","learner_impact":"Clasifica erróneamente el desenrollado de `local`.","evidence":"El original usa **guaranteed**, no implementation-permitted.","proposed_fix":"Sustituye la etiqueta por **garantizado**.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-73b57c54b104-0086","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** with SQLite constraint checks enabled","spanish_excerpt":"**permitido por la implementación** con las comprobaciones de restricciones de SQLite activadas","problem":"La traducción rebaja la garantía de la restricción de SQLite.","learner_impact":"Puede interpretar como dependiente de la implementación un fallo garantizado bajo la condición indicada.","evidence":"Ambas versiones condicionan la afirmación a que las comprobaciones estén activadas, pero usan etiquetas distintas.","proposed_fix":"Sustituye la etiqueta por **garantizado**.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-f4eabb7d63a0-0088","severity":"critical","category":"meaning","english_excerpt":"| tar ignores the checkpoint command's exit status | **accidentally exploited** |","spanish_excerpt":"| tar ignora el estado de salida del comando de punto de control | **garantizado** |","problem":"Un comportamiento observado y aprovechado por accidente se presenta como garantizado.","learner_impact":"Puede depender de ese comportamiento como si estuviera prometido.","evidence":"La propia fila dice que se observó en las versiones probadas; el original usa **accidentally exploited**.","proposed_fix":"Sustituye la etiqueta por **aprovechado por accidente**.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/languages/javascript.md","segment":"s-0a5bc85bc419-0027","severity":"critical","category":"omission","english_excerpt":"`node:sqlite` is a Node.js API, outside the language standard (**implementation-permitted**).","spanish_excerpt":"Etiquetas: el comportamiento de la semántica de `for`, `?:`, `&&`, el operador coma y las clausuras es **garantizado** por la especificación ECMAScript.","problem":"Falta la oración que clasifica `node:sqlite` como API de Node ajena al estándar del lenguaje.","learner_impact":"No recibe la distinción de garantía necesaria para esa dependencia.","evidence":"El párrafo español termina después de la etiqueta ECMAScript.","proposed_fix":"Añade la oración sobre `node:sqlite` y su etiqueta **permitido por la implementación**.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-78a7d749b03d-0018","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Reunión`, `Coding`, `Debugging` y `Learning`.","problem":"La primera categoría mezcla una forma traducida no autorizada con nombres ingleses; además contradice el `Meetings` posterior del mismo párrafo.","learner_impact":"Puede esperar una categoría distinta de la que muestra el programa.","evidence":"La edición exige `Meetings` o, en una localización íntegra, `Reuniones`; `Reunión` no es ninguna de las dos.","proposed_fix":"Sustituye `Reunión` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/languages/make-cmake.md","segment":"s-95780a6ef2eb-0042","severity":"major","category":"number-operator","english_excerpt":"the literal 41-character test","spanish_excerpt":"la prueba literal de 42 caracteres","problem":"La longitud de la prueba cambia de 41 a 42 caracteres.","learner_impact":"Puede construir o interpretar una prueba que ya no corresponde al umbral descrito.","evidence":"La fila s-976cafb92a33-0034 identifica el literal como 41 `x`.","proposed_fix":"Cambia \"42 caracteres\" por \"41 caracteres\".","confidence":"high","type":"defect"}
{"id":"F013","file":"lessons/languages/haskell.md","segment":"s-afcb746a5ac6-0008","severity":"major","category":"link-anchor","english_excerpt":"[L56-59](../../src/haskell/timecards.hs#L56-L59)","spanish_excerpt":"[L56-59](../../src/haskell/timecards.hs#L57-L59)","problem":"El destino comienza en la línea 57 aunque el original y el texto del enlace indican la 56.","learner_impact":"El enlace omite la primera línea del fragmento señalado.","evidence":"El ancla cambió de `#L56-L59` a `#L57-L59`.","proposed_fix":"Restaura el ancla `#L56-L59`.","confidence":"high","type":"defect"}
{"id":"F014","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-efa9ba95bc96-0100","severity":"major","category":"meaning","english_excerpt":"a subject, scaffold, tape or `cats:` list, now with `Meetings` repeated","spanish_excerpt":"una lista de sujetos, de andamios, de cintas o de `cats:`, ahora con `Meetings` repetido","problem":"La traducción convierte cuatro posibles representaciones en listas de sujetos, andamios o cintas; en el original solo `cats:` es una lista.","learner_impact":"Puede buscar estructuras de lista donde se describen una cadena sujeto, un andamiaje o una cinta.","evidence":"En inglés, \"list\" modifica `cats:`, no las tres alternativas anteriores.","proposed_fix":"Distingue una cadena sujeto, un andamiaje, una cinta y una lista `cats:`.","confidence":"high","type":"defect"}
{"id":"F015","file":"lessons/study-guides/README.md","segment":"s-f104b97444a0-0007","severity":"minor","category":"glossary-violation","english_excerpt":"what is out of scope","spanish_excerpt":"lo que queda fuera del ámbito de la guía","problem":"Para el alcance de una guía, el glosario exige \"alcance\", no \"ámbito\".","learner_impact":"Encuentra un término que la edición reserva para el ámbito de programación.","evidence":"La entrada del glosario distingue explícitamente ambos sentidos de \"scope\".","proposed_fix":"Usa \"lo que queda fuera del alcance de la guía\".","confidence":"high","type":"defect"}
{"id":"F016","file":"lessons/languages/regex.md","segment":"s-9eb2a057aa33-0035","severity":"minor","category":"glossary-violation","english_excerpt":"**their exit codes steer the match**","spanish_excerpt":"**sus códigos de salida dirigen la coincidencia**","problem":"El glosario exige \"estado de salida\" y prohíbe \"código de salida\" para este concepto.","learner_impact":"Encuentra terminología distinta de la usada en las demás explicaciones de estados de procesos.","evidence":"La entrada vinculante de \"exit status\" especifica \"estado de salida\".","proposed_fix":"Usa \"sus estados de salida dirigen la coincidencia\".","confidence":"high","type":"defect"}
{"id":"F017","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-d33eb34bac66-0004","severity":"minor","category":"style-profile","english_excerpt":"Fill in the seven-question worksheet for any entry:","spanish_excerpt":"Completar la hoja de trabajo de siete preguntas de cualquier entrada:","problem":"La lista emplea infinitivos en lugar de los imperativos de tú exigidos por el perfil; el patrón continúa en los seis resultados.","learner_impact":"Las instrucciones pierden la forma directa y consistente del resto de la edición.","evidence":"La misma unidad continúa con \"Decir\", \"Agrupar\", \"Explicar\", \"Elegir\" y \"Etiquetar\".","proposed_fix":"Convierte los verbos iniciales de los seis elementos en imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F018","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-4d4d9d673cab-0004","severity":"minor","category":"style-profile","english_excerpt":"Say, for an entry, whether the program, the consumer or the producer chooses what runs next.","spanish_excerpt":"Decir, para una entrada, si el programa, el consumidor o el productor decide qué se ejecuta después.","problem":"La lista usa infinitivos en lugar de imperativos de tú, como en otras guías.","learner_impact":"Las instrucciones no siguen el registro directo establecido para la edición.","evidence":"Los elementos siguientes empiezan con \"Explicar\", \"Hacer\", \"Explicar\", \"Distinguir\" y \"Etiquetar\".","proposed_fix":"Convierte los verbos iniciales de los seis elementos en imperativos de tú.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Dónde se detuvo |
|---|---|---|
| P-critical-04 | Revisado parcialmente | Se revisaron todas las unidades mostradas, priorizando límites, garantías, seguridad, términos y claridad; no se realizó un conteo exhaustivo de palabras ni una comparación estructural de los archivos completos. |

## What I checked

- Comparé las unidades EN y ES disponibles, incluidos los ejemplos de exactamente 40 y las excepciones de LINQ y XAML.
- Revisé las etiquetas de aseguramiento, las advertencias de seguridad y las respuestas de ejercicios presentes.
- Comparé los números, las categorías, los identificadores y los destinos de enlace visibles.
- Revisé los fragmentos de Mermaid y los resultados de aprendizaje visibles para detectar problemas de claridad y registro.
- Comparé los elementos y filas mostrados; el paquete no contiene los archivos completos para un inventario estructural integral.

## Systemic patterns

- Cambios de clase de aseguramiento: F005, F006 y F007; también F008 y F009.
- Infinitivos en listas de instrucciones: F017 y F018. El mismo patrón aparece en `effects-errors-and-commitment.md:9` y `evaluation-demand-and-laziness.md:9`.
- La terminología vinculante se desvía en el alcance de una guía y los estados de salida: F015 y F016.

## Top 10 risks

1. F001 — Se presenta un grep como entorno aislado.
2. F002 — Falta una advertencia sobre experimentos de fallo.
3. F003 — Se afirma que la confirmación implica corrección.
4. F004 — Se excluyen erróneamente las tarjetas de 10 horas.
5. F009 — Un comportamiento accidental se presenta como garantizado.
6. F005 — La garantía documentada de Perl cambia de clase.
7. F006 — La comparación que continúa en 40 recibe otra etiqueta.
8. F007 — El desenrollado de Perl recibe otra etiqueta.
9. F008 — Una restricción de SQLite recibe otra etiqueta.
10. F010 — Se omite la clasificación de `node:sqlite`.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `lessons/languages/forth.md` | FAIL | Intervalo numérico incorrecto. |
| `lessons/languages/haskell.md` | PASS-WITH-FIXES | Ancla de línea alterada. |
| `lessons/languages/javascript.md` | FAIL | Falta una clasificación de aseguramiento. |
| `lessons/languages/lisp.md` | PASS | Sin hallazgos en las unidades mostradas. |
| `lessons/languages/m4.md` | PASS | Sin hallazgos en las unidades mostradas. |
| `lessons/languages/make-cmake.md` | PASS-WITH-FIXES | Longitud incorrecta de la prueba literal. |
| `lessons/languages/regex.md` | FAIL | Advertencia de seguridad invertida y etiqueta incorrecta. |
| `lessons/languages/tar.md` | PASS | Sin hallazgos en las unidades mostradas. |
| `lessons/languages/tcl.md` | PASS | Sin hallazgos en las unidades mostradas. |
| `lessons/patterns.md` | PASS | Sin hallazgos en las unidades mostradas. |
| `lessons/problems-overcome.md` | PASS | Sin hallazgos en las unidades mostradas. |
| `lessons/study-guides/README.md` | PASS-WITH-FIXES | Término de alcance contrario al glosario. |
| `lessons/study-guides/concepts/comparative-machine-design.md` | FAIL | Etiqueta de garantía incorrecta. |
| `lessons/study-guides/concepts/effects-errors-and-commitment.md` | FAIL | Negación, seguridad, categoría y garantías alteradas. |
| `lessons/study-guides/concepts/evaluation-demand-and-laziness.md` | PASS-WITH-FIXES | Infinitivos reiterados en instrucciones. |
| `lessons/study-guides/concepts/events-callbacks-and-reactive-control.md` | PASS-WITH-FIXES | Infinitivos reiterados en instrucciones. |

## What I could not verify

- Los archivos completos, sus recuentos estructurales y los destinos reales de los enlaces no están incluidos.
- No se proporcionan el código ejecutable ni los diagramas Mermaid completos.
- Los veredictos se limitan a las unidades mostradas; no certifican los archivos completos.
- No conté exhaustivamente las palabras de todas las oraciones frente al límite de 29.

## Confidence

**Alta** para los defectos citados: se comprueban directamente contra el original o los hechos de la edición. **Media** para la cobertura global, porque el paquete contiene solo fragmentos.
