```json
{"juror_model":"OpenAI o3","lens":"L9","mode":"packet","packets_or_files_reviewed":["P-critical-05"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-e599c49f2f9c-0004","severity":"critical","category":"meaning","english_excerpt":"6. Label claims as guaranteed, implementation-permitted or accidentally exploited.","spanish_excerpt":"6. Etiquetar afirmaciones como permitido por la implementación, permitido por la implementación o aprovechado por accidente.","problem":"Se sustituye «garantizado» por una segunda aparición de «permitido por la implementación». Las tres clases de garantía dejan de estar disponibles en el objetivo.","learner_impact":"El estudiante puede clasificar una afirmación garantizada como solo permitida por una implementación.","evidence":"La lista española repite la segunda etiqueta y omite la primera.","proposed_fix":"Sustituye la primera aparición de «permitido por la implementación» por «garantizado».","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-3696dbbcdec7-0072","severity":"critical","category":"meaning","english_excerpt":"| POSIX `find -exec` substitutes `{}` as a whole argument | **guaranteed** within POSIX syntax |","spanish_excerpt":"| `find -exec` de POSIX sustituye `{}` como argumento completo | **permitido por la implementación** dentro de la sintaxis POSIX |","problem":"La sustitución de `{}` como argumento completo cambia de garantizada a permitida por la implementación.","learner_impact":"El estudiante atribuirá una garantía POSIX a una decisión específica de implementación.","evidence":"La fila inglesa reserva la falta de especificación para `{}` dentro de un argumento más largo, no para el argumento completo.","proposed_fix":"Cambia la etiqueta a «**garantizado** dentro de la sintaxis POSIX».","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/study-guides/languages/apl.md","segment":"s-698d7f9c4523-0020","severity":"critical","category":"number-operator","english_excerpt":"APL expresses the boundary in one comparison, `40≥`, \"is the total at most 40?\".","spanish_excerpt":"APL expresa el límite en una sola comparación, `41≥`, \"¿el total es como máximo 40?\".","problem":"La comparación protegida cambia de `40≥` a `41≥`, aunque la explicación sigue diciendo «como máximo 40».","learner_impact":"El lector puede implementar o interpretar una condición que continúa cuando el total ya es 41.","evidence":"Con totales 12, 25 y 41, `41≥` cuenta las tres tarjetas antes de sumar una; `40≥` cuenta dos y conserva tres.","proposed_fix":"Restaura `40≥`.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/study-guides/languages/apl.md","segment":"s-ed850e2b415a-0025","severity":"critical","category":"number-operator","english_excerpt":"In `apl-weird`, `Alive←40≥T` is 1 or 0.","spanish_excerpt":"En `apl-weird`, `Alive←41≥T` vale 1 o 0.","problem":"Se cambia el límite de la expresión que controla si se crea y ejecuta la siguiente función.","learner_impact":"El lector esperará otra tarjeta después de alcanzar un total de 41, cuando ya debe detenerse.","evidence":"Para `T` igual a 41, `40≥T` es 0 y `41≥T` es 1.","proposed_fix":"Restaura `Alive←40≥T`.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-c0ff59c3727b-0085","severity":"critical","category":"modal-logic","english_excerpt":"The control is a valid archive, which must run.","spanish_excerpt":"El control es un archivo tar válido, que puede ejecutarse.","problem":"El control positivo pasa de tener que ejecutarse a poder ejecutarse. Eso debilita el criterio de evidencia del ejercicio.","learner_impact":"El estudiante puede aceptar una prueba que rechaza también el archivo válido y, por tanto, no demuestra que el intérprete funcione.","evidence":"«Must run» exige la ejecución; «puede ejecutarse» no la exige.","proposed_fix":"El control es un archivo tar válido, que debe ejecutarse.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-78a7d749b03d-0018","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Meetingss`, `Coding`, `Debugging` y `Learning`.","problem":"La especificación cambia `Meetings` por `Meetingss`. Es crítica porque altera una categoría exigida del reto y la salida que una implementación conforme debería producir.","learner_impact":"El estudiante puede generar o esperar una categoría que no coincide con la salida del programa.","evidence":"La misma unidad llama `Meetings` a la categoría de la quinta tarjeta.","proposed_fix":"Sustituye `Meetingss` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-41c0b10db2f5-0066","severity":"major","category":"protected-token","english_excerpt":"| `XamlReader.Load` runs `ObjectDataProvider` methods during parsing |","spanish_excerpt":"| `XamlReader.Load` ejecuta métodos de `ObjectDataProviders` durante el análisis sintáctico |","problem":"El identificador de la API lleva una «s» adicional en la traducción.","learner_impact":"El estudiante puede buscar o usar un nombre de tipo incorrecto al investigar el comportamiento de XAML.","evidence":"La fila inglesa y la unidad s-1ef18b197bf9-0064 usan `ObjectDataProvider`, en singular.","proposed_fix":"Restaura `ObjectDataProvider`.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/languages/apl.md","segment":"s-a015e53f9890-0009","severity":"minor","category":"omission","english_excerpt":"A broken self-rewriting program may recurse without stopping: set `SANDBOX_TIMEOUT=40` for any change to `apl-weird`.","spanish_excerpt":"Un programa automodificable con un error puede no terminar: fija `SANDBOX_TIMEOUT=40` para cualquier cambio en `apl-weird`.","problem":"Se conserva el límite de tiempo, pero se omite que el modo de fallo advertido es la recursión sin detenerse.","learner_impact":"El lector conoce el riesgo de no terminar, pero pierde la pista sobre el mecanismo que puede causarlo.","evidence":"«May recurse without stopping» se reduce a «puede no terminar».","proposed_fix":"Un programa automodificable con un error puede recurrir sin detenerse: fija `SANDBOX_TIMEOUT=40` para cualquier cambio en `apl-weird`.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-035bc06951b0-0019","severity":"minor","category":"style-profile","english_excerpt":"The category of card *n* is `(n - 1) % 4`, so a fifth card is Meetings again.","spanish_excerpt":"La categoría de la tarjeta *n* es `(n - 1) % 4`, así que una quinta tarjeta vuelve a ser Meetings.","problem":"La categoría aparece sin formato de código, contrario a la regla de la edición para estos cuatro nombres.","learner_impact":"El nombre de salida queda menos claramente distinguido de la prosa.","evidence":"En la especificación del mismo archivo las categorías están delimitadas con acentos graves.","proposed_fix":"Escribe `Meetings` como código.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-e599c49f2f9c-0004","severity":"minor","category":"style-profile","english_excerpt":"Place a notation on the Chomsky hierarchy and say what extra power turns a matcher into a computer: a stack, a counter, code blocks, callouts, a rewrite loop or a restart.","spanish_excerpt":"Ubicar una notación en la jerarquía de Chomsky. Decir qué poder extra convierte un buscador en una computadora: una pila, un contador, bloques de código, callouts, un bucle de reescritura o un reinicio.","problem":"Los seis objetivos usan infinitivos en lugar de las instrucciones en imperativo de tú exigidas por el perfil.","learner_impact":"Las instrucciones se presentan con un registro distinto al establecido para la edición.","evidence":"La lista empieza con «Ubicar» y «Decir» y continúa con «Explicar», «Describir» y «Etiquetar».","proposed_fix":"Convierte los verbos de los seis objetivos a imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-7c994b509d47-0004","severity":"minor","category":"style-profile","english_excerpt":"Write down, for any unfamiliar program, the *authority* it will run with: files, processes, network and environment.","spanish_excerpt":"Escribir, para cualquier programa desconocido, la *autoridad* con la que se ejecutará: archivos, procesos, red y entorno.","problem":"Los seis objetivos usan infinitivos en vez de imperativos de tú.","learner_impact":"Las instrucciones no mantienen el registro establecido para la edición.","evidence":"La lista usa «Escribir», «Separar», «Encontrar», «Nombrar», «Explicar» y «Etiquetar».","proposed_fix":"Convierte los verbos de los seis objetivos a imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/study-guides/concepts/state-and-control-beyond-variables.md","segment":"s-d1a72851ef3e-0004","severity":"minor","category":"style-profile","english_excerpt":"Describe any program as a machine: a state, a set of allowed steps, a representation and an invariant.","spanish_excerpt":"Describir cualquier programa como una máquina: un estado, un conjunto de pasos permitidos, una representación y un invariante.","problem":"Los seis objetivos usan infinitivos en vez de imperativos de tú.","learner_impact":"Las instrucciones no mantienen el registro establecido para la edición.","evidence":"La lista empieza con «Describir» y termina con «Etiquetar».","proposed_fix":"Convierte los verbos de los seis objetivos a imperativos de tú.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo | Estado | Alcance |
|---|---|---|
| `concepts/events-callbacks-and-reactive-control.md` | Parcial | Revisadas las 10 unidades incluidas; no se proporcionó el archivo completo. |
| `concepts/formal-languages-and-weird-machines.md` | Parcial | Revisadas las 17 unidades incluidas; no se proporcionó el archivo completo. |
| `concepts/portability-abstraction-and-cost.md` | Parcial | Revisadas las 24 unidades incluidas; no se proporcionó el archivo completo. |
| `concepts/reading-adversarial-programs.md` | Parcial | Revisadas las 15 unidades incluidas; no se proporcionó el archivo completo. |
| `concepts/state-and-control-beyond-variables.md` | Parcial | Revisadas las 14 unidades incluidas; no se proporcionó el archivo completo. |
| `languages/apl.md` | Parcial | Revisadas las 9 unidades incluidas; no se proporcionó el archivo completo. |

## What I checked

- Comparé los pares de unidades proporcionados, incluidos los seis elementos de cada lista de objetivos y los cuatro elementos de cada ejercicio agrupado. No encontré elementos o filas enteras ausentes o duplicados.
- Comprobé las seis especificaciones del reto y las explicaciones adicionales del límite de 40.
- Comparé las etiquetas de garantía, las respuestas de ejercicios y los tokens protegidos visibles.
- Revisé las advertencias de seguridad y el texto accesible de Mermaid disponible.
- Comparé la cantidad y los destinos escritos de los enlaces en los fragmentos; no pude comprobar sus destinos reales.

## Systemic patterns

- Las listas de objetivos usan infinitivos en lugar de imperativos: F010, F011 y F012.
- Hay alteraciones de tokens técnicos en prosa: `Meetingss` en F006, `ObjectDataProviders` en F007 y las comparaciones de APL en F003 y F004.

## Top 10 risks

1. F003 — La comparación de APL incluye erróneamente el total 41.
2. F004 — La condición de continuación de `apl-weird` cambia el límite.
3. F001 — Se pierde la clase de garantía «garantizado».
4. F002 — Una garantía POSIX se rebaja a comportamiento dependiente de implementación.
5. F005 — El control positivo del ejercicio deja de ser obligatorio.
6. F006 — La especificación del reto contiene una categoría incorrecta.
7. F007 — El nombre de un tipo XAML queda incorrecto.
8. F008 — La advertencia de APL omite la recursión como mecanismo del fallo.
9. F009 — Una categoría de salida pierde el formato de código exigido.
10. F010 — Los objetivos de una guía incumplen el registro imperativo.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `concepts/events-callbacks-and-reactive-control.md` | FAIL | Categoría incorrecta en la especificación y formato inconsistente. |
| `concepts/formal-languages-and-weird-machines.md` | FAIL | Falta una clase de garantía en los objetivos. |
| `concepts/portability-abstraction-and-cost.md` | FAIL | Una garantía POSIX está mal clasificada. |
| `concepts/reading-adversarial-programs.md` | FAIL | Se debilita un criterio de evidencia y cambia un identificador. |
| `concepts/state-and-control-beyond-variables.md` | PASS-WITH-FIXES | Los objetivos incumplen el registro prescrito. |
| `languages/apl.md` | FAIL | Dos expresiones cambian el límite de parada. |

## What I could not verify

- Los archivos completos, secciones no incluidas, diagramas completos y código ejecutable no están en el paquete.
- No pude ejecutar programas ni comprobar los destinos de los enlaces o las propiedades reales del entorno aislado.
- No se incluyeron pasajes de currículo ni desarrollo del acrónimo BICHO para comparar entre archivos.

## Confidence

**Alta** para las discrepancias citadas entre unidades; limitada para cualquier conclusión sobre archivos completos, ejecución o destinos de enlaces.
