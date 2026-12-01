```json
{"juror_model":"ChatGPT","lens":"L7","mode":"packet","packets_or_files_reviewed":["P-critical-05"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"lessons/study-guides/languages/apl.md","segment":"s-698d7f9c4523-0020","severity":"critical","category":"number-operator","english_excerpt":null,"spanish_excerpt":"APL expresa el límite en una sola comparación, `41≥`, \"¿el total es como máximo 40?\".","problem":"La comparación citada incluye 41, pero la explicación dice que solo incluye totales de hasta 40.","learner_impact":"El lector puede contar una tarjeta cuyo total ya superó el límite y conservar una tarjeta adicional.","evidence":"Para un total de 41, `41≥41` es verdadero; el reto exige detenerse con esa tarjeta.","proposed_fix":"Verifica la comparación contra el código y corrige el operador o su explicación para que el límite sea 40.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/languages/apl.md","segment":"s-ed850e2b415a-0025","severity":"critical","category":"number-operator","english_excerpt":null,"spanish_excerpt":"En `apl-weird`, `Alive←41≥T` vale 1 o 0.","problem":"La expresión mantiene `Alive` en 1 cuando el total es 41, aunque el texto describe un mecanismo que debe detenerse al superar 40.","learner_impact":"El lector esperaría que se definiera y llamara otra tarjeta después de alcanzar 41.","evidence":"Con `T` igual a 41, `41≥T` vale 1; el diagrama del segmento s-3894643a82b3-0038 dice que `Alive` vale 1 mientras el total no pase de 40.","proposed_fix":"Contrasta la expresión con el programa y corrige la comparación o la descripción del mecanismo.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-78a7d749b03d-0018","severity":"critical","category":"protected-token","english_excerpt":null,"spanish_excerpt":"Las categorías se repiten en ciclo: `Meetingss`, `Coding`, `Debugging` y `Learning`.","problem":"`Meetingss` altera el valor protegido `Meetings` y contradice la quinta categoría indicada más adelante en el mismo párrafo.","learner_impact":"El lector puede esperar o comprobar una categoría que no corresponde a la salida del programa.","evidence":"El mismo párrafo identifica la quinta categoría como `Meetings`.","proposed_fix":"Sustituye `Meetingss` por `Meetings`.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-e599c49f2f9c-0004","severity":"critical","category":"terminology","english_excerpt":null,"spanish_excerpt":"6. Etiquetar afirmaciones como permitido por la implementación, permitido por la implementación o aprovechado por accidente.","problem":"La lista repite una clase de garantía y omite `garantizado`. Las tres clases son distintas.","learner_impact":"El estudiante carece de la etiqueta necesaria para clasificar un comportamiento garantizado.","evidence":"El propio archivo usa `garantizado` en sus filas de garantías, por ejemplo en s-6e144a2a4832-0055.","proposed_fix":"Sustituye una de las dos repeticiones por `garantizado`.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-3696dbbcdec7-0072","severity":"critical","category":"terminology","english_excerpt":null,"spanish_excerpt":"| `find -exec` de POSIX sustituye `{}` como argumento completo | **permitido por la implementación** dentro de la sintaxis POSIX | POSIX deja sin especificar la sustitución dentro de un argumento más largo, como `{}/b09`; GNU find 4.9, bfs 3.1.2 y busybox 1.36.1 la hacen en la entrada probada. |","problem":"La sustitución de un argumento compuesto únicamente por `{}` es una garantía de POSIX, no solo una posibilidad de implementación. La explicación de la fila trata el caso distinto de `{}` dentro de un argumento más largo.","learner_impact":"El lector clasificará una garantía portable como dependiente de la implementación y puede confundirla con el caso no especificado.","evidence":"La afirmación etiquetada se refiere a `{}` completo; el ejemplo `{}/b09` no es ese caso.","proposed_fix":"Etiqueta como `garantizado` la sustitución del argumento completo y distingue el caso de un argumento más largo.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-c0ff59c3727b-0085","severity":"critical","category":"safety-warning","english_excerpt":null,"spanish_excerpt":"2. **Explica.** ¿Por qué no hay riesgo en ejecutar `tcl-weird` cuando `unknown` ejecuta como código el texto de una tabla? *(La tabla es una tabla `TEMP`, creada en memoria por el programa a partir de literales, así que nadie más puede escribir en ella. La frontera es la privacidad de esa tabla, no ninguna comprobación del texto.)*","problem":"La pregunta afirma que ejecutar el programa no entraña ningún riesgo. La privacidad de esa tabla solo limita una vía de influencia; no demuestra la seguridad de toda la ejecución.","learner_impact":"Un lector podría omitir la revisión del código o el aislamiento por creer que la tabla privada elimina todos los riesgos.","evidence":"La misma guía advierte en s-037ffbc53dd8-0007 que el código inicia procesos y ejecuta intérpretes de comandos, y pide ejecutarlo primero en un entorno aislado.","proposed_fix":"Limita la pregunta y la respuesta al riesgo de que otra conexión modifique esa tabla; conserva las precauciones de ejecución.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/study-guides/concepts/portability-abstraction-and-cost.md","segment":"s-478d6c838ba3-0052","severity":"major","category":"structure","english_excerpt":null,"spanish_excerpt":"| **16** tienen la garantía \"permitido por la implementación\" | APL, `awk-weird`, `cobol-weird`, `forth-weird`, `haskell-weird`, `lisp-weird`, `m4`, `regex-perl`, `regex-pcre2`, `regex-pcre2grep`, las dos entradas de tar, Tcl, `tcl-weird` y `ex-weird`. |","problem":"El recuento de la fila no coincide con su enumeración: aparecen 15 entradas al contar las dos de tar por separado.","learner_impact":"El lector obtiene un recuento incorrecto o no sabe qué entrada falta.","evidence":"Hay diez entradas antes de las dos de tar y tres después: 10 + 2 + 3 = 15.","proposed_fix":"Comprueba el inventario y corrige el número o añade la entrada que falte.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-419ea06bd3f2-0018","severity":"major","category":"meaning","english_excerpt":null,"spanish_excerpt":"Para un lector de lenguajes formales, el reto exige dos capacidades: *contar* (comparar un total con 40) y *repetir con memoria* (llevar el total a la tarjeta siguiente). Una expresión regular pura no tiene ninguna.","problem":"La afirmación es demasiado amplia para el límite fijo descrito: un autómata finito puede recordar estados suficientes para distinguir hasta 40 y después de 40.","learner_impact":"El lector puede concluir erróneamente que cualquier comparación con un límite fijo exige una capacidad superior a los lenguajes regulares.","evidence":"Un autómata puede usar estados para los totales 0 a 40 y un estado adicional para los totales superiores; el rango relevante es finito.","proposed_fix":"Distingue el conteo acotado por una constante del conteo no acotado y explica qué capacidad adicional necesita cada entrada concreta.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/formal-languages-and-weird-machines.md","segment":"s-f9584beb2266-0015","severity":"major","category":"terminology","english_excerpt":null,"spanish_excerpt":"| Seguridad basada en teoría de lenguajes | La idea de que un lenguaje de entrada de datos más potente de lo que creían sus autores convierte leer la entrada en ejecutar un programa. |","problem":"La definición presenta un posible riesgo de los lenguajes de entrada como si fuera la disciplina de seguridad misma. Además, leer una entrada no necesariamente ejecuta un programa.","learner_impact":"El estudiante puede confundir una vulnerabilidad potencial con el enfoque defensivo de reconocer y restringir lenguajes de entrada.","evidence":"El segmento s-08b206cfbc85-0066 describe una defensa distinta: aceptar un lenguaje suficientemente débil y analizarlo antes de actuar.","proposed_fix":"Define el enfoque de seguridad y presenta por separado el riesgo de interpretar una entrada demasiado potente.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/reading-adversarial-programs.md","segment":"s-41c0b10db2f5-0066","severity":"major","category":"protected-token","english_excerpt":null,"spanish_excerpt":"| `XamlReader.Load` ejecuta métodos de `ObjectDataProviders` durante el análisis sintáctico | **aprovechado por accidente** | Un lenguaje de interfaz documentado, usado como intérprete. El README de XAML lo clasifica así. |","problem":"El nombre de tipo citado como código está pluralizado: `ObjectDataProviders` no coincide con `ObjectDataProvider`.","learner_impact":"El lector puede buscar o intentar usar un identificador incorrecto.","evidence":"El segmento s-1ef18b197bf9-0064 cita el identificador singular `ObjectDataProvider`.","proposed_fix":"Sustituye `ObjectDataProviders` por `ObjectDataProvider`.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/state-and-control-beyond-variables.md","segment":"s-36f47e17f045-0098","severity":"major","category":"clarity","english_excerpt":null,"spanish_excerpt":"4. **Evidencia.** Un revisor dice: \"El estado de bucle de Make es solo el conjunto de archivos `.tc-N.mk`\". Diseña una prueba que pueda fallar.","problem":"La respuesta propuesta comprueba que borrar un archivo cambia la ejecución, pero eso no demuestra que el conjunto de archivos sea todo el estado del bucle.","learner_impact":"El estudiante puede aceptar como prueba de suficiencia una prueba que solo muestra que los archivos influyen.","evidence":"Un mecanismo adicional de estado podría coexistir con esos archivos y producir el mismo resultado al borrarlos; la prueba descrita no lo descarta.","proposed_fix":"Incluye una prueba que compare ejecuciones con el mismo conjunto de archivos y distinto estado candidato, o acota la afirmación que la prueba puede respaldar.","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/study-guides/concepts/events-callbacks-and-reactive-control.md","segment":"s-035bc06951b0-0019","severity":"minor","category":"dnt-violation","english_excerpt":null,"spanish_excerpt":"La categoría de la tarjeta *n* es `(n - 1) % 4`, así que una quinta tarjeta vuelve a ser Meetings.","problem":"La categoría protegida aparece sin formato de código, a diferencia de la convención exigida para las cuatro categorías.","learner_impact":"La presentación dificulta distinguir el valor literal de la prosa.","evidence":"La convención del paquete exige escribir las categorías como código; el mismo archivo usa `Meetings` en s-78a7d749b03d-0018.","proposed_fix":"Escribe `Meetings` con formato de código.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo | Estado | Alcance |
|---|---|---|
| `concepts/events-callbacks-and-reactive-control.md` | Parcial | Revisadas las 10 unidades suministradas; no el archivo completo. |
| `concepts/formal-languages-and-weird-machines.md` | Parcial | Revisadas las 17 unidades suministradas; no el archivo completo. |
| `concepts/portability-abstraction-and-cost.md` | Parcial | Revisadas las 24 unidades suministradas; no el archivo completo. |
| `concepts/reading-adversarial-programs.md` | Parcial | Revisadas las 15 unidades suministradas; no el archivo completo. |
| `concepts/state-and-control-beyond-variables.md` | Parcial | Revisadas las 14 unidades suministradas; no el archivo completo. |
| `languages/apl.md` | Parcial | Revisadas las 9 unidades suministradas; no el archivo completo. |

## What I checked

- Leí las 89 unidades españolas suministradas, incluidas las respuestas de ejercicios, las advertencias y los rótulos de diagramas.
- Comparé las formulaciones disponibles del límite de 40, la quinta tarjeta y las categorías.
- Revisé las etiquetas de garantía, sus explicaciones y el recuento explícito de entradas.
- Busqué contradicciones internas entre explicaciones, ejercicios, valores protegidos y diagramas.
- Inventarié los tipos de unidades. No es posible comparar sus cantidades con el inglés ni con archivos completos.
- No se suministraron preguntas de comprensión separadas del texto del libro.

## Systemic patterns

- El límite de APL oscila entre «no pasa de 40» y una comparación que incluye 41: F001 y F002; véase también el diagrama s-3894643a82b3-0038.
- Las clases de garantía se confunden en una lista de objetivos y en una fila de POSIX: F004 y F005.
- Algunas afirmaciones técnicas son más amplias que la evidencia presentada: F008, F009 y F011.

## Top 10 risks

1. F001 — Comparación de APL que incluye 41.
2. F002 — Condición `Alive` que continúa con 41.
3. F003 — Categoría de salida alterada.
4. F004 — Clase de garantía omitida.
5. F005 — Garantía POSIX mal clasificada.
6. F006 — Afirmación de seguridad sin alcance limitado.
7. F007 — Recuento de entradas inconsistente.
8. F008 — Afirmación incorrecta sobre conteo regular acotado.
9. F009 — Definición engañosa de seguridad basada en teoría de lenguajes.
10. F010 — Identificador de XAML incorrecto.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `concepts/events-callbacks-and-reactive-control.md` | FAIL | Categoría protegida alterada. |
| `concepts/formal-languages-and-weird-machines.md` | FAIL | Clase de garantía omitida y explicaciones técnicas engañosas. |
| `concepts/portability-abstraction-and-cost.md` | FAIL | Garantía POSIX mal clasificada y recuento inconsistente. |
| `concepts/reading-adversarial-programs.md` | FAIL | Afirmación de ausencia de riesgo e identificador incorrecto. |
| `concepts/state-and-control-beyond-variables.md` | PASS-WITH-FIXES | La prueba propuesta no respalda toda la afirmación. |
| `languages/apl.md` | FAIL | Dos comparaciones descritas incluyen incorrectamente el límite 41. |

## What I could not verify

- No se proporcionaron el inglés, los archivos completos, el glosario ni los datos de edición; no pude evaluar fidelidad, cobertura estructural comparada, acrónimo ni límite de palabras.
- No se proporcionó el código APL: no pude determinar si F001 y F002 citan mal el código o si el código tiene el defecto.
- No pude comprobar los destinos de enlaces, trazas de programas ni el contenido real de los archivos.
- Los diagramas solo se suministraron como fragmentos de texto visible; no pude revisar su sintaxis ni sus conexiones.

## Confidence

**Media.** Las contradicciones aritméticas, los valores literales y los recuentos pueden comprobarse en el paquete; la ausencia de inglés y código limita la atribución de algunas causas y la revisión de fidelidad.
