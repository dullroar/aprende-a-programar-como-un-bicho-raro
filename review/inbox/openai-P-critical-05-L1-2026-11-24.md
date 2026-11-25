```json
{"juror_model":"OpenAI o3","lens":"L1","mode":"packet","packets_or_files_reviewed":["P-critical-05"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-e599c49f2f9c-0004","severity":"critical","category":"meaning","english_excerpt":"6. Label claims as guaranteed, implementation-permitted or accidentally exploited.","spanish_excerpt":"6. Etiquetar afirmaciones como permitido por la implementación, permitido por la implementación o aprovechado por accidente.","problem":"La lista repite «permitido por la implementación» y omite «garantizado». Cambia las clases de garantía que el objetivo pide distinguir.","learner_impact":"El lector puede clasificar una garantía documentada como dependiente de la implementación y no identificar la categoría garantizada.","evidence":"El inglés enumera tres etiquetas distintas; el español enumera solo dos.","proposed_fix":"Sustituir la primera aparición de «permitido por la implementación» por «garantizado».","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/languages/apl.md","segment":"s-698d7f9c4523-0020","severity":"critical","category":"code-semantics","english_excerpt":"APL expresses the boundary in one comparison, `40≥`, \"is the total at most 40?\".","spanish_excerpt":"APL expresa el límite en una sola comparación, `41≥`, \"¿el total es como máximo 40?\".","problem":"La expresión citada cambia el límite de 40 a 41 y contradice su propia explicación. El mismo cambio aparece en `Alive←41≥T` en s-ed850e2b415a-0025.","learner_impact":"El lector puede creer que un total de 41 debe continuar o copiar una comparación que conserva una tarjeta adicional.","evidence":"Con total 41, `40≥` es falso y `41≥` es verdadero.","proposed_fix":"Restaurar `40≥` y `Alive←40≥T` en las dos referencias.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-3696dbbcdec7-0072","severity":"critical","category":"meaning","english_excerpt":"| POSIX `find -exec` substitutes `{}` as a whole argument | **guaranteed** within POSIX syntax |","spanish_excerpt":"| `find -exec` de POSIX sustituye `{}` como argumento completo | **permitido por la implementación** dentro de la sintaxis POSIX |","problem":"La traducción rebaja una garantía POSIX a comportamiento permitido por una implementación. La excepción sobre sustitución dentro de un argumento más largo no cambia la garantía para el argumento completo.","learner_impact":"El lector puede tratar una garantía portable de POSIX como una dependencia particular de implementación.","evidence":"Las etiquetas de la misma fila son «guaranteed» en inglés y «permitido por la implementación» en español.","proposed_fix":"Cambiar la etiqueta por **garantizado** dentro de la sintaxis POSIX.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-c0ff59c3727b-0085","severity":"critical","category":"modal-logic","english_excerpt":"The control is a valid archive, which must run.","spanish_excerpt":"El control es un archivo tar válido, que puede ejecutarse.","problem":"«Puede» sustituye la obligación de ejecutar el control válido por una posibilidad. Cambia el resultado que la prueba debe exigir.","learner_impact":"Una prueba que también rechaza el archivo válido podría aceptarse como suficiente.","evidence":"En inglés, el control válido debe ejecutarse; en español, solo puede hacerlo.","proposed_fix":"El control es un archivo tar válido, que debe ejecutarse.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-78a7d749b03d-0018","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Meetingss`, `Coding`, `Debugging` y `Learning`.","problem":"La primera categoría tiene una «s» adicional. El mismo párrafo usa `Meetings` correctamente para la quinta tarjeta.","learner_impact":"El lector puede esperar o buscar una categoría de salida que no coincide con la especificación.","evidence":"`Meetingss` y `Meetings` son cadenas distintas; la categoría protegida es `Meetings`.","proposed_fix":"Cambiar `Meetingss` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-217394c322d9-0007","severity":"critical","category":"safety-warning","english_excerpt":"Read the source first and run it in the sandbox first (`sandbox/container/run-image.sh src/javascript-events`).","spanish_excerpt":"Lee primero el código fuente y ejecútalo antes en un entorno aislado (*sandbox*) que limita el acceso al sistema anfitrión (`sandbox/container/run-image.sh src/javascript-events`).","problem":"La traducción añade una afirmación de aislamiento del anfitrión que no figura en el inglés. Es una afirmación de seguridad cuya validez no puede establecerse con los fragmentos del paquete.","learner_impact":"El lector puede confiar en una restricción del anfitrión sin conocer sus límites reales.","evidence":"El código y la configuración del entorno aislado no están incluidos; la misma adición aparece en los modelos de seguridad de portability, state y APL.","proposed_fix":"Eliminar la afirmación añadida o verificarla y documentar sus límites en el texto fuente.","confidence":"high","type":"risk"}
{"id":"F007","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-41c0b10db2f5-0066","severity":"major","category":"protected-token","english_excerpt":"| `XamlReader.Load` runs `ObjectDataProvider` methods during parsing |","spanish_excerpt":"| `XamlReader.Load` ejecuta métodos de `ObjectDataProviders` durante el análisis sintáctico |","problem":"El nombre de la clase citada cambia de `ObjectDataProvider` a `ObjectDataProviders`.","learner_impact":"El lector puede buscar o intentar usar un identificador que no corresponde al descrito.","evidence":"La fila inglesa y la fila española difieren por una «s» final dentro del identificador.","proposed_fix":"Restaurar `ObjectDataProvider`.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-e599c49f2f9c-0004","severity":"major","category":"omission","english_excerpt":"4. Explain \"weird machine\" and \"language-theoretic security\" with an example from the entries, and say what a defender should do.","spanish_excerpt":"4. Explicar \"máquina rara\" (*weird machine*): la computación que un procesador de entradas realiza más allá de lo que sus autores previeron. Explicar \"seguridad basada en teoría de lenguajes\" con un ejemplo de las entradas. Decir qué debería hacer quien defiende.","problem":"El ejemplo de las entradas queda vinculado solo a la seguridad basada en teoría de lenguajes, no a la explicación de ambos conceptos. Además, se añade una definición que el objetivo inglés no contiene.","learner_impact":"El lector puede completar el objetivo sin aplicar un ejemplo de las entradas al concepto de máquina rara.","evidence":"El inglés agrupa ambos conceptos antes de «with an example»; el español separa las instrucciones y coloca el ejemplo únicamente en la segunda.","proposed_fix":"Pedir que se expliquen ambos conceptos con un ejemplo de las entradas, sin añadir una definición al objetivo.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-035bc06951b0-0019","severity":"minor","category":"protected-token","english_excerpt":"The category of card *n* is `(n - 1) % 4`, so a fifth card is Meetings again.","spanish_excerpt":"La categoría de la tarjeta *n* es `(n - 1) % 4`, así que una quinta tarjeta vuelve a ser Meetings.","problem":"La categoría protegida aparece sin formato de código, a diferencia de la forma exigida para estas categorías.","learner_impact":"La presentación deja de distinguir el valor exacto de salida de la prosa.","evidence":"El párrafo de la especificación del mismo archivo escribe `Meetings` como código.","proposed_fix":"Escribir `Meetings` con formato de código.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-e599c49f2f9c-0004","severity":"minor","category":"style-profile","english_excerpt":"Place a notation on the Chomsky hierarchy and say what extra power turns a matcher into a computer: a stack, a counter, code blocks, callouts, a rewrite loop or a restart.","spanish_excerpt":"Ubicar una notación en la jerarquía de Chomsky. Decir qué poder extra convierte un buscador en una computadora: una pila, un contador, bloques de código, callouts, un bucle de reescritura o un reinicio.","problem":"Los objetivos usan infinitivos en lugar de las instrucciones en imperativo de tú exigidas por el perfil. El patrón también aparece en las listas iniciales de reading-adversarial-programs y state-and-control-beyond-variables.","learner_impact":"Las instrucciones no siguen el registro uniforme de la edición.","evidence":"«Ubicar» y «Decir» son infinitivos, no imperativos de tú.","proposed_fix":"Convertir los verbos instructivos de estas listas a imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/languages/apl.md","segment":"s-a015e53f9890-0009","severity":"minor","category":"omission","english_excerpt":"A broken self-rewriting program may recurse without stopping: set `SANDBOX_TIMEOUT=40` for any change to `apl-weird`.","spanish_excerpt":"Un programa automodificable con un error puede no terminar: fija `SANDBOX_TIMEOUT=40` para cualquier cambio en `apl-weird`.","problem":"Se conserva la advertencia de no terminación y el límite de tiempo, pero se omite que el mecanismo señalado es la recursión sin fin.","learner_impact":"El lector no recibe la pista específica sobre cómo puede producirse el fallo.","evidence":"«Recurse without stopping» se reduce a «no terminar».","proposed_fix":"Indicar que el programa puede seguir recurriendo sin detenerse y conservar la instrucción del límite de tiempo.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo | Estado | Alcance |
|---|---|---|
| `concepts/events-callbacks-and-reactive-control.md` | Parcial | Los 10 fragmentos suministrados; no el archivo completo. |
| `concepts/formal-languages-and-weird-machines.md` | Parcial | Los 17 fragmentos suministrados; no el archivo completo. |
| `concepts/portability-abstraction-and-cost.md` | Parcial | Los 24 fragmentos suministrados; no el archivo completo. |
| `concepts/reading-adversarial-programs.md` | Parcial | Los 15 fragmentos suministrados; no el archivo completo. |
| `concepts/state-and-control-beyond-variables.md` | Parcial | Los 14 fragmentos suministrados; no el archivo completo. |
| `languages/apl.md` | Parcial | Los 9 fragmentos suministrados; no el archivo completo. |

## What I checked

- Comparé los 89 fragmentos EN/ES, incluidos los números, condiciones, negaciones y modales.
- Verifiqué las seis reproducciones de la especificación de tarjetas y las demás referencias suministradas al límite de 40.
- Comparé todas las etiquetas de garantía incluidas, sus definiciones y los resultados de los ejercicios.
- Inventarié las unidades: eventos, 4 párrafos y 6 filas; lenguajes formales, 3 párrafos, 11 filas y 8 ítems; portabilidad, 4 párrafos, 17 filas y 6 ítems; lectura adversarial, 7 párrafos, 6 filas y 10 ítems; estado, 3 párrafos, 9 filas y 10 ítems; APL, 5 párrafos y 4 etiquetas Mermaid. No encontré diferencias de cantidad en esas unidades.
- Comparé los destinos de enlaces visibles entre EN y ES; no comprobé que existan los destinos.
- Revisé las advertencias de seguridad, identificadores citados, etiquetas Mermaid visibles, terminología y registro de los fragmentos.

## Systemic patterns

- Comparación APL modificada en dos lugares: s-698d7f9c4523-0020 y s-ed850e2b415a-0025.
- Afirmación añadida sobre aislamiento del anfitrión en los modelos de seguridad de eventos, portabilidad, estado y APL.
- Objetivos en infinitivo en las listas iniciales de lenguajes formales, lectura adversarial y estado.

## Top 10 risks

1. **F001** — Falta la clase de garantía «garantizado» en un objetivo.
2. **F002** — Dos expresiones APL cambian el límite de 40 a 41.
3. **F003** — Una garantía POSIX se etiqueta como dependiente de implementación.
4. **F004** — El control válido de una prueba pasa de obligatorio a posible.
5. **F005** — Una categoría de salida se escribe `Meetingss`.
6. **F006** — Se añade una afirmación de seguridad no verificable con el paquete.
7. **F007** — Se modifica el identificador `ObjectDataProvider`.
8. **F008** — Un objetivo deja de pedir un ejemplo para ambos conceptos.
9. **F011** — La advertencia APL pierde el mecanismo de recursión.
10. **F009** — Una categoría protegida carece de formato de código.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `concepts/events-callbacks-and-reactive-control.md` | FAIL | Categoría protegida incorrecta y afirmación de aislamiento añadida. |
| `concepts/formal-languages-and-weird-machines.md` | FAIL | Clase de garantía omitida y alcance de un objetivo reducido. |
| `concepts/portability-abstraction-and-cost.md` | FAIL | Garantía POSIX mal clasificada. |
| `concepts/reading-adversarial-programs.md` | FAIL | Resultado obligatorio de prueba debilitado e identificador alterado. |
| `concepts/state-and-control-beyond-variables.md` | PASS-WITH-FIXES | Registro de objetivos y afirmación de aislamiento añadida. |
| `languages/apl.md` | FAIL | Comparaciones citadas con el límite incorrecto. |

## What I could not verify

- Los archivos completos, secciones omitidas del paquete, diagramas Mermaid completos y destinos reales de enlaces.
- El código APL y la configuración efectiva del entorno aislado.
- Las fases BICHO y sus evidencias curriculares: no aparecen en los fragmentos suministrados.
- La ejecución real de los programas o las afirmaciones sobre comportamiento de bibliotecas.

## Confidence

**Alta** en las diferencias textuales y de límites señaladas; **media** en el riesgo de aislamiento, porque falta su configuración.
