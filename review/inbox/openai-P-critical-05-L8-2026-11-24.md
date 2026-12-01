```json
{"juror_model":"OpenAI o3","lens":"L8","mode":"packet","packets_or_files_reviewed":["P-critical-05"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-e599c49f2f9c-0004","severity":"critical","category":"meaning","english_excerpt":"6. Label claims as guaranteed, implementation-permitted or accidentally exploited.","spanish_excerpt":"6. Etiquetar afirmaciones como permitido por la implementación, permitido por la implementación o aprovechado por accidente.","problem":"Se sustituye la clase garantizado por una segunda aparición de permitido por la implementación. Las tres clases tienen garantías distintas.","learner_impact":"El lector no puede etiquetar una afirmación como garantizada según esta instrucción.","evidence":"La lista española repite «permitido por la implementación» y omite «garantizado».","proposed_fix":"6. Etiqueta las afirmaciones como garantizado, permitido por la implementación o aprovechado por accidente.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-3696dbbcdec7-0072","severity":"critical","category":"meaning","english_excerpt":"| POSIX `find -exec` substitutes `{}` as a whole argument | **guaranteed** within POSIX syntax","spanish_excerpt":"| `find -exec` de POSIX sustituye `{}` como argumento completo | **permitido por la implementación** dentro de la sintaxis POSIX","problem":"La etiqueta cambia una garantía POSIX por un comportamiento permitido por la implementación.","learner_impact":"El lector puede creer que la sustitución de un argumento completo depende de la implementación.","evidence":"La fila inglesa dice «guaranteed»; la española dice «permitido por la implementación». La excepción sobre un argumento más largo se conserva aparte.","proposed_fix":"Sustituye la etiqueta por **garantizado** dentro de la sintaxis POSIX.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/study-guides/languages/apl.md","segment":"s-698d7f9c4523-0020","severity":"critical","category":"code-touched","english_excerpt":"APL expresses the boundary in one comparison, `40≥`, \"is the total at most 40?\".","spanish_excerpt":"APL expresa el límite en una sola comparación, `41≥`, \"¿el total es como máximo 40?\".","problem":"Se altera el fragmento APL protegido y la comparación resultante contradice la explicación española.","learner_impact":"El lector puede contar un total de 41 como si aún no hubiera pasado el límite y conservar una tarjeta adicional.","evidence":"`41≥` es verdadero para 41; `40≥` es falso. Para horas 10, 12 y 19, el total ya es 41.","proposed_fix":"Restituye `40≥`.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/study-guides/languages/apl.md","segment":"s-ed850e2b415a-0025","severity":"critical","category":"code-touched","english_excerpt":"In `apl-weird`, `Alive←40≥T` is 1 or 0.","spanish_excerpt":"En `apl-weird`, `Alive←41≥T` vale 1 o 0.","problem":"La expresión citada cambia el umbral del programa de 40 a 41.","learner_impact":"El lector deduce que la cadena continúa con un total de 41, aunque ese total debe detenerla.","evidence":"Con `T` igual a 41, `41≥T` produce 1, pero `40≥T` produce 0.","proposed_fix":"Restituye `Alive←40≥T`.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-78a7d749b03d-0018","severity":"critical","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Meetingss`, `Coding`, `Debugging` y `Learning`.","problem":"El nombre de categoría protegido tiene una s adicional y también contradice la aparición correcta de `Meetings` en el mismo párrafo.","learner_impact":"El lector puede esperar o usar una categoría que el programa no imprime.","evidence":"La secuencia fijada por la edición empieza con `Meetings`, no con `Meetingss`.","proposed_fix":"Sustituye `Meetingss` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-41c0b10db2f5-0066","severity":"critical","category":"protected-token","english_excerpt":"`XamlReader.Load` runs `ObjectDataProvider` methods during parsing","spanish_excerpt":"`XamlReader.Load` ejecuta métodos de `ObjectDataProviders` durante el análisis sintáctico","problem":"Se altera el identificador protegido `ObjectDataProvider` al añadirle una s.","learner_impact":"El lector puede buscar o usar un nombre de tipo distinto del que se describe.","evidence":"La fila inglesa y la unidad s-1ef18b197bf9-0064 usan `ObjectDataProvider` en singular.","proposed_fix":"Sustituye `ObjectDataProviders` por `ObjectDataProvider`.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-c0ff59c3727b-0085","severity":"critical","category":"modal-logic","english_excerpt":"The control is a valid archive, which must run.","spanish_excerpt":"El control es un archivo tar válido, que puede ejecutarse.","problem":"La respuesta cambia la ejecución obligatoria del control por una posibilidad. Es crítico porque debilita el resultado que debe aportar la prueba.","learner_impact":"El lector puede aceptar como control válido una ejecución que no ejecuta el archivo.","evidence":"«must run» exige que se ejecute; «puede ejecutarse» no lo exige.","proposed_fix":"El control es un archivo tar válido, que debe ejecutarse.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/languages/apl.md","segment":"s-a015e53f9890-0009","severity":"major","category":"omission","english_excerpt":"A broken self-rewriting program may recurse without stopping: set `SANDBOX_TIMEOUT=40` for any change to `apl-weird`.","spanish_excerpt":"Un programa automodificable con un error puede no terminar: fija `SANDBOX_TIMEOUT=40` para cualquier cambio en `apl-weird`.","problem":"Se conserva la advertencia de no terminación, pero se omite el mecanismo específico: la recursión sin detenerse.","learner_impact":"El lector pierde una pista técnica sobre cómo puede fallar este programa automodificable.","evidence":"«may recurse without stopping» pasa a «puede no terminar», que no menciona recursión.","proposed_fix":"Restituye la posibilidad de recursión sin detenerse y conserva el límite de tiempo.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-e599c49f2f9c-0004","severity":"major","category":"meaning","english_excerpt":"4. Explain \"weird machine\" and \"language-theoretic security\" with an example from the entries, and say what a defender should do.","spanish_excerpt":"4. Explicar \"máquina rara\" (*weird machine*): la computación que un procesador de entradas realiza más allá de lo que sus autores previeron. Explicar \"seguridad basada en teoría de lenguajes\" con un ejemplo de las entradas. Decir qué debería hacer quien defiende.","problem":"El inglés pide explicar ambos conceptos con un ejemplo; la división española vincula el ejemplo solo con el segundo. Además, añade una definición específica que no figura en el objetivo inglés.","learner_impact":"El lector puede dar por cumplido el objetivo sin relacionar la máquina rara con un ejemplo de las entradas.","evidence":"En español, «con un ejemplo de las entradas» está únicamente en la segunda oración.","proposed_fix":"Pide explicar ambos conceptos con un ejemplo de las entradas y decir qué debería hacer quien defiende.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-e599c49f2f9c-0004","severity":"minor","category":"register","english_excerpt":"Place a notation on the Chomsky hierarchy","spanish_excerpt":"Ubicar una notación en la jerarquía de Chomsky.","problem":"Los objetivos usan infinitivos en lugar de las instrucciones en imperativo de tú exigidas por la edición.","learner_impact":"El registro de los objetivos no coincide con el de las instrucciones del libro.","evidence":"El mismo bloque continúa con «Explicar», «Describir» y «Etiquetar».","proposed_fix":"Usa imperativos de tú en los seis objetivos.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-7c994b509d47-0004","severity":"minor","category":"register","english_excerpt":"Write down, for any unfamiliar program, the *authority* it will run with: files, processes, network and environment.","spanish_excerpt":"Escribir, para cualquier programa desconocido, la *autoridad* con la que se ejecutará: archivos, procesos, red y entorno.","problem":"Los objetivos están redactados en infinitivo en vez de imperativo de tú.","learner_impact":"El registro cambia respecto de las instrucciones de la edición.","evidence":"El bloque también usa «Separar», «Encontrar» y «Nombrar».","proposed_fix":"Usa imperativos de tú en los seis objetivos.","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/study-guides/concepts/state-and-control-beyond-variables.md","segment":"s-d1a72851ef3e-0004","severity":"minor","category":"register","english_excerpt":"Describe any program as a machine: a state, a set of allowed steps, a representation and an invariant.","spanish_excerpt":"Describir cualquier programa como una máquina: un estado, un conjunto de pasos permitidos, una representación y un invariante.","problem":"Los objetivos usan infinitivos en lugar de imperativos de tú.","learner_impact":"El registro de este bloque no sigue el perfil de la edición.","evidence":"El bloque también usa «Explicar», «Distinguir» y «Enunciar».","proposed_fix":"Usa imperativos de tú en los seis objetivos.","confidence":"high","type":"defect"}
{"id":"F013","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-035bc06951b0-0019","severity":"minor","category":"style-profile","english_excerpt":"so a fifth card is Meetings again.","spanish_excerpt":"así que una quinta tarjeta vuelve a ser Meetings.","problem":"La categoría aparece sin formato de código, contrario a la regla de presentación de las cuatro categorías.","learner_impact":"La presentación no distingue este valor de salida del texto corriente.","evidence":"La edición exige escribir las categorías como código; en el párrafo anterior se usa `Meetings`.","proposed_fix":"Escribe la categoría como `Meetings`.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Límite de la revisión |
|---|---|---|
| P-critical-05: datos de edición y glosario | Revisado completamente | Solo las reglas y entradas proporcionadas |
| `concepts/events-callbacks-and-reactive-control.md` | Parcialmente | Las 10 unidades del paquete; no el archivo completo |
| `concepts/formal-languages-and-weird-machines.md` | Parcialmente | Las 17 unidades del paquete; no el archivo completo |
| `concepts/portability-abstraction-and-cost.md` | Parcialmente | Las 24 unidades del paquete; no el archivo completo |
| `concepts/reading-adversarial-programs.md` | Parcialmente | Las 15 unidades del paquete; no el archivo completo |
| `concepts/state-and-control-beyond-variables.md` | Parcialmente | Las 14 unidades del paquete; no el archivo completo |
| `languages/apl.md` | Parcialmente | Las 9 unidades del paquete; no el archivo completo |

Las rutas abreviadas de la tabla están bajo `lessons/study-guides/`.

## What I checked

- Comparé los tipos y el contenido de las 89 unidades EN/ES. No encontré unidades, filas o elementos de lista ausentes en el material presentado.
- Revisé las seis especificaciones repetidas del reto, las referencias a exactamente 40 y las expresiones APL cercanas al límite.
- Comparé etiquetas de garantía, condiciones de seguridad, respuestas de ejercicios y fragmentos de código o identificadores citados.
- Revisé los cuatro textos Mermaid de APL suministrados, los enlaces visibles y el registro de los bloques de objetivos.
- Busqué referencias a fases y a BICHO; el paquete no contiene la tabla ni el diagrama curricular.

## Systemic patterns

- Los objetivos aparecen en infinitivo en tres guías: F010, F011 y F012.
- El umbral APL se altera en dos explicaciones de la misma guía: F003 y F004.
- Hay nombres protegidos incorrectos en dos guías: F005 y F006. F013 es un problema distinto de formato de categoría.

## Top 10 risks

1. F003 — El comparador APL citado incluye 41.
2. F004 — La condición `Alive` citada mantiene activa la ejecución con 41.
3. F001 — Se pierde la clase de garantía «garantizado».
4. F002 — Una garantía POSIX se rebaja a comportamiento permitido.
5. F007 — El control de una prueba pasa de obligatorio a posible.
6. F005 — Una categoría de salida se escribe incorrectamente.
7. F006 — Se altera el nombre del tipo XAML.
8. F008 — La advertencia omite la recursión como mecanismo de fallo.
9. F009 — El requisito de ejemplo queda ligado solo a uno de los dos conceptos.
10. F010–F012 — Tres bloques de objetivos incumplen el registro de instrucciones.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `events-callbacks-and-reactive-control.md` | FAIL | Categoría protegida incorrecta. |
| `formal-languages-and-weird-machines.md` | FAIL | Clase de garantía omitida y objetivo alterado. |
| `portability-abstraction-and-cost.md` | FAIL | Garantía POSIX mal clasificada. |
| `reading-adversarial-programs.md` | FAIL | Identificador alterado y requisito de prueba debilitado. |
| `state-and-control-beyond-variables.md` | PASS-WITH-FIXES | Registro de los objetivos. |
| `apl.md` | FAIL | Dos comparadores citados cambian el límite. |

Los veredictos se limitan a las unidades suministradas.

## What I could not verify

- Los archivos completos, el código ejecutable y el comportamiento real de sus pruebas no están incluidos.
- No se proporcionan los destinos de los enlaces; solo pude comparar sus rutas y anclas visibles.
- No se incluyen las fases curriculares, su diagrama, tabla de semanas ni explicación del acrónimo; no puedo verificar su coherencia L8.
- Los fragmentos Mermaid son etiquetas y texto accesible, no diagramas completos; no pude comprobar conexiones ni ramas.
- No pude contar la estructura total de los archivos ni comprobar contenido fuera de las unidades.

## Confidence

**Alta** para las discrepancias citadas y las comparaciones de límites. Es limitada para la integridad de archivos completos, enlaces, ejecución y coherencia curricular, porque el paquete no los proporciona.
