```json
{"juror_model":"gpt-6.1-terra","lens":"L4","mode":"packet","packets_or_files_reviewed":["P-critical-05"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"lessons/study-guides/languages/apl.md","segment":"s-3894643a82b3-0038","severity":"critical","category":"mermaid","english_excerpt":"A boolean Alive is 1 while the total is 40 or less.","spanish_excerpt":"Un booleano Alive vale 1 mientras el total pase de 40.","problem":"La descripción accesible invierte la condición de `Alive`: dice que vale 1 por encima de 40, en lugar de con 40 o menos.","learner_impact":"El lector puede creer que la cadena continúa después de superar el límite y se detiene en 40 o antes.","evidence":"Con un total de 40, EN dice que Alive vale 1; ES dice que no.","proposed_fix":"Un booleano Alive vale 1 mientras el total sea 40 o menos.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-ae09976e8fec-0073","severity":"critical","category":"meaning","english_excerpt":"| `find-posix` visits a directory created while traversal is in progress | **accidentally exploited** |","spanish_excerpt":"| `find-posix` visita un directorio creado mientras el recorrido está en curso | **garantizado** |","problem":"La etiqueta cambia un comportamiento aprovechado por accidente por uno garantizado.","learner_impact":"El lector puede confiar en que POSIX garantiza visitar directorios creados durante el recorrido.","evidence":"La misma fila aclara que POSIX no promete ese comportamiento.","proposed_fix":"Sustituye **garantizado** por **aprovechado por accidente**.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-44ce4fa9edaa-0075","severity":"critical","category":"meaning","english_excerpt":"| The `pcre2grep` callout script feature | **implementation-permitted** | A build option.","spanish_excerpt":"| La función de script de *callout* `pcre2grep` | **aprovechado por accidente** | Una opción de compilación.","problem":"La etiqueta cambia de permitido por la implementación a aprovechado por accidente.","learner_impact":"El lector clasificará incorrectamente una opción de compilación documentada como comportamiento no prometido.","evidence":"EN la etiqueta como implementation-permitted; ambas filas la describen como opción de compilación.","proposed_fix":"Sustituye **aprovechado por accidente** por **permitido por la implementación**.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-be081fd76b8c-0077","severity":"critical","category":"meaning","english_excerpt":"| A sed regex used as a clock | **accidentally exploited** | A performance cliff, and it varies by CPU. |","spanish_excerpt":"| Una expresión regular de sed usada como reloj | **garantizado** | Un precipicio de rendimiento; varía según la CPU. |","problem":"La etiqueta presenta como garantizado un comportamiento aprovechado por accidente.","learner_impact":"El lector puede esperar una temporización garantizada aunque dependa del rendimiento de la CPU.","evidence":"La propia justificación dice que varía según la CPU; EN lo clasifica como accidentally exploited.","proposed_fix":"Sustituye **garantizado** por **aprovechado por accidente**.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/languages/apl.md","segment":"s-78a7d749b03d-0019","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Reunión`, `Coding`, `Debugging` y `Learning`.","problem":"La primera categoría mezcla una traducción no autorizada con tres nombres ingleses; además, más adelante la misma unidad usa `Meetings`.","learner_impact":"El lector puede esperar una categoría de salida que no corresponde a la forma especificada.","evidence":"La edición permite `Meetings` o, en código localizado, `Reuniones`; no permite `Reunión` ni mezclar formas.","proposed_fix":"Sustituye `Reunión` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/languages/apl.md","segment":"s-698d7f9c4523-0020","severity":"major","category":"omission","english_excerpt":"The program counts the cards for which it is true and then adds one, to include the card that crosses.","spanish_excerpt":"Es verdadera para 40.","problem":"Falta la explicación de que el programa suma uno al conteo para incluir la tarjeta que cruza el límite.","learner_impact":"En esta explicación del límite, el lector no recibe el paso que garantiza conservar la primera tarjeta que supera 40.","evidence":"La oración inglesa posterior a la frase sobre 40 no aparece en ES.","proposed_fix":"Añade la explicación del conteo y de la suma de uno para incluir la tarjeta que cruza el límite.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-6199dfca85fb-0048","severity":"major","category":"omission","english_excerpt":"This program has no fixed list of four names, so it continues.","spanish_excerpt":"Con cuatro tarjetas de 10 horas el total es 40, y `40 > 40` es falso, así que `total-updated` programa una quinta `generate`.","problem":"Se omite la explicación de que el programa no tiene una lista fija de cuatro nombres.","learner_impact":"El lector pierde la razón por la que el suministro de categorías no impide continuar con una quinta tarjeta.","evidence":"La segunda oración inglesa no aparece en la unidad española.","proposed_fix":"Añade que el programa no tiene una lista fija de cuatro nombres y por eso continúa.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-5f09ec557f43-0049","severity":"major","category":"omission","english_excerpt":"Source, manuals and tests support the individual claims.","spanish_excerpt":"La clave `assurance` del README de cada entrada registra la dependencia más débil del mecanismo.","problem":"Falta la oración que identifica el código fuente, los manuales y las pruebas como respaldo de las afirmaciones individuales.","learner_impact":"El lector pierde las fuentes de evidencia que debe consultar para evaluar las etiquetas.","evidence":"La unidad española contiene solo la primera de las dos oraciones inglesas.","proposed_fix":"Añade la oración sobre el respaldo de las afirmaciones individuales.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/state-and-control-beyond-variables.md","segment":"s-47f65dc793ba-0007","severity":"minor","category":"register","english_excerpt":"Read the source first and run it in the sandbox first","spanish_excerpt":"Lea primero el código fuente y ejecútalo antes","problem":"La instrucción cambia de usted a tú dentro de la misma oración.","learner_impact":"El cambio de tratamiento rompe el registro uniforme de las instrucciones.","evidence":"«Lea» es imperativo de usted; «ejecútalo» es de tú.","proposed_fix":"Sustituye «Lea» por «Lee».","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-035bc06951b0-0019","severity":"minor","category":"dnt-violation","english_excerpt":"so a fifth card is Meetings again.","spanish_excerpt":"así que una quinta tarjeta vuelve a ser Meetings.","problem":"El nombre de categoría aparece sin formato de código, a diferencia de la forma obligatoria de la edición.","learner_impact":"La presentación deja de distinguir claramente el valor literal de la categoría del texto ordinario.","evidence":"Las normas del paquete exigen escribir las cuatro categorías como código; en la unidad anterior aparece `Meetings`.","proposed_fix":"Escribe el nombre como `Meetings`.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Dónde se detuvo |
|---|---|---|
| P-critical-05: cinco guías de conceptos y guía de APL | Revisado íntegramente como extractos | Se revisaron todas las unidades proporcionadas; no se revisaron los archivos completos. |

## What I checked

- Comparé las unidades EN y ES, incluidos elementos de lista, filas y texto accesible de Mermaid; señalé las omisiones detectadas.
- Revisé las seis formulaciones de la regla de tarjetas, el caso de exactamente 40 y la condición de `Alive`.
- Comparé las etiquetas de garantía y las advertencias de seguridad, incluidos comandos y límites de tiempo.
- Revisé las respuestas de ejercicios, identificadores y enlaces visibles; sus destinos y comportamiento requieren los archivos externos.
- Busqué problemas de registro, formato de categorías, claridad y límite de 29 palabras; también consideré el tono de los pasajes lúdicos.

## Systemic patterns

- Hay tres etiquetas de garantía incorrectas en `portability-abstraction-and-cost.md`: recorrido de `find-posix` (F002), opción de `pcre2grep` (F003) y reloj de sed (F004).
- Se omiten explicaciones completas en las unidades sobre eventos, APL y evidencia de garantías (F006–F008).

## Top 10 risks

1. F001 — Condición invertida en la descripción accesible de APL.
2. F002 — Visita de directorios presentada como garantizada.
3. F003 — Opción de compilación mal clasificada.
4. F004 — Reloj dependiente del rendimiento presentado como garantizado.
5. F005 — Nombre de categoría incorrecto y mezclado.
6. F006 — Falta el paso que incluye la tarjeta que cruza el límite.
7. F007 — Falta la explicación del suministro de nombres.
8. F008 — Faltan las fuentes de evidencia de las garantías.
9. F009 — Cambio de tratamiento en una instrucción de seguridad.
10. F010 — Categoría sin formato de código.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `concepts/events-callbacks-and-reactive-control.md` | PASS-WITH-FIXES | Omisión explicativa y formato de categoría. |
| `concepts/formal-languages-and-weird-machines.md` | PASS | No detecté defectos en las unidades suministradas. |
| `concepts/portability-abstraction-and-cost.md` | FAIL | Tres clases de garantía incorrectas y una omisión de evidencia. |
| `concepts/reading-adversarial-programs.md` | PASS | No detecté defectos en las unidades suministradas. |
| `concepts/state-and-control-beyond-variables.md` | PASS-WITH-FIXES | Instrucción con tratamiento de usted. |
| `languages/apl.md` | FAIL | Condición invertida, categoría incorrecta y explicación omitida. |

## What I could not verify

- Los archivos completos, las secciones no incluidas y la estructura global.
- Los destinos reales de los enlaces y los diagramas Mermaid completos.
- La ejecución de los programas, su salida y las afirmaciones sobre implementaciones.

## Confidence

**Alta** para los defectos citados: se pueden comprobar directamente en las unidades paralelas. La valoración de cada archivo se limita a los extractos disponibles.
