```json
{"juror_model":"gpt-6.1-terra","lens":"L3","mode":"packet","packets_or_files_reviewed":["P-critical-04"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"lessons/languages/forth.md","segment":"s-2062846e4955-0034","severity":"critical","category":"number-operator","english_excerpt":"`10 random 10 +` gives 10 to 19.","spanish_excerpt":"`10 random 10 +` da de 11 a 19.","problem":"El límite inferior cambió de 10 a 11 y contradice la expresión mostrada.","learner_impact":"El lector excluirá una salida válida y entenderá mal el rango de horas.","evidence":"Si `random` devuelve 0, la suma produce 10.","proposed_fix":"Sustituir «de 11 a 19» por «de 10 a 19».","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/languages/javascript.md","segment":"s-0a5bc85bc419-0027","severity":"critical","category":"omission","english_excerpt":"`node:sqlite` is a Node.js API, outside the language standard (**implementation-permitted**).","spanish_excerpt":"Etiquetas: el comportamiento de la semántica de `for`, `?:`, `&&`, el operador coma y las clausuras es **garantizado** por la especificación ECMAScript.","problem":"Falta la clasificación de `node:sqlite` como API ajena al estándar del lenguaje y permitida por la implementación.","learner_impact":"El lector pierde una distinción necesaria para evaluar la portabilidad.","evidence":"La segunda oración inglesa no aparece en la unidad española.","proposed_fix":"Añadir la oración omitida y su etiqueta **permitido por la implementación**.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/languages/regex.md","segment":"s-dabc65bd5fbe-0027","severity":"critical","category":"meaning","english_excerpt":"are **guaranteed** by the Perl regex documentation.","spanish_excerpt":"establece como comportamiento **permitido por la implementación**","problem":"La traducción cambia la garantía documentada por una clase distinta.","learner_impact":"El lector creerá que estas características dependen de una concesión de implementación.","evidence":"El inglés usa **guaranteed**, no **implementation-permitted**.","proposed_fix":"Cambiar la etiqueta a **garantizado**.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/languages/regex.md","segment":"s-80d9adae2848-0070","severity":"critical","category":"safety-warning","english_excerpt":"(a grep, not a sandbox)","spanish_excerpt":"(un grep, un entorno aislado)","problem":"Se eliminó la negación de la advertencia: la búsqueda se presenta como un entorno aislado.","learner_impact":"El lector puede confiar en `check.sh` como barrera de aislamiento y ejecutar contenido peligroso sin la protección necesaria.","evidence":"El inglés dice explícitamente «not a sandbox».","proposed_fix":"Cambiar el paréntesis a «(un grep, no un entorno aislado)».","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-9b6914b3a2f9-0007","severity":"critical","category":"safety-warning","english_excerpt":"Failure experiments may leave half-written scratch files, so use a copy and a scratch data folder.","spanish_excerpt":"Trabaja con copias ([Ejecutar cosas con seguridad](../../exercises.md#running-things-safely)).","problem":"Falta la advertencia sobre archivos parcialmente escritos y la instrucción de usar un directorio de datos de prueba.","learner_impact":"El lector puede hacer experimentos de fallo sin separar los datos que podrían quedar incompletos.","evidence":"La última oración inglesa no tiene equivalente en español; trabajar con copias no exige un directorio de prueba.","proposed_fix":"Añadir la advertencia y la instrucción sobre el directorio de datos de prueba.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-78a7d749b03d-0018","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Reunión`, `Coding`, `Debugging` y `Learning`.","problem":"`Reunión` no es una de las categorías permitidas y se mezcla con nombres ingleses; más adelante la misma unidad usa `Meetings`.","learner_impact":"El lector puede esperar o buscar una categoría que no corresponde a la salida descrita.","evidence":"La lista de la edición exige `Meetings` o, en una localización coherente, `Reuniones`; `Reunión` no es ninguna de ellas.","proposed_fix":"Sustituir `Reunión` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-809da69ff036-0127","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** by the integer comparison in the trigger","spanish_excerpt":"**permitido por la implementación** por la comparación de enteros en el disparador","problem":"La etiqueta de la comparación cambió de garantizada a permitida por la implementación.","learner_impact":"El lector atribuirá a una implementación una condición que el texto presenta como garantizada.","evidence":"La fila inglesa distingue esta comparación de los requisitos propios de la cadena de disparadores.","proposed_fix":"Sustituir la etiqueta por **garantizado**.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-3079f709622a-0084","severity":"critical","category":"meaning","english_excerpt":"| Perl unwinds `local` on backtracking, not prints | **guaranteed** | Documented Perl. |","spanish_excerpt":"| Perl desenrolla `local` en el retroceso, no las impresiones | **permitido por la implementación** | Perl documentado. |","problem":"La garantía documentada de Perl se convierte en comportamiento permitido por la implementación.","learner_impact":"El lector clasificará incorrectamente la garantía del desenrollado.","evidence":"La etiqueta inglesa de la misma fila es **guaranteed**.","proposed_fix":"Sustituir la etiqueta por **garantizado**.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-73b57c54b104-0086","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** with SQLite constraint checks enabled","spanish_excerpt":"**permitido por la implementación** con las comprobaciones de restricciones de SQLite activadas","problem":"La traducción rebaja la garantía condicionada de SQLite a una etiqueta diferente.","learner_impact":"El lector no reconocerá la garantía cuando las comprobaciones están activadas.","evidence":"La condición es la misma, pero el inglés dice **guaranteed**.","proposed_fix":"Sustituir la etiqueta por **garantizado**.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-f4eabb7d63a0-0088","severity":"critical","category":"meaning","english_excerpt":"| tar ignores the checkpoint command's exit status | **accidentally exploited** | Observed on the tested releases.","spanish_excerpt":"| tar ignora el estado de salida del comando de punto de control | **garantizado** | Observado en las versiones probadas.","problem":"Un comportamiento observado y aprovechado por accidente se presenta como garantizado.","learner_impact":"El lector puede depender de un comportamiento que el texto inglés no promete.","evidence":"La propia evidencia de la fila solo habla de versiones probadas.","proposed_fix":"Sustituir la etiqueta por **aprovechado por accidente**.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-63f3e2257c1c-0062","severity":"major","category":"meaning","english_excerpt":"Commit is not correctness.","spanish_excerpt":"La confirmación es corrección.","problem":"Se perdió la negación y se invirtió la conclusión central.","learner_impact":"El lector creerá que confirmar los datos demuestra que la ejecución es correcta.","evidence":"El ejemplo anterior confirma un total de 40 que el comprobador rechaza.","proposed_fix":"La confirmación no implica corrección.","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/languages/haskell.md","segment":"s-afcb746a5ac6-0008","severity":"major","category":"link-anchor","english_excerpt":"[L56-59](../../src/haskell/timecards.hs#L56-L59)","spanish_excerpt":"[L56-59](../../src/haskell/timecards.hs#L57-L59)","problem":"El destino del enlace comienza en la línea 57, aunque el texto visible y el enlace inglés dicen 56.","learner_impact":"El lector que sigue la referencia puede perder la primera línea pertinente.","evidence":"Los fragmentos `#L56-L59` y `#L57-L59` difieren.","proposed_fix":"Restaurar el destino `#L56-L59`.","confidence":"high","type":"defect"}
{"id":"F013","file":"lessons/languages/make-cmake.md","segment":"s-95780a6ef2eb-0042","severity":"major","category":"number-operator","english_excerpt":"the literal 41-character test","spanish_excerpt":"la prueba literal de 42 caracteres","problem":"La longitud de la prueba literal cambió de 41 a 42 caracteres.","learner_impact":"El lector puede reconstruir una prueba que detecte un umbral distinto.","evidence":"La misma oración relaciona la prueba con `x{41}`.","proposed_fix":"Sustituir «42 caracteres» por «41 caracteres».","confidence":"high","type":"defect"}
{"id":"F014","file":"lessons/languages/regex.md","segment":"s-9eb2a057aa33-0035","severity":"minor","category":"glossary-violation","english_excerpt":"**their exit codes steer the match**","spanish_excerpt":"**sus códigos de salida dirigen la coincidencia**","problem":"El glosario exige «estado de salida» y prohíbe «código de salida».","learner_impact":"El lector encuentra dos términos para el mismo concepto al comparar las guías.","evidence":"La entrada del glosario para «exit status» fija «estado de salida».","proposed_fix":"Usar «sus estados de salida».","confidence":"high","type":"defect"}
{"id":"F015","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-d33eb34bac66-0004","severity":"minor","category":"register","english_excerpt":"Fill in the seven-question worksheet for any entry:","spanish_excerpt":"Completar la hoja de trabajo de siete preguntas de cualquier entrada:","problem":"Los seis objetivos usan infinitivos en lugar de los imperativos de tú exigidos por el perfil.","learner_impact":"Las instrucciones cambian de registro respecto del resto de la edición.","evidence":"La lista continúa con «Decir», «Agrupar», «Explicar», «Elegir» y «Etiquetar».","proposed_fix":"Convertir los seis infinitivos iniciales en imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F016","file":"lessons/languages/lisp.md","segment":"s-bc532ea30e61-0030","severity":"minor","category":"playfulness","english_excerpt":"**The limit is baked into the design.**","spanish_excerpt":"**El límite está incorporado en el diseño.**","problem":"Puntuación 3/5: la imagen juguetona de «baked into» se vuelve una formulación plana, aunque conserva el sentido.","learner_impact":"El encabezado pierde parte de su carácter memorable para un programador latinoamericano.","evidence":"«Está incorporado» comunica la restricción sin conservar una imagen equivalente.","proposed_fix":"**El límite viene horneado en el diseño.**","confidence":"medium","type":"defect"}
{"id":"F017","file":"lessons/study-guides/concepts/evaluation-demand-and-laziness.md","segment":"s-fabfef6228bb-0018","severity":"minor","category":"playfulness","english_excerpt":"The crossing card is the awkward one, because you only know a card crosses by building it.","spanish_excerpt":"La tarjeta que cruza es la incómoda, porque solo sabes que una tarjeta cruza si la construyes.","problem":"Puntuación 3/5: «es la incómoda» resulta algo rígido y el matiz cómplice del original llega débilmente.","learner_impact":"La dificultad de la tarjeta se entiende, pero el guiño resulta poco natural.","evidence":"El calificativo aislado «la incómoda» personifica la tarjeta sin una expresión idiomática clara.","proposed_fix":"La tarjeta que cruza da trabajo: solo sabes que cruza después de construirla.","confidence":"medium","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Dónde se detuvo |
|---|---|---|
| P-critical-04: unidades de `lessons/languages/` | Revisado parcialmente | Se compararon las unidades mostradas; no se revisaron los archivos completos ni sus destinos. |
| P-critical-04: `lessons/patterns.md` y `lessons/problems-overcome.md` | Revisado parcialmente | Solo se revisaron las unidades mostradas. |
| P-critical-04: `lessons/study-guides/README.md` y guías de conceptos | Revisado parcialmente | Solo se revisaron las unidades mostradas; la última unidad disponible es la lista inicial de eventos. |

## What I checked

- Comparé las unidades EN y ES suministradas, incluidos los límites de 40, rangos, negaciones y etiquetas de garantía.
- Revisé las advertencias de seguridad, las categorías protegidas y los anclajes visibles.
- Comparé los elementos de las listas y las filas presentes en el paquete; no permite contar la estructura de los archivos completos.
- Revisé los encabezados e imágenes juguetonas disponibles. El paquete no incluye el registro de humor ni las notas prometidas para L3.
- Contrasté los términos visibles con el glosario y busqué cambios de registro.

## Systemic patterns

- Las etiquetas de garantía cambian de clase en varias filas: F003, F007–F010. En particular, F010 convierte una observación en garantía.
- Las guías de conceptos usan infinitivos para objetivos dirigidos al lector: F015; también ocurre en `effects-errors-and-commitment.md:9`, `evaluation-demand-and-laziness.md:9` y `events-callbacks-and-reactive-control.md:9`.

## Top 10 risks

1. F004 — Una comprobación con grep se presenta como aislamiento.
2. F010 — Un comportamiento observado se declara garantizado.
3. F005 — Falta una advertencia sobre datos parcialmente escritos.
4. F006 — Una categoría protegida tiene un nombre incorrecto.
5. F001 — El rango de horas excluye el valor 10.
6. F002 — Se omite la clasificación de `node:sqlite`.
7. F003 — La garantía de Perl cambia de clase.
8. F007 — La comparación de `tcl-weird` recibe otra etiqueta.
9. F008 — El desenrollado de Perl recibe otra etiqueta.
10. F009 — La restricción de SQLite recibe otra etiqueta.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `lessons/languages/forth.md` | FAIL | Rango numérico incorrecto. |
| `lessons/languages/haskell.md` | PASS-WITH-FIXES | Ancla de línea alterada. |
| `lessons/languages/javascript.md` | FAIL | Falta una clasificación de garantía. |
| `lessons/languages/lisp.md` | PASS-WITH-FIXES | Un encabezado pierde parte del efecto juguetón. |
| `lessons/languages/m4.md` | PASS | Sin hallazgos en las unidades suministradas. |
| `lessons/languages/make-cmake.md` | FAIL | Longitud incorrecta de una prueba literal. |
| `lessons/languages/regex.md` | FAIL | Advertencia de aislamiento invertida y garantía mal etiquetada. |
| `lessons/languages/tar.md` | PASS | Sin hallazgos en las unidades suministradas. |
| `lessons/languages/tcl.md` | PASS | Sin hallazgos en las unidades suministradas. |
| `lessons/patterns.md` | PASS | Sin hallazgos en las unidades suministradas. |
| `lessons/problems-overcome.md` | PASS | Sin hallazgos en las unidades suministradas. |
| `lessons/study-guides/README.md` | PASS | Sin hallazgos en las unidades suministradas. |
| `lessons/study-guides/concepts/comparative-machine-design.md` | FAIL | Etiqueta de garantía incorrecta. |
| `lessons/study-guides/concepts/effects-errors-and-commitment.md` | FAIL | Advertencia omitida, categorías incorrectas, negación perdida y etiquetas erróneas. |
| `lessons/study-guides/concepts/evaluation-demand-and-laziness.md` | PASS-WITH-FIXES | Registro de los objetivos y un pasaje juguetón mejorables. |
| `lessons/study-guides/concepts/events-callbacks-and-reactive-control.md` | PASS-WITH-FIXES | Los objetivos usan infinitivos en lugar de imperativos. |

Los veredictos se limitan a las unidades suministradas, no a los archivos completos.

## What I could not verify

- El registro de humor y sus notas no están incluidos; las puntuaciones se basan en los pasajes visibles.
- No están disponibles los archivos fuente, destinos de enlaces ni diagramas completos para comprobar líneas, anclas o comportamiento ejecutable.
- No puede comprobarse la estructura total de cada archivo a partir de fragmentos aislados.
- Las guías de conceptos restantes y el currículo no aparecen en el paquete.

## Confidence

**Media.** Las diferencias numéricas, de negación y de etiquetas son comprobables directamente; las valoraciones de humor son necesariamente subjetivas y la cobertura está limitada a fragmentos.
