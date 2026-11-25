```json
{"juror_model":"gpt-6.1-terra","lens":"L8","mode":"packet","packets_or_files_reviewed":["P-critical-04"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"lessons/languages/forth.md","segment":"s-2062846e4955-0034","severity":"critical","category":"number-operator","english_excerpt":"`10 random 10 +` gives 10 to 19.","spanish_excerpt":"`10 random 10 +` da de 11 a 19.","problem":"El límite inferior cambió de 10 a 11, en contradicción con la expresión y la especificación.","learner_impact":"El lector creerá que una tarjeta nunca puede tener 10 horas.","evidence":"Si `random` devuelve 0, la expresión produce 10.","proposed_fix":"Cambia «de 11 a 19» por «de 10 a 19».","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/languages/javascript.md","segment":"s-0a5bc85bc419-0027","severity":"critical","category":"omission","english_excerpt":"`node:sqlite` is a Node.js API, outside the language standard (**implementation-permitted**).","spanish_excerpt":null,"problem":"Falta la clasificación de `node:sqlite` y su distinción respecto del estándar del lenguaje.","learner_impact":"El lector pierde una garantía y puede atribuir la API al estándar ECMAScript.","evidence":"El párrafo español termina tras la etiqueta de la semántica de ECMAScript.","proposed_fix":"Restituye la oración sobre `node:sqlite` con la etiqueta «permitido por la implementación».","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/languages/regex.md","segment":"s-dabc65bd5fbe-0027","severity":"critical","category":"meaning","english_excerpt":"`(?{ })`, `(??{ })` and `local` unwinding are **guaranteed** by the Perl regex documentation.","spanish_excerpt":"la documentación de regex de Perl establece como comportamiento **permitido por la implementación** `(?{ })`, `(??{ })` y el deshacimiento de `local`.","problem":"La traducción cambia la clasificación de garantizado a permitido por la implementación.","learner_impact":"El lector atribuirá una garantía distinta a los mecanismos de Perl.","evidence":"La etiqueta inglesa es **guaranteed**; la española es **permitido por la implementación**.","proposed_fix":"Usa la etiqueta «garantizado».","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/languages/regex.md","segment":"s-80d9adae2848-0070","severity":"critical","category":"safety-warning","english_excerpt":"`check.sh` rejects them (a grep, not a sandbox).","spanish_excerpt":"`check.sh` los rechaza (un grep, un entorno aislado).","problem":"Se perdió la negación que advierte que la comprobación no es un entorno aislado.","learner_impact":"El lector puede confiar en `check.sh` como protección de aislamiento.","evidence":"El inglés dice «not a sandbox»; el español afirma «un entorno aislado».","proposed_fix":"Sustituye el paréntesis por «(un grep, no un entorno aislado)».","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-9b6914b3a2f9-0007","severity":"critical","category":"safety-warning","english_excerpt":"Failure experiments may leave half-written scratch files, so use a copy and a scratch data folder.","spanish_excerpt":null,"problem":"Falta la advertencia sobre archivos parcialmente escritos y el uso de un directorio de datos de prueba.","learner_impact":"El lector puede no prever los residuos de los experimentos ni separar sus datos.","evidence":"El párrafo español termina después de la instrucción de trabajar con copias.","proposed_fix":"Restituye la advertencia y la instrucción de usar un directorio de datos de prueba.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-78a7d749b03d-0018","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Reunión`, `Coding`, `Debugging` y `Learning`.","problem":"La primera categoría se cambió por un valor no autorizado y se mezcla con categorías inglesas.","learner_impact":"El lector buscará una categoría distinta de la salida esperada.","evidence":"En el mismo párrafo la quinta tarjeta pertenece a `Meetings`; `Reunión` no es ninguna de las formas permitidas.","proposed_fix":"Sustituye `Reunión` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-63f3e2257c1c-0062","severity":"critical","category":"meaning","english_excerpt":"Commit is not correctness.","spanish_excerpt":"La confirmación es corrección.","problem":"Se eliminó la negación de la conclusión sobre la confirmación.","learner_impact":"El lector puede creer que confirmar los datos demuestra que se cumplió la regla.","evidence":"El ejemplo anterior se confirma con total 40 y el comprobador lo rechaza.","proposed_fix":"La confirmación no es corrección.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-809da69ff036-0127","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** by the integer comparison in the trigger","spanish_excerpt":"**permitido por la implementación** por la comparación de enteros en el disparador","problem":"La comparación entera garantizada se clasifica como permitida por la implementación.","learner_impact":"El lector confundirá la garantía de la comparación con los requisitos de la cadena de disparadores.","evidence":"La fila inglesa etiqueta esta afirmación como **guaranteed**.","proposed_fix":"Cambia la etiqueta a «garantizado».","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-3079f709622a-0084","severity":"critical","category":"meaning","english_excerpt":"| Perl unwinds `local` on backtracking, not prints | **guaranteed** | Documented Perl. |","spanish_excerpt":"| Perl desenrolla `local` en el retroceso, no las impresiones | **permitido por la implementación** | Perl documentado. |","problem":"La garantía documentada de Perl se rebajó a permitida por la implementación.","learner_impact":"El lector atribuirá una clasificación equivocada al desenrollado de `local`.","evidence":"La fila inglesa dice **guaranteed**.","proposed_fix":"Cambia la etiqueta a «garantizado».","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-73b57c54b104-0086","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** with SQLite constraint checks enabled","spanish_excerpt":"**permitido por la implementación** con las comprobaciones de restricciones de SQLite activadas","problem":"La traducción cambia la clasificación de la restricción activada.","learner_impact":"El lector creerá que el rechazo de la inserción tiene una garantía más débil.","evidence":"La etiqueta inglesa es **guaranteed**.","proposed_fix":"Cambia la etiqueta a «garantizado».","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-f4eabb7d63a0-0088","severity":"critical","category":"meaning","english_excerpt":"| tar ignores the checkpoint command's exit status | **accidentally exploited** |","spanish_excerpt":"| tar ignora el estado de salida del comando de punto de control | **garantizado** |","problem":"Un comportamiento observado y aprovechado por accidente se presenta como garantizado.","learner_impact":"El lector puede depender de un comportamiento que no se promete.","evidence":"La fila inglesa dice **accidentally exploited** y la evidencia habla de versiones probadas.","proposed_fix":"Cambia la etiqueta a «aprovechado por accidente».","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/languages/haskell.md","segment":"s-afcb746a5ac6-0008","severity":"major","category":"link-anchor","english_excerpt":"[L56-59](../../src/haskell/timecards.hs#L56-L59)","spanish_excerpt":"[L56-59](../../src/haskell/timecards.hs#L57-L59)","problem":"El destino del enlace empieza en la línea 57 aunque el texto visible y el original indican la 56.","learner_impact":"El enlace omite la primera línea del intervalo señalado.","evidence":"Los fragmentos `#L56-L59` y `#L57-L59` difieren.","proposed_fix":"Restituye el destino `#L56-L59`.","confidence":"high","type":"defect"}
{"id":"F013","file":"lessons/languages/make-cmake.md","segment":"s-95780a6ef2eb-0042","severity":"major","category":"number-operator","english_excerpt":"the literal 41-character test","spanish_excerpt":"la prueba literal de 42 caracteres","problem":"La longitud de la prueba literal cambió de 41 a 42 caracteres.","learner_impact":"El lector entenderá mal cómo se detecta que el total pasa de 40.","evidence":"La misma explicación menciona `x{41}`; la regla de parada usa la palabra 41.","proposed_fix":"Cambia «42 caracteres» por «41 caracteres».","confidence":"high","type":"defect"}
{"id":"F014","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-efa9ba95bc96-0100","severity":"major","category":"meaning","english_excerpt":"a subject, scaffold, tape or `cats:` list, now with `Meetings` repeated","spanish_excerpt":"una lista de sujetos, de andamios, de cintas o de `cats:`, ahora con `Meetings` repetido","problem":"La traducción convierte cuatro representaciones alternativas en listas de sujetos, andamios o cintas.","learner_impact":"El lector puede identificar mal las estructuras que suministran las categorías.","evidence":"En inglés solo `cats:` modifica a «list»; «subject», «scaffold» y «tape» son alternativas.","proposed_fix":"Distingue una cadena sujeto, un andamio, una cinta y una lista `cats:` como alternativas.","confidence":"high","type":"defect"}
{"id":"F015","file":"lessons/study-guides/README.md","segment":"s-f104b97444a0-0007","severity":"minor","category":"glossary-violation","english_excerpt":"what is out of scope.","spanish_excerpt":"lo que queda fuera del ámbito de la guía.","problem":"Para lo que cubre una guía el glosario exige «alcance», no «ámbito».","learner_impact":"El lector encuentra un término distinto del fijado para la cobertura de una guía.","evidence":"El glosario distingue «scope (what a guide covers)» de «scope» de programación.","proposed_fix":"Usa «lo que queda fuera del alcance de la guía».","confidence":"high","type":"defect"}
{"id":"F016","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-d33eb34bac66-0004","severity":"minor","category":"style-profile","english_excerpt":"Fill in the seven-question worksheet for any entry:","spanish_excerpt":"Completar la hoja de trabajo de siete preguntas de cualquier entrada:","problem":"La lista de instrucciones usa infinitivos en lugar de imperativos de tú; ocurre también en los otros cinco elementos de la unidad.","learner_impact":"Las instrucciones no mantienen el registro prescrito de la edición.","evidence":"Los elementos empiezan con «Completar», «Decir», «Agrupar», «Explicar», «Elegir» y «Etiquetar».","proposed_fix":"Convierte los verbos iniciales de los seis elementos a imperativos de tú.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Alcance o punto de parada |
|---|---|---|
| P-critical-04: unidades de `lessons/languages/` | Revisado completamente | Solo las unidades suministradas, no los archivos completos. |
| P-critical-04: `lessons/patterns.md` y `lessons/problems-overcome.md` | Revisado completamente | Solo las unidades suministradas. |
| P-critical-04: `lessons/study-guides/README.md` y guías de conceptos | Revisado completamente | Solo las unidades suministradas. |
| Currículo y diagrama de fases | No revisados | El paquete no incluye sus textos ni diagramas. |

## What I checked

- Leí los datos de edición: BICHO, orden y semanas de fases, límite de 29 palabras y regla congelada de tarjetas.
- Comparé las unidades EN/ES suministradas, sus elementos y filas visibles; comprobé omisiones, números, negaciones, condiciones y etiquetas de garantía.
- Revisé las referencias de código y enlaces visibles por diferencias entre EN y ES, y los textos Mermaid incluidos.
- Busqué nombres y letras de fases en contextos curriculares; no se suministran pasajes que permitan contrastarlos.
- Revisé las advertencias de seguridad, las respuestas de ejercicios y la terminología de mayor riesgo. No conté exhaustivamente las palabras de cada oración.

## Systemic patterns

- Hay cambios de etiquetas de garantía en varias tablas y explicaciones: F003, F008–F011.
- Las listas de objetivos emplean infinitivos en vez de imperativos: además de F016, aparece el mismo patrón en `effects-errors-and-commitment.md:9`, `evaluation-demand-and-laziness.md:9` y `events-callbacks-and-reactive-control.md:9`.

## Top 10 risks

1. F004 — Un filtro se presenta como entorno aislado.
2. F005 — Falta una advertencia sobre residuos de experimentos.
3. F011 — Un comportamiento observado se presenta como garantizado.
4. F007 — Se afirma lo contrario sobre confirmación y corrección.
5. F001 — El intervalo de horas excluye incorrectamente 10.
6. F006 — Una categoría protegida cambia de nombre.
7. F002 — Se omite la clasificación de `node:sqlite`.
8. F003 — Se altera la garantía documentada de Perl.
9. F008 — Se altera la garantía de la comparación de `tcl-weird`.
10. F010 — Se altera la garantía de una restricción SQLite.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `lessons/languages/forth.md` | FAIL | Límite numérico incorrecto. |
| `lessons/languages/haskell.md` | PASS-WITH-FIXES | Ancla alterada. |
| `lessons/languages/javascript.md` | FAIL | Falta una clasificación de garantía. |
| `lessons/languages/lisp.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/languages/m4.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/languages/make-cmake.md` | PASS-WITH-FIXES | Longitud incorrecta de la prueba. |
| `lessons/languages/regex.md` | FAIL | Garantía cambiada y advertencia de aislamiento invertida. |
| `lessons/languages/tar.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/languages/tcl.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/patterns.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/problems-overcome.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/study-guides/README.md` | PASS-WITH-FIXES | Término de alcance no conforme al glosario. |
| `lessons/study-guides/concepts/comparative-machine-design.md` | FAIL | Garantía cambiada y representación descrita incorrectamente. |
| `lessons/study-guides/concepts/effects-errors-and-commitment.md` | FAIL | Advertencia omitida, negación invertida y garantías cambiadas. |
| `lessons/study-guides/concepts/evaluation-demand-and-laziness.md` | PASS-WITH-FIXES | Lista de objetivos en infinitivo. |
| `lessons/study-guides/concepts/events-callbacks-and-reactive-control.md` | PASS-WITH-FIXES | Lista de objetivos en infinitivo. |

## What I could not verify

- La coherencia de BICHO entre currículo, diagrama de fases, tabla semanal y ejercicios: esos materiales no están en el paquete.
- La integridad de secciones completas, enlaces de destino y comportamiento ejecutable: solo se suministran fragmentos, no el repositorio.
- El cumplimiento exhaustivo del límite de 29 palabras ni todas las posibles faltas de estilo.

## Confidence

**Media**: las discrepancias citadas son verificables en el paquete, pero la revisión de currículo requerida por L8 depende de materiales ausentes.
