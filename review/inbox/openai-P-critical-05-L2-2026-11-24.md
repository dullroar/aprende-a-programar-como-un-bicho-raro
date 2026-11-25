```json
{"juror_model":"gpt-6.1-terra","lens":"L2","mode":"packet","packets_or_files_reviewed":["P-critical-05"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-ae09976e8fec-0073","severity":"critical","category":"meaning","english_excerpt":"| `find-posix` visits a directory created while traversal is in progress | **accidentally exploited** |","spanish_excerpt":"| `find-posix` visita un directorio creado mientras el recorrido está en curso | **garantizado** |","problem":"La etiqueta cambia de aprovechado por accidente a garantizado, aunque la explicación dice que POSIX no lo promete.","learner_impact":"El lector puede confiar en que el recorrido siempre visitará un directorio creado durante la ejecución.","evidence":"La misma fila dice: \"POSIX no promete nada sobre el recorrido cuando algo cambia durante él\".","proposed_fix":"Cambia la etiqueta a **aprovechado por accidente**.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-44ce4fa9edaa-0075","severity":"critical","category":"meaning","english_excerpt":"| The `pcre2grep` callout script feature | **implementation-permitted** | A build option.","spanish_excerpt":"| La función de script de *callout* `pcre2grep` | **aprovechado por accidente** | Una opción de compilación.","problem":"La etiqueta de una función permitida por la implementación se cambia a aprovechado por accidente.","learner_impact":"El lector confundirá una opción de compilación con un comportamiento que nadie prometió.","evidence":"La fila inglesa la clasifica como implementation-permitted y explica que es una opción de compilación.","proposed_fix":"Cambia la etiqueta a **permitido por la implementación**.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-be081fd76b8c-0077","severity":"critical","category":"cross-file","english_excerpt":"| A sed regex used as a clock | **accidentally exploited** |","spanish_excerpt":"| Una expresión regular de sed usada como reloj | **garantizado** |","problem":"La etiqueta convierte un comportamiento aprovechado por accidente en una garantía; también contradice la tabla de lenguajes formales.","learner_impact":"El lector puede esperar tiempos garantizados de un reloj cuyo rendimiento depende de la CPU.","evidence":"La propia fila indica que el rendimiento varía según la CPU; s-c3c4959e89b3-0063 lo etiqueta como aprovechado por accidente.","proposed_fix":"Cambia la etiqueta a **aprovechado por accidente**.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/study-guides/languages/apl.md","segment":"s-3894643a82b3-0038","severity":"critical","category":"mermaid","english_excerpt":"A boolean Alive is 1 while the total is 40 or less.","spanish_excerpt":"Un booleano Alive vale 1 mientras el total pase de 40.","problem":"El texto accesible invierte la condición de Alive: lo presenta como activo por encima de 40 en vez de hasta 40 inclusive.","learner_impact":"El lector interpretará al revés cuándo continúa la cadena de llamadas.","evidence":"Con total 40, la comparación `40≥T` vale 1; con 41 vale 0.","proposed_fix":"Un booleano Alive vale 1 mientras el total no pase de 40.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/languages/apl.md","segment":"s-78a7d749b03d-0019","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Reunión`, `Coding`, `Debugging` y `Learning`.","problem":"La primera categoría protegida se cambió por un valor que no pertenece a ninguna de las dos formas permitidas y se mezcla con los nombres ingleses.","learner_impact":"El lector buscará o esperará una categoría distinta de la salida indicada por la especificación.","evidence":"La misma unidad usa `Meetings` para la quinta tarjeta; `Reunión` no es ni `Meetings` ni `Reuniones`.","proposed_fix":"Sustituye `Reunión` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/languages/apl.md","segment":"s-698d7f9c4523-0020","severity":"major","category":"omission","english_excerpt":"The program counts the cards for which it is true and then adds one, to include the card that crosses.","spanish_excerpt":"Es verdadera para 40.","problem":"Falta la oración que explica que el programa suma uno al conteo para conservar la tarjeta que cruza el límite.","learner_impact":"El lector no recibe aquí la explicación de cómo la comparación incluye la primera tarjeta que supera 40.","evidence":"La unidad española termina tras indicar que la comparación es verdadera para 40.","proposed_fix":"Añade la explicación del conteo y de la suma de uno.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-6199dfca85fb-0048","severity":"major","category":"omission","english_excerpt":"This program has no fixed list of four names, so it continues.","spanish_excerpt":"Con cuatro tarjetas de 10 horas el total es 40, y `40 > 40` es falso, así que `total-updated` programa una quinta `generate`.","problem":"Se omite la explicación de que el programa no tiene una lista fija de cuatro nombres y por eso puede continuar.","learner_impact":"El lector pierde el contraste entre la condición de parada y el límite de suministro de nombres.","evidence":"La unidad española termina después de programar la quinta generación.","proposed_fix":"Añade la oración sobre la ausencia de una lista fija de cuatro nombres.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-5f09ec557f43-0049","severity":"major","category":"omission","english_excerpt":"Source, manuals and tests support the individual claims.","spanish_excerpt":"La clave `assurance` del README de cada entrada registra la dependencia más débil del mecanismo.","problem":"Falta la oración que identifica el código fuente, los manuales y las pruebas como respaldo de las afirmaciones individuales.","learner_impact":"El lector pierde la indicación de dónde buscar evidencia para cada afirmación.","evidence":"La unidad española contiene solo la primera de las dos oraciones inglesas.","proposed_fix":"Añade que el código fuente, los manuales y las pruebas respaldan las afirmaciones individuales.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-54afffd395e7-0038","severity":"major","category":"omission","english_excerpt":"That is the whole subject in one incident: authority comes from how you run the program.","spanish_excerpt":"El script se restauró desde Git, y el README de sed ahora trae una advertencia: ejecútalo solo mediante su envoltorio o con un destino `3>` explícito.","problem":"Falta la conclusión del incidente sobre el origen de la autoridad del programa.","learner_impact":"El lector pierde la lección que conecta el accidente con la forma de ejecutar el programa.","evidence":"La unidad española termina con la advertencia del README y no contiene la oración final inglesa.","proposed_fix":"Añade la conclusión de que la autoridad depende de cómo se ejecuta el programa.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/state-and-control-beyond-variables.md","segment":"s-47f65dc793ba-0007","severity":"minor","category":"register","english_excerpt":"Read the source first and run it in the sandbox first","spanish_excerpt":"Lea primero el código fuente y ejecútalo antes","problem":"El imperativo de usted \"Lea\" contradice el registro de tú y se mezcla con \"ejecútalo\".","learner_impact":"La instrucción cambia de tratamiento dentro de la misma oración.","evidence":"La edición exige tú; el imperativo correspondiente es \"Lee\".","proposed_fix":"Cambia \"Lea\" por \"Lee\".","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-035bc06951b0-0019","severity":"minor","category":"protected-token","english_excerpt":"so a fifth card is Meetings again.","spanish_excerpt":"así que una quinta tarjeta vuelve a ser Meetings.","problem":"La categoría aparece sin formato de código, contrario a la forma fijada para estas categorías.","learner_impact":"La presentación de los valores de salida es inconsistente con la especificación del mismo archivo.","evidence":"En s-78a7d749b03d-0018 la misma categoría aparece como `Meetings`.","proposed_fix":"Escribe `Meetings` con formato de código.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Revisión | Límite |
|---|---|---|
| P-critical-05: cinco guías de conceptos y guía APL | Revisado íntegramente como paquete | Solo los fragmentos suministrados; no se revisaron los archivos completos |

## What I checked

- Comparé las unidades emparejadas y la presencia de oraciones, elementos de lista y filas.
- Comprobé las reglas de 40, las etiquetas de garantía, las advertencias de seguridad, las respuestas de ejercicios y los textos Mermaid suministrados.
- Revisé tokens protegidos, enlaces visibles, registro y consistencia entre fragmentos. No había código ejecutable ni diagramas completos para comparar.

| Archivo abreviado | Unidades EN / ES | Desglose de unidades |
|---|---:|---|
| events-callbacks-and-reactive-control.md | 11 / 11 | 4 párrafos, 7 filas |
| formal-languages-and-weird-machines.md | 18 / 18 | 1 bloque de lista, 5 párrafos, 10 filas, 2 elementos de lista |
| portability-abstraction-and-cost.md | 30 / 30 | 1 bloque inicial de lista, 5 párrafos, 21 filas, 3 bloques o elementos de lista |
| reading-adversarial-programs.md | 18 / 18 | 1 bloque inicial de lista, 9 párrafos, 6 filas, 2 bloques o elementos de lista |
| state-and-control-beyond-variables.md | 15 / 15 | 1 bloque inicial de lista, 4 párrafos, 9 filas, 1 bloque de lista |
| apl.md | 10 / 10 | 1 bloque de lista, 5 párrafos, 4 etiquetas Mermaid |

Los bloques de lista incluyen varios elementos numerados. Los recuentos son de unidades del paquete, no de secciones completas de los archivos.

## Systemic patterns

- **Etiquetas de garantía cambiadas:** F001, F002 y F003; dos cambios además contradicen la explicación o otra guía.
- **Oraciones omitidas dentro de unidades conservadas:** F006–F009; afectan explicaciones del límite, evidencia y seguridad.

## Top 10 risks

1. F004 — condición de parada invertida en texto accesible de APL.
2. F001 — recorrido de `find-posix` presentado como garantizado.
3. F003 — reloj de sed presentado como garantizado.
4. F002 — opción de `pcre2grep` clasificada incorrectamente.
5. F005 — categoría de salida alterada en APL.
6. F006 — falta la explicación de conservar la tarjeta que cruza el límite.
7. F007 — falta la explicación del suministro de nombres.
8. F008 — falta la identificación de fuentes de evidencia.
9. F009 — falta la conclusión de seguridad del incidente.
10. F010 — tratamiento de usted en una instrucción.

## Per-file verdict

| Archivo abreviado | Veredicto | Motivo |
|---|---|---|
| events-callbacks-and-reactive-control.md | PASS-WITH-FIXES | Omisión explicativa y categoría sin formato de código. |
| formal-languages-and-weird-machines.md | PASS | Sin defectos identificados en los fragmentos suministrados. |
| portability-abstraction-and-cost.md | FAIL | Tres etiquetas de garantía incorrectas y una oración omitida. |
| reading-adversarial-programs.md | PASS-WITH-FIXES | Falta la conclusión de un incidente de seguridad. |
| state-and-control-beyond-variables.md | PASS-WITH-FIXES | Cambio de tratamiento en una instrucción. |
| apl.md | FAIL | Condición Mermaid invertida, categoría alterada y explicación omitida. |

## What I could not verify

- La estructura completa de los archivos, destinos de enlaces y anclas: solo se suministraron fragmentos.
- Código, salida real, diagramas Mermaid completos y comportamiento de las implementaciones.
- El límite de palabras y la cobertura de todas las fases fuera de estos fragmentos.

## Confidence

**Alta** para los defectos citados; la cobertura de cada archivo completo es limitada por el alcance del paquete.
