```json
{"juror_model":"gpt-6.1-terra","lens":"L1","mode":"packet","packets_or_files_reviewed":["P-critical-04"],"date":"2026- November-25"}
```

```jsonl
{"id":"F001","file":"lessons/languages/forth.md","segment":"s-2062846e4955-0034","severity":"critical","category":"number-operator","english_excerpt":"`10 random 10 +` gives 10 to 19.","spanish_excerpt":"`10 random 10 +` da de 11 a 19.","problem":"El límite inferior cambia de 10 a 11 y contradice la expresión de código.","learner_impact":"El lector creerá que una tarjeta nunca puede tener 10 horas.","evidence":"Si `10 random` produce 0, sumar 10 da 10.","proposed_fix":"Cambia «de 11 a 19» por «de 10 a 19».","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/languages/javascript.md","segment":"s-0a5bc85bc419-0027","severity":"critical","category":"omission","english_excerpt":"`node:sqlite` is a Node.js API, outside the language standard (**implementation-permitted**).","spanish_excerpt":"Etiquetas: el comportamiento de la semántica de `for`, `?:`, `&&`, el operador coma y las clausuras es **garantizado** por la especificación ECMAScript.","problem":"Falta la clasificación de `node:sqlite` como API ajena al estándar y permitida por la implementación.","learner_impact":"El lector pierde una distinción esencial entre las garantías del lenguaje y los detalles de Node.js.","evidence":"La segunda oración inglesa no tiene equivalente español en la unidad.","proposed_fix":"Añade la oración sobre `node:sqlite` con la etiqueta «permitido por la implementación».","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/languages/regex.md","segment":"s-dabc65bd5fbe-0027","severity":"critical","category":"meaning","english_excerpt":"`(?{ })`, `(??{ })` and `local` unwinding are **guaranteed** by the Perl regex documentation.","spanish_excerpt":"la documentación de regex de Perl establece como comportamiento **permitido por la implementación** `(?{ })`, `(??{ })` y el deshacimiento de `local`.","problem":"La traducción cambia la garantía de documentada a permitida por la implementación.","learner_impact":"El lector clasificará incorrectamente las garantías de estas funciones de Perl.","evidence":"EN dice «guaranteed»; ES dice «permitido por la implementación».","proposed_fix":"Usa «garantizado» y el término «desenrollado» para `local`.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/languages/regex.md","segment":"s-80d9adae2848-0070","severity":"critical","category":"safety-warning","english_excerpt":"`check.sh` rejects them (a grep, not a sandbox).","spanish_excerpt":"`check.sh` los rechaza (un grep, un entorno aislado).","problem":"Se elimina la negación de una advertencia de seguridad y se presenta el filtro como entorno aislado.","learner_impact":"El lector puede confiar en que `check.sh` aísla la ejecución cuando solo realiza una búsqueda.","evidence":"EN dice «not a sandbox»; ES afirma «un entorno aislado».","proposed_fix":"Cambia el paréntesis a «un grep, no un entorno aislado».","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-809da69ff036-0127","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** by the integer comparison in the trigger","spanish_excerpt":"**permitido por la implementación** por la comparación de enteros en el disparador","problem":"La comparación entera garantizada se reclasifica como permitida por la implementación.","learner_impact":"El lector confundirá la garantía de la comparación con los requisitos separados de la cadena de disparadores.","evidence":"La misma fila conserva `NEW.running_total <= 40`, pero cambia su etiqueta.","proposed_fix":"Sustituye la etiqueta por «garantizado».","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-9b6914b3a2f9-0007","severity":"critical","category":"safety-warning","english_excerpt":"Failure experiments may leave half-written scratch files, so use a copy and a scratch data folder.","spanish_excerpt":"Trabaja con copias ([Ejecutar cosas con seguridad](../../exercises.md#running-things-safely)).","problem":"Falta la advertencia sobre archivos escritos a medias y la instrucción de usar un directorio de datos de prueba.","learner_impact":"El lector puede realizar experimentos de fallo sin separar sus datos de trabajo.","evidence":"La última oración inglesa no aparece en la unidad española.","proposed_fix":"Añade la advertencia y la instrucción de usar una copia y un directorio de datos de prueba.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-78a7d749b03d-0018","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Reunión`, `Coding`, `Debugging` y `Learning`.","problem":"La primera categoría usa una forma no autorizada y se mezcla con los nombres ingleses; más adelante la misma unidad usa `Meetings`.","learner_impact":"El lector puede esperar una categoría de salida que no corresponde a la lista inglesa.","evidence":"El paquete solo permite `Meetings` o, en una lista totalmente localizada, `Reuniones`; `Reunión` no es ninguna de ellas.","proposed_fix":"Sustituye `Reunión` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-63f3e2257c1c-0062","severity":"critical","category":"meaning","english_excerpt":"Commit is not correctness.","spanish_excerpt":"La confirmación es corrección.","problem":"Se pierde la negación y se invierte la conclusión del ejemplo.","learner_impact":"El lector creerá que confirmar los datos demuestra que se cumplió la regla.","evidence":"La misma unidad muestra una confirmación con total 40 que el comprobador rechaza.","proposed_fix":"La confirmación no es corrección.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-3079f709622a-0084","severity":"critical","category":"meaning","english_excerpt":"| Perl unwinds `local` on backtracking, not prints | **guaranteed** |","spanish_excerpt":"| Perl desenrolla `local` en el retroceso, no las impresiones | **permitido por la implementación** |","problem":"La traducción rebaja una garantía documentada a comportamiento permitido por la implementación.","learner_impact":"El lector clasificará incorrectamente el desenrollado de `local`.","evidence":"EN usa «guaranteed» y ES usa «permitido por la implementación».","proposed_fix":"Sustituye la etiqueta por «garantizado».","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-73b57c54b104-0086","severity":"critical","category":"meaning","english_excerpt":"**guaranteed** with SQLite constraint checks enabled","spanish_excerpt":"**permitido por la implementación** con las comprobaciones de restricciones de SQLite activadas","problem":"Se cambia la garantía de la restricción SQLite a una etiqueta menos fuerte.","learner_impact":"El lector puede pensar que el rechazo depende de una elección no garantizada de la implementación.","evidence":"Ambas versiones condicionan la afirmación a que las comprobaciones estén activadas, pero usan etiquetas distintas.","proposed_fix":"Sustituye la etiqueta por «garantizado».","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-f4eabb7d63a0-0088","severity":"critical","category":"meaning","english_excerpt":"| tar ignores the checkpoint command's exit status | **accidentally exploited** |","spanish_excerpt":"| tar ignora el estado de salida del comando de punto de control | **garantizado** |","problem":"Un comportamiento observado y aprovechado por accidente se presenta como garantizado.","learner_impact":"El lector puede depender de un comportamiento que la fuente no promete.","evidence":"La propia fila española dice que se observó en las versiones probadas.","proposed_fix":"Sustituye la etiqueta por «aprovechado por accidente».","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/languages/make-cmake.md","segment":"s-95780a6ef2eb-0042","severity":"major","category":"number-operator","english_excerpt":"hence the literal 41-character test","spanish_excerpt":"de ahí la prueba literal de 42 caracteres","problem":"La longitud de la prueba literal cambia de 41 a 42 caracteres.","learner_impact":"El lector entenderá mal la prueba de cruce de 40 y buscará un literal de longitud incorrecta.","evidence":"La unidad s-976cafb92a33-0034 también describe un literal de 41 `x`.","proposed_fix":"Cambia «42 caracteres» por «41 caracteres».","confidence":"high","type":"defect"}
{"id":"F013","file":"lessons/languages/haskell.md","segment":"s-afcb746a5ac6-0008","severity":"major","category":"link-anchor","english_excerpt":"[L56-59](../../src/haskell/timecards.hs#L56-L59)","spanish_excerpt":"[L56-59](../../src/haskell/timecards.hs#L57-L59)","problem":"El destino del enlace omite la línea 56 aunque el texto visible indica que está incluida.","learner_impact":"El lector abre un rango distinto del indicado y puede perder la primera línea pertinente.","evidence":"El ancla inglesa empieza en `#L56`; la española, en `#L57`.","proposed_fix":"Restablece el destino `../../src/haskell/timecards.hs#L56-L59`.","confidence":"high","type":"defect"}
{"id":"F014","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-efa9ba95bc96-0100","severity":"major","category":"meaning","english_excerpt":"a subject, scaffold, tape or `cats:` list, now with `Meetings` repeated","spanish_excerpt":"una lista de sujetos, de andamios, de cintas o de `cats:`, ahora con `Meetings` repetido","problem":"La traducción convierte cuatro representaciones alternativas en listas de sujetos, andamios o cintas.","learner_impact":"El lector puede buscar listas de esas estructuras en lugar de identificar el sujeto, andamiaje o cinta que contiene las categorías.","evidence":"En EN «list» solo corresponde a `cats:`; ES antepone «una lista de» a todas las alternativas.","proposed_fix":"Distingue un sujeto, un andamiaje, una cinta y una lista `cats:` como alternativas.","confidence":"high","type":"defect"}
{"id":"F015","file":"lessons/study-guides/README.md","segment":"s-f104b97444a0-0007","severity":"minor","category":"glossary-violation","english_excerpt":"what is out of scope","spanish_excerpt":"lo que queda fuera del ámbito de la guía","problem":"Para lo que cubre una guía, el glosario exige «alcance», no «ámbito».","learner_impact":"El lector encuentra un término distinto del usado para el alcance de una guía.","evidence":"La entrada del glosario distingue el alcance de una guía del ámbito de programación.","proposed_fix":"Usa «lo que queda fuera del alcance de la guía».","confidence":"high","type":"defect"}
{"id":"F016","file":"lessons/languages/regex.md","segment":"s-9eb2a057aa33-0035","severity":"minor","category":"glossary-violation","english_excerpt":"**their exit codes steer the match**","spanish_excerpt":"**sus códigos de salida dirigen la coincidencia**","problem":"El glosario exige «estado de salida» y prohíbe «código de salida».","learner_impact":"El lector encuentra terminología inconsistente para el estado de salida.","evidence":"La entrada vinculante «exit status» indica «estado de salida».","proposed_fix":"Usa «sus estados de salida dirigen la coincidencia».","confidence":"high","type":"defect"}
{"id":"F017","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-d33eb34bac66-0004","severity":"minor","category":"style-profile","english_excerpt":"Fill in the seven-question worksheet for any entry:","spanish_excerpt":"Completar la hoja de trabajo de siete preguntas de cualquier entrada:","problem":"Los seis resultados de aprendizaje usan infinitivos en lugar de imperativos de tú.","learner_impact":"Las instrucciones no siguen el registro uniforme de la edición.","evidence":"La lista continúa con «Decir», «Agrupar», «Explicar», «Elegir» y «Etiquetar».","proposed_fix":"Usa imperativos de tú en los seis elementos.","confidence":"high","type":"defect"}
{"id":"F018","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-1e3cb5ca3b82-0004","severity":"minor","category":"style-profile","english_excerpt":"Distinguish an effect that is *rolled back*","spanish_excerpt":"Distinguir un efecto *revertido*","problem":"Los seis resultados de aprendizaje están redactados en infinitivo, no con imperativos de tú.","learner_impact":"Las instrucciones no siguen el registro uniforme de la edición.","evidence":"Los elementos posteriores empiezan con «Explicar», «Decir» y «Etiquetar».","proposed_fix":"Usa imperativos de tú en los seis elementos.","confidence":"high","type":"defect"}
{"id":"F019","file":"lessons/study-guides/concepts/evaluation-demand-and-laziness.md","segment":"s-fd6eb3b63390-0004","severity":"minor","category":"style-profile","english_excerpt":"Define eager, lazy by need, deferred and pull evaluation","spanish_excerpt":"Definir la evaluación inmediata, la perezosa, la diferida y la de demanda","problem":"Los seis resultados de aprendizaje usan infinitivos en vez de imperativos de tú.","learner_impact":"Las instrucciones no siguen el registro uniforme de la edición.","evidence":"La lista continúa con «decir», «Explicar», «Predecir» y «Etiquetar».","proposed_fix":"Usa imperativos de tú en los seis elementos.","confidence":"high","type":"defect"}
```

## Coverage

| File or packet | Review | Where stopped |
|---|---|---|
| P-critical-04: all supplied units | Fully reviewed | Only the supplied excerpts, not complete repository files |

## What I checked

- Compared each supplied unit’s numbers, conditions, negations, modal claims and event order.
- Checked every supplied timecard boundary and assurance label against its English counterpart.
- Compared supplied list items, table rows, diagram labels, links and safety passages.
- Checked protected category names and the applicable glossary terms.
- Compared the supplied jokes and playful phrasing for loss of effect.

## Systemic patterns

- Assurance labels drift in `regex.md` s-dabc65bd5fbe-0027 and the effects guide s-3079f709622a-0084, s-73b57c54b104-0086 and s-f4eabb7d63a0-0088.
- Learning-outcome lists use infinitives instead of tú imperatives in the comparative, effects and evaluation guides; the events guide s-4d4d9d673cab-0004 has the same pattern.

## Top 10 risks

1. F004 — A grep is falsely described as a sandbox.
2. F006 — A failure-experiment safety warning is omitted.
3. F011 — Observed tar behavior is falsely labeled guaranteed.
4. F008 — A negation reverses the lesson about commit and correctness.
5. F001 — The permitted card-hour range is misstated.
6. F007 — A protected category name is altered and mixed with English names.
7. F002 — The assurance classification of `node:sqlite` is omitted.
8. F003 — Perl regex guarantees are mislabeled.
9. F005 — The Tcl boundary comparison is mislabeled.
10. F009, F010 — Two more documented guarantees are mislabeled.

## Per-file verdict

| File | Verdict | Reason |
|---|---|---|
| `lessons/languages/forth.md` | FAIL | Wrong lower hour bound. |
| `lessons/languages/haskell.md` | PASS-WITH-FIXES | Altered line anchor. |
| `lessons/languages/javascript.md` | FAIL | Missing assurance classification. |
| `lessons/languages/lisp.md` | PASS | No defect found in supplied units. |
| `lessons/languages/m4.md` | PASS | No defect found in supplied units. |
| `lessons/languages/make-cmake.md` | PASS-WITH-FIXES | Wrong literal length. |
| `lessons/languages/regex.md` | FAIL | Safety negation and assurance errors. |
| `lessons/languages/tar.md` | PASS | No defect found in supplied units. |
| `lessons/languages/tcl.md` | PASS | No defect found in supplied units. |
| `lessons/patterns.md` | PASS | No defect found in supplied units. |
| `lessons/problems-overcome.md` | PASS | No defect found in supplied units. |
| `lessons/study-guides/README.md` | PASS-WITH-FIXES | Glossary mismatch. |
| `lessons/study-guides/concepts/comparative-machine-design.md` | FAIL | Assurance label and representation errors. |
| `lessons/study-guides/concepts/effects-errors-and-commitment.md` | FAIL | Safety omission, inverted claim, category and assurance errors. |
| `lessons/study-guides/concepts/evaluation-demand-and-laziness.md` | PASS-WITH-FIXES | Imperative-style violations. |
| `lessons/study-guides/concepts/events-callbacks-and-reactive-control.md` | PASS-WITH-FIXES | Learning outcomes use infinitives. |

## What I could not verify

- Complete-file inventories, omitted sections and actual link destinations: the packet contains excerpts rather than complete files.
- Runtime behavior, source line contents and build results: source files and executable environment were not supplied.
- A one-line EN/ES comparison for every unit is not included; the findings record the differences found.

## Confidence

**High** for the quoted differences; **medium** for overall coverage because complete files and runnable code were unavailable.
