```json
{"juror_model":"gpt-6.1-terra","lens":"L3","mode":"packet","packets_or_files_reviewed":["P-critical-05"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"lessons/study-guides/languages/apl.md","segment":"s-3894643a82b3-0038","severity":"critical","category":"mermaid","english_excerpt":"A boolean Alive is 1 while the total is 40 or less.","spanish_excerpt":"Un booleano Alive vale 1 mientras el total pase de 40.","problem":"La descripción accesible invierte la condición que mantiene viva la recursión.","learner_impact":"El lector esperará que la cadena continúe por encima de 40 en lugar de detenerse.","evidence":"Con total 40, el inglés asigna 1 a Alive; el español dice que 1 corresponde a un total superior a 40.","proposed_fix":"Un booleano Alive vale 1 mientras el total no pase de 40.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-ae09976e8fec-0073","severity":"critical","category":"cross-file","english_excerpt":"| `find-posix` visits a directory created while traversal is in progress | **accidentally exploited** |","spanish_excerpt":"| `find-posix` visita un directorio creado mientras el recorrido está en curso | **garantizado** |","problem":"La etiqueta convierte un comportamiento aprovechado por accidente en garantizado; además contradice la explicación de la misma fila y el recuento de garantías.","learner_impact":"El lector puede depender de un recorrido que POSIX no promete.","evidence":"La propia fila dice: «POSIX no promete nada sobre el recorrido cuando algo cambia durante él».","proposed_fix":"Cambia **garantizado** por **aprovechado por accidente**.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-44ce4fa9edaa-0075","severity":"critical","category":"meaning","english_excerpt":"| The `pcre2grep` callout script feature | **implementation-permitted** | A build option.","spanish_excerpt":"| La función de script de *callout* `pcre2grep` | **aprovechado por accidente** | Una opción de compilación.","problem":"La etiqueta cambia una opción permitida por la implementación a comportamiento aprovechado por accidente.","learner_impact":"El lector clasificará incorrectamente la dependencia de una opción de compilación documentada.","evidence":"La etiqueta inglesa es **implementation-permitted**, no **accidentally exploited**.","proposed_fix":"Cambia **aprovechado por accidente** por **permitido por la implementación**.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-be081fd76b8c-0077","severity":"critical","category":"cross-file","english_excerpt":"| A sed regex used as a clock | **accidentally exploited** |","spanish_excerpt":"| Una expresión regular de sed usada como reloj | **garantizado** |","problem":"La etiqueta afirma una garantía que el original niega y contradice la clasificación del mismo reloj en la guía de lenguajes formales.","learner_impact":"El lector puede esperar que el tiempo del reloj sea garantizado pese a depender de la CPU.","evidence":"La misma fila dice que el rendimiento varía según la CPU; s-c3c4959e89b3-0063 usa **aprovechado por accidente**.","proposed_fix":"Cambia **garantizado** por **aprovechado por accidente**.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/languages/apl.md","segment":"s-78a7d749b03d-0019","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Reunión`, `Coding`, `Debugging` y `Learning`.","problem":"Se cambia un nombre de categoría protegido y se mezclan formas españolas e inglesas. La misma unidad llama a la quinta categoría `Meetings`.","learner_impact":"El lector esperará una categoría de salida `Reunión` que no corresponde a la forma inglesa indicada en el resto de la unidad.","evidence":"La edición permite `Meetings` o, para código localizado, `Reuniones`; no permite `Reunión` ni la mezcla.","proposed_fix":"Sustituye `Reunión` por `Meetings` y verifica la lista contra la salida del programa.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/languages/apl.md","segment":"s-698d7f9c4523-0020","severity":"major","category":"omission","english_excerpt":"The program counts the cards for which it is true and then adds one, to include the card that crosses.","spanish_excerpt":"Es verdadera para 40.","problem":"Falta la explicación de cómo el programa incluye la primera tarjeta que supera el límite.","learner_impact":"El lector no puede deducir desde este párrafo por qué se añade una tarjeta al conteo.","evidence":"La oración inglesa posterior a la comparación no tiene equivalente español en la unidad.","proposed_fix":"Restituye la oración sobre el conteo y la suma de uno.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-6199dfca85fb-0048","severity":"major","category":"omission","english_excerpt":"This program has no fixed list of four names, so it continues.","spanish_excerpt":"Con cuatro tarjetas de 10 horas el total es 40, y `40 > 40` es falso, así que `total-updated` programa una quinta `generate`.","problem":"Se omite que la ausencia de una lista fija de cuatro nombres permite continuar.","learner_impact":"El lector pierde la explicación de por qué el suministro de categorías no impide generar la quinta tarjeta.","evidence":"La segunda oración inglesa no aparece en el párrafo español.","proposed_fix":"Añade la explicación de que el programa no tiene una lista fija de cuatro nombres.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-5f09ec557f43-0049","severity":"major","category":"omission","english_excerpt":"Source, manuals and tests support the individual claims.","spanish_excerpt":"La clave `assurance` del README de cada entrada registra la dependencia más débil del mecanismo.","problem":"Falta la oración que identifica la evidencia que respalda las afirmaciones individuales.","learner_impact":"El lector pierde la distinción entre la etiqueta resumida del README y las fuentes que sustentan cada afirmación.","evidence":"La segunda oración inglesa no tiene equivalente español en la unidad.","proposed_fix":"Restituye la oración sobre el código fuente, los manuales y las pruebas.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-54afffd395e7-0038","severity":"minor","category":"omission","english_excerpt":"That is the whole subject in one incident: authority comes from how you run the program.","spanish_excerpt":"El script se restauró desde Git, y el README de sed ahora trae una advertencia: ejecútalo solo mediante su envoltorio o con un destino `3>` explícito.","problem":"Falta la conclusión que conecta el incidente con el concepto de autoridad. Se considera menor porque los hechos y la advertencia permanecen.","learner_impact":"El lector debe inferir por sí mismo la lección general del incidente.","evidence":"La oración final inglesa no aparece en la unidad española.","proposed_fix":"Restituye la conclusión sobre la autoridad y la forma de ejecutar el programa.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-035bc06951b0-0019","severity":"minor","category":"protected-token","english_excerpt":"so a fifth card is Meetings again.","spanish_excerpt":"así que una quinta tarjeta vuelve a ser Meetings.","problem":"El nombre de categoría aparece sin formato de código, en contra de la norma de la edición.","learner_impact":"La presentación no distingue el valor de salida de la prosa.","evidence":"En la misma guía, s-78a7d749b03d-0018 escribe la categoría como `Meetings`.","proposed_fix":"Escribe `Meetings` con formato de código.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/state-and-control-beyond-variables.md","segment":"s-47f65dc793ba-0007","severity":"minor","category":"register","english_excerpt":"Read the source first and run it in the sandbox first","spanish_excerpt":"Lea primero el código fuente y ejecútalo antes","problem":"El imperativo de usted «Lea» contradice el registro de tú y se mezcla con «ejecútalo».","learner_impact":"El lector encuentra dos tratamientos distintos en una misma instrucción.","evidence":"La edición fija tú con imperativos; las demás instrucciones de la unidad usan tú.","proposed_fix":"Cambia «Lea» por «Lee».","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Límite de la revisión |
|---|---|---|
| P-critical-05: seis guías de conceptos y guía de APL | Revisado íntegramente como extractos | Se revisaron todas las unidades suministradas; no los archivos completos. |

## What I checked

- Comparé las unidades EN y ES, sus elementos visibles y las oraciones omitidas.
- Comprobé las cinco formulaciones de la regla de 40, las trazas y las condiciones de los diagramas.
- Comparé las etiquetas de garantía, sus explicaciones y los casos repetidos entre guías.
- Revisé las advertencias, comandos, nombres de categorías, enlaces y términos visibles.
- Busqué juegos de palabras y encabezados humorísticos; el paquete no incluye el registro de humor ni notas sobre chistes anunciados para L3.

## Systemic patterns

- Deriva de etiquetas de garantía en tres filas de `portability-abstraction-and-cost.md`: F002, F003 y F004.
- Omisiones de explicaciones en APL, eventos y portabilidad: F006, F007 y F008.

## Top 10 risks

1. F001 — Condición de parada invertida en la descripción del diagrama.
2. F002 — Recorrido de `find-posix` presentado como garantizado.
3. F004 — Reloj de sed presentado como garantizado.
4. F003 — Opción de `pcre2grep` clasificada en la categoría equivocada.
5. F005 — Nombre de categoría alterado y mezclado.
6. F006 — Falta la explicación de la tarjeta que cruza el límite.
7. F007 — Falta la explicación del suministro de nombres.
8. F008 — Falta la procedencia de la evidencia de garantía.
9. F009 — Falta la conclusión sobre autoridad.
10. F011 — Tratamiento de usted en una instrucción de seguridad.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `concepts/events-callbacks-and-reactive-control.md` | PASS-WITH-FIXES | Omisión explicativa y formato de categoría. |
| `concepts/formal-languages-and-weird-machines.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `concepts/portability-abstraction-and-cost.md` | FAIL | Tres etiquetas de garantía incorrectas y una omisión. |
| `concepts/reading-adversarial-programs.md` | PASS-WITH-FIXES | Falta una conclusión conceptual. |
| `concepts/state-and-control-beyond-variables.md` | PASS-WITH-FIXES | Tratamiento inconsistente. |
| `languages/apl.md` | FAIL | Condición invertida en el diagrama y categoría alterada. |

## What I could not verify

- No se proporcionaron los archivos completos, el código, las salidas ni los destinos de los enlaces; no pude verificar su integridad o existencia.
- No se suministró el registro de humor prometido para L3, por lo que no asigné puntuaciones de chistes.
- No pude comprobar si las afirmaciones técnicas originales coinciden con las implementaciones reales.

## Confidence

**Alta** para los defectos citados en los extractos; limitada para la integridad de los archivos completos y el funcionamiento de los programas.
