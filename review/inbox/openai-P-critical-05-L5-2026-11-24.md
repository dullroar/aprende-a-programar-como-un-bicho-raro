```json
{"juror_model":"OpenAI o3","lens":"L5","mode":"packet","packets_or_files_reviewed":["P-critical-05"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-e599c49f2f9c-0004","severity":"critical","category":"modal-logic","english_excerpt":"Label claims as guaranteed, implementation-permitted or accidentally exploited.","spanish_excerpt":"Etiquetar afirmaciones como permitido por la implementación, permitido por la implementación o aprovechado por accidente.","problem":"La lista repite «permitido por la implementación» y omite «garantizado». Cambia una de las tres clases de garantía que debe usar el lector.","learner_impact":"El lector puede clasificar una garantía como dependiente de la implementación y no reconocer la clase garantizada.","evidence":"Las tres etiquetas fijadas son «garantizado», «permitido por la implementación» y «aprovechado por accidente».","proposed_fix":"Restituye «garantizado» en la primera posición.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-3696dbbcdec7-0072","severity":"critical","category":"modal-logic","english_excerpt":"| POSIX `find -exec` substitutes `{}` as a whole argument | **guaranteed** within POSIX syntax |","spanish_excerpt":"| `find -exec` de POSIX sustituye `{}` como argumento completo | **permitido por la implementación** dentro de la sintaxis POSIX |","problem":"La sustitución de `{}` como argumento completo pasa de garantizada a permitida por la implementación. La salvedad sobre sustituciones dentro de argumentos más largos no cambia esa garantía.","learner_impact":"El lector puede creer que el comportamiento POSIX garantizado depende de la implementación.","evidence":"La primera etiqueta de la fila inglesa es «guaranteed»; la española es «permitido por la implementación».","proposed_fix":"Sustituye la etiqueta por «garantizado» y conserva el alcance POSIX.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/study-guides/languages/apl.md","segment":"s-698d7f9c4523-0020","severity":"critical","category":"number-operator","english_excerpt":"APL expresses the boundary in one comparison, `40≥`, \"is the total at most 40?\".","spanish_excerpt":"APL expresa el límite en una sola comparación, `41≥`, \"¿el total es como máximo 40?\".","problem":"El fragmento de código citado cambia el límite de 40 a 41 y contradice la pregunta que lo acompaña.","learner_impact":"El lector puede contar como tarjeta anterior al límite una que ya alcanzó 41 y conservar una tarjeta adicional.","evidence":"`41≥` también es verdadero para 41; `40≥` no lo es.","proposed_fix":"Restituye `40≥`.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/study-guides/languages/apl.md","segment":"s-ed850e2b415a-0025","severity":"critical","category":"number-operator","english_excerpt":"In `apl-weird`, `Alive←40≥T` is 1 or 0.","spanish_excerpt":"En `apl-weird`, `Alive←41≥T` vale 1 o 0.","problem":"La expresión citada cambia el límite de parada de 40 a 41.","learner_impact":"El lector esperará otra llamada cuando el total ya sea 41, aunque esa tarjeta debe ser la última.","evidence":"Con `T` igual a 41, `Alive←41≥T` da 1; `Alive←40≥T` da 0.","proposed_fix":"Restituye `Alive←40≥T`.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-c0ff59c3727b-0085","severity":"critical","category":"modal-logic","english_excerpt":"The control is a valid archive, which must run.","spanish_excerpt":"El control es un archivo tar válido, que puede ejecutarse.","problem":"El resultado exigido para el control pasa de obligatorio a posible. Es un cambio en la evidencia que debe producir la prueba.","learner_impact":"El lector podría aceptar una prueba cuyo archivo válido no se ejecuta.","evidence":"«must run» exige la ejecución; «puede ejecutarse» solo expresa posibilidad.","proposed_fix":"El control es un archivo tar válido, que debe ejecutarse.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-78a7d749b03d-0018","severity":"major","category":"protected-token","english_excerpt":"Categories cycle through Meetings, Coding, Debugging and Learning.","spanish_excerpt":"Las categorías se repiten en ciclo: `Meetingss`, `Coding`, `Debugging` y `Learning`.","problem":"La primera categoría tiene una s adicional y no coincide con el nombre protegido ni con la quinta categoría indicada más adelante en el mismo párrafo.","learner_impact":"El lector puede buscar o esperar una categoría `Meetingss` que el programa no imprime.","evidence":"El mismo segmento usa `Meetings` para la quinta tarjeta.","proposed_fix":"Cambia `Meetingss` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-41c0b10db2f5-0066","severity":"major","category":"protected-token","english_excerpt":"`XamlReader.Load` runs `ObjectDataProvider` methods during parsing","spanish_excerpt":"`XamlReader.Load` ejecuta métodos de `ObjectDataProviders` durante el análisis sintáctico","problem":"El identificador protegido `ObjectDataProvider` adquirió una s dentro de las comillas de código.","learner_impact":"El lector puede buscar o usar un identificador distinto del que describe la API.","evidence":"La fila inglesa y la fila s-1ef18b197bf9-0064 usan `ObjectDataProvider`, sin s final.","proposed_fix":"Restituye `ObjectDataProvider`.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/languages/apl.md","segment":"s-a015e53f9890-0009","severity":"major","category":"omission","english_excerpt":"A broken self-rewriting program may recurse without stopping: set `SANDBOX_TIMEOUT=40` for any change to `apl-weird`.","spanish_excerpt":"Un programa automodificable con un error puede no terminar: fija `SANDBOX_TIMEOUT=40` para cualquier cambio en `apl-weird`.","problem":"La advertencia conserva la posible falta de terminación y el límite de tiempo, pero omite que el mecanismo señalado es la recursión sin fin.","learner_impact":"El lector conoce el riesgo general, pero pierde una pista técnica para identificar cómo falla este programa.","evidence":"«may recurse without stopping» se reduce a «puede no terminar».","proposed_fix":"Indica que el programa puede recurrir sin detenerse y conserva la instrucción de límite de tiempo.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-035bc06951b0-0019","severity":"minor","category":"dnt-violation","english_excerpt":"The category of card *n* is `(n - 1) % 4`, so a fifth card is Meetings again.","spanish_excerpt":"La categoría de la tarjeta *n* es `(n - 1) % 4`, así que una quinta tarjeta vuelve a ser Meetings.","problem":"La categoría protegida aparece sin formato de código, aunque la edición exige ese formato para los cuatro nombres.","learner_impact":"La presentación deja de distinguir el valor literal de salida de la prosa.","evidence":"En la especificación del mismo archivo, la quinta categoría aparece como `Meetings`.","proposed_fix":"Escribe la última categoría como `Meetings`.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-e599c49f2f9c-0004","severity":"minor","category":"register","english_excerpt":"Place a notation on the Chomsky hierarchy and say what extra power turns a matcher into a computer: a stack, a counter, code blocks, callouts, a rewrite loop or a restart.","spanish_excerpt":"Ubicar una notación en la jerarquía de Chomsky. Decir qué poder extra convierte un buscador en una computadora: una pila, un contador, bloques de código, callouts, un bucle de reescritura o un reinicio.","problem":"Los objetivos dirigidos al lector usan infinitivos en vez de los imperativos de tú exigidos por el perfil. El mismo patrón aparece en otras listas de objetivos del paquete.","learner_impact":"Las instrucciones no mantienen el tratamiento uniforme de la edición.","evidence":"«Ubicar» y «Decir» corresponden a las órdenes inglesas «Place» y «say».","proposed_fix":"Usa imperativos de tú en la lista de objetivos.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-af5c54dc0e75-0070","severity":"minor","category":"terminology","english_excerpt":"| `setImmediate` runs its callback on a later turn | **guaranteed** | Documented scheduling. |","spanish_excerpt":"| `setImmediate` ejecuta su función de devolución de llamada en un turno posterior | **garantizado** | Programación documentada. |","problem":"«Programación documentada» puede leerse como código documentado, no como planificación documentada de la ejecución.","learner_impact":"El lector puede no entender qué comportamiento documentado respalda la garantía.","evidence":"La fila trata del turno en que se ejecuta la función de devolución de llamada; el inglés dice «scheduling».","proposed_fix":"Usa «Planificación documentada».","confidence":"medium","type":"defect"}
```

## Coverage

La cobertura se refiere solo a las unidades incluidas en el paquete, no a los archivos completos.

| Archivo | Estado | Dónde se detuvo |
|---|---|---|
| `concepts/events-callbacks-and-reactive-control.md` | Revisado completamente en el paquete | Fin de las unidades suministradas |
| `concepts/formal-languages-and-weird-machines.md` | Revisado completamente en el paquete | Fin de las unidades suministradas |
| `concepts/portability-abstraction-and-cost.md` | Revisado completamente en el paquete | Fin de las unidades suministradas |
| `concepts/reading-adversarial-programs.md` | Revisado completamente en el paquete | Fin de las unidades suministradas |
| `concepts/state-and-control-beyond-variables.md` | Revisado completamente en el paquete | Fin de las unidades suministradas |
| `languages/apl.md` | Revisado completamente en el paquete | Fin de las unidades suministradas |

## What I checked

- Comparé los tipos y cantidades de contenido de cada unidad EN/ES, incluidas las listas agrupadas y las filas de tablas; no vi elementos estructurales omitidos o duplicados en las unidades suministradas.
- Comprobé las seis especificaciones del reto y los pasajes adicionales sobre exactamente 40, incluida la aritmética de APL.
- Comparé etiquetas de garantía, condiciones, negaciones, cifras y respuestas de ejercicios.
- Revisé las advertencias de aislamiento y los identificadores, comandos y categorías citados.
- Comparé las cuatro etiquetas o descripciones Mermaid suministradas, y revisé términos, registro, longitud de frases y tono cuando había material pertinente.
- Comparé los destinos de enlaces visibles entre EN y ES; no pude abrir los destinos.

## Systemic patterns

- **Clases de garantía alteradas:** falta «garantizado» en `formal-languages-and-weird-machines.md:9` y se degrada a «permitido por la implementación» en `portability-abstraction-and-cost.md:120` (F001–F002).
- **Límite APL alterado en citas de código:** `apl.md:46` y `apl.md:56` cambian 40 por 41 (F003–F004).
- **Infinitivos en listas de objetivos:** aparecen en `formal-languages-and-weird-machines.md:9`, `reading-adversarial-programs.md:9` y `state-and-control-beyond-variables.md:9` (F010).

## Top 10 risks

1. F003 — La comparación APL cuenta incorrectamente el total 41.
2. F004 — La condición `Alive` permite continuar con 41.
3. F001 — La lista de garantías omite la clase garantizada.
4. F002 — Una garantía POSIX se presenta como dependiente de implementación.
5. F005 — El control de una prueba ya no tiene que ejecutarse.
6. F006 — Una categoría del ciclo tiene un nombre inexistente.
7. F007 — Se altera un identificador de la API de XAML.
8. F008 — La advertencia APL omite el mecanismo recursivo del fallo.
9. F009 — Una categoría protegida aparece sin formato de código.
10. F010 — Las listas de objetivos incumplen el registro imperativo.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `events-callbacks-and-reactive-control.md` | FAIL | Categoría mal escrita y problemas menores de presentación y terminología. |
| `formal-languages-and-weird-machines.md` | FAIL | Falta una clase de garantía en los objetivos. |
| `portability-abstraction-and-cost.md` | FAIL | Una garantía POSIX tiene la etiqueta incorrecta. |
| `reading-adversarial-programs.md` | FAIL | Se debilita un resultado obligatorio de prueba y se altera un identificador. |
| `state-and-control-beyond-variables.md` | PASS-WITH-FIXES | La lista de objetivos comparte el patrón de infinitivos señalado en F010. |
| `apl.md` | FAIL | Dos expresiones cambian el límite de 40 a 41. |

## What I could not verify

- El paquete contiene fragmentos, no los archivos completos ni el código ejecutable; no ejecuté programas ni pruebas.
- No pude comprobar que los enlaces y anclas existan o apunten a la sección correcta.
- Solo se suministraron textos Mermaid aislados, no los diagramas completos ni sus aristas.
- No se suministraron pasajes del currículo para contrastar las fases BICHO.
- No verifiqué externamente las afirmaciones originales sobre APIs o estándares.

## Confidence

**Alta** para las diferencias textuales y los casos límite citados; más limitada para integridad de archivos, ejecución y destinos externos, que el paquete no permite comprobar.
