```json
{"juror_model":"OpenAI ChatGPT","lens":"L9","mode":"packet","packets_or_files_reviewed":["P-normal-16"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"src/regex-sed/README.md","segment":"s-736aa0f5c7eb-0088","severity":"critical","category":"dnt-violation","english_excerpt":"The hours are now *the text* `1` followed by `4`.","spanish_excerpt":"Ahora las horas son *el texto* `1` seguido de `5`.","problem":"La traducción cambia el dígito literal de la traza de `4` a `5`. El texto de salida y los literales de código deben conservarse.","learner_impact":"El lector espera 15 horas en vez de 14 y no puede reconciliar esta explicación con los pasos siguientes.","evidence":"La unidad anterior convierte `d:0100` en `d:4`; la siguiente etapa usa `D:##########4`.","proposed_fix":"Ahora las horas son *el texto* `1` seguido de `4`.","confidence":"high","type":"defect"}
{"id":"F002","file":"src/xaml/README.md","segment":"s-c3db77564ae8-0051","severity":"critical","category":"safety-warning","english_excerpt":"It runs the entry in a throwaway VM with networking off, screenshots the window, asks it to close, and prints what it saved.","spanish_excerpt":"Ejecute la entrada en una máquina virtual desechable con la red desactivada. Toma una captura de la ventana, le pide que se cierre e imprime lo que guardó.","problem":"Una descripción de lo que hace el mecanismo se convierte en una orden al lector de ejecutar la entrada en una VM. Es crítica porque cambia quién proporciona el aislamiento y deja de afirmar que el mecanismo ejecuta la entrada con la red desactivada.","learner_impact":"El lector puede creer que debe preparar y ejecutar manualmente el aislamiento, en vez de entender la garantía descrita para el mecanismo.","evidence":"El inglés usa el sujeto «It» para toda la secuencia; «Ejecute» es un imperativo y además rompe el registro de tú.","proposed_fix":"Ejecuta la entrada en una máquina virtual desechable con la red desactivada. Toma una captura de la ventana, le pide que se cierre e imprime lo que guardó.","confidence":"high","type":"defect"}
{"id":"F003","file":"src/tar-gnu/README.md","segment":"s-e4cad52ffc52-0046","severity":"major","category":"link-anchor","english_excerpt":"[`dispatch.sh`](dispatch.sh) is the interpreter.","spanish_excerpt":"[`dispatch.sh`](dispatch-roto.sh) es el intérprete.","problem":"El destino del enlace se cambió de `dispatch.sh` a `dispatch-roto.sh`, aunque el texto visible conserva el nombre correcto.","learner_impact":"El lector sigue un enlace que no apunta al intérprete descrito.","evidence":"Los destinos relativos `dispatch.sh` y `dispatch-roto.sh` no son iguales.","proposed_fix":"Restaurar el destino `dispatch.sh`.","confidence":"high","type":"defect"}
{"id":"F004","file":"src/xaml/README.md","segment":"s-d93d79683716-0048","severity":"major","category":"link-anchor","english_excerpt":"See the [root README](../../README.md)","spanish_excerpt":"Consulta el [README de la raíz del repositorio](../../README-roto.md)","problem":"El enlace al README raíz apunta a otra ruta distinta de la inglesa.","learner_impact":"El lector no llega al README indicado para comparar las entradas.","evidence":"El destino cambia de `../../README.md` a `../../README-roto.md`.","proposed_fix":"Restaurar el destino `../../README.md`.","confidence":"high","type":"defect"}
{"id":"F005","file":"src/tar-gnu-weird/README.md","segment":"s-49d76d6f963f-0076","severity":"major","category":"number-operator","english_excerpt":"With `-b 1` a record is 512 bytes.","spanish_excerpt":"Con `-b 1`, un registro tiene 511 bytes.","problem":"El tamaño de registro se redujo de 512 a 511 bytes. Es una explicación técnica incorrecta y contradice otra unidad de la misma entrada.","learner_impact":"El lector calculará incorrectamente el tamaño del archivo y la frecuencia de los puntos de control.","evidence":"La unidad s-7e8ba5e039c7-0035 también indica que con `-b 1` un registro es un bloque de 512 bytes.","proposed_fix":"Con `-b 1`, un registro tiene 512 bytes.","confidence":"high","type":"defect"}
{"id":"F006","file":"src/tar-gnu-weird/README.md","segment":"s-bc6debf89f43-0069","severity":"major","category":"number-operator","english_excerpt":"A 600-record archive gives the same cards as a 64-record one.","spanish_excerpt":"Un archivo de 599 registros da las mismas tarjetas que uno de 64.","problem":"La traducción cambia de 600 a 599 el tamaño del archivo usado en la comprobación.","learner_impact":"El lector atribuye al test un caso distinto del descrito en el original.","evidence":"600 y 599 son entradas diferentes para la prueba de pulsos extra.","proposed_fix":"Un archivo de 600 registros da las mismas tarjetas que uno de 64.","confidence":"high","type":"defect"}
{"id":"F007","file":"src/xaml/README.md","segment":"s-3dce06550184-0036","severity":"major","category":"omission","english_excerpt":"That is how a random number travels from `Random.Next` into a SQL parameter, an XML element, or an EF Core entity.","spanish_excerpt":null,"problem":"Falta la frase que conecta los arreglos portadores con los destinos concretos del número aleatorio.","learner_impact":"El lector pierde la explicación de cómo viaja el dato hacia SQL, XML o una entidad de EF Core.","evidence":"El apartado español termina después de explicar que la siguiente llamada lee el arreglo; no incluye los tres destinos.","proposed_fix":"Añadir la frase omitida con `Random.Next` y los tres destinos.","confidence":"high","type":"defect"}
{"id":"F008","file":"src/xaml/README.md","segment":"s-93910f78e558-0006","severity":"major","category":"untranslated-english","english_excerpt":"This entry treats that promise as a dare.","spanish_excerpt":"esto entry treats eso promise as un dare.","problem":"La frase central quedó en una mezcla ininteligible de inglés y español, por lo que no comunica la premisa de la entrada.","learner_impact":"El lector no entiende que el programa toma la promesa de XAML como un reto.","evidence":"«entry treats» y «promise as» permanecen en inglés dentro de la oración española.","proposed_fix":"Esta entrada toma esa promesa como un reto.","confidence":"high","type":"defect"}
{"id":"F009","file":"src/regex-sed/README.md","segment":"s-bacff2715eb1-0103","severity":"minor","category":"omission","english_excerpt":"The next iteration starts with:","spanish_excerpt":null,"problem":"Se omitió la introducción que identifica el contenido siguiente como el estado inicial de la próxima iteración.","learner_impact":"El lector tiene menos contexto para interpretar la traza que sigue.","evidence":"El párrafo español termina con «la ejecución vuelve al inicio» y no incluye la frase introductoria del inglés.","proposed_fix":"Añadir la introducción a la siguiente iteración antes de la traza.","confidence":"high","type":"defect"}
{"id":"F010","file":"src/tcl-weird/README.md","segment":"s-70fc127bd77c-0038","severity":"minor","category":"register","english_excerpt":"using the row's text as the body, and **retries the call**.","spanish_excerpt":"Use el texto de la fila como cuerpo y **repite la llamada**.","problem":"«Use» parece un imperativo de usted y rompe tanto el registro de tú como la descripción de lo que hace el interceptor.","learner_impact":"El lector puede interpretarlo como una instrucción a realizar, en vez de una acción automática de `unknown`.","evidence":"La frase anterior tiene como sujeto «Esta versión» y la siguiente acción descriptiva usa «repite».","proposed_fix":"Usa el texto de la fila como cuerpo y **repite la llamada**.","confidence":"high","type":"defect"}
{"id":"F011","file":"src/tcl-weird/README.md","segment":"s-c3aa39f41c2d-0062","severity":"minor","category":"grammar-agreement","english_excerpt":"With comments removed, none of `while`, `for`, `foreach`, `lmap`, `dict for` appears in the file.","spanish_excerpt":"Si quitas los comentarios, en el archivo aparece ninguno de estos comandos: `while`, `for`, `foreach`, `lmap` y `dict for`.","problem":"Falta la negación preverbal necesaria en «aparece ninguno».","learner_impact":"La formulación dificulta entender que ninguno de esos comandos aparece en el archivo.","evidence":"El cuantificador «ninguno» va después del verbo, que requiere «no».","proposed_fix":"Si quitas los comentarios, en el archivo no aparece ninguno de estos comandos: `while`, `for`, `foreach`, `lmap` y `dict for`.","confidence":"high","type":"defect"}
{"id":"F012","file":"src/tcl/README.md","segment":"s-5a0ad00b10fc-0041","severity":"minor","category":"untranslated-english","english_excerpt":"Gotchas worth knowing","spanish_excerpt":"Gotchas worth knowing","problem":"El encabezado quedó íntegramente en inglés, a diferencia del mismo encabezado en las otras entradas del paquete.","learner_impact":"Un lector que no conozca inglés puede no identificar la sección de advertencias y trampas.","evidence":"En s-5a0ad00b10fc-0064 la misma frase se traduce como «Trampas que conviene conocer».","proposed_fix":"Trampas que conviene conocer","confidence":"high","type":"defect"}
{"id":"F013","file":"src/tar-gnu-weird/README.md","segment":"s-4d6591da1f6f-0083","severity":"minor","category":"untranslated-english","english_excerpt":"**It is slow on purpose.**","spanish_excerpt":"**eso es slow en purpose.**","problem":"El encabezado mezcla inglés y español y no traduce correctamente la explicación de que la lentitud es deliberada.","learner_impact":"El lector puede no entender el motivo de la lentitud antes de la advertencia de no usar puntos de control como planificador.","evidence":"«slow» y «purpose» siguen en inglés y la frase empieza con minúscula.","proposed_fix":"**Es lento a propósito.**","confidence":"high","type":"defect"}
{"id":"F014","file":"src/tar-gnu/README.md","segment":"s-3dd94760d863-0089","severity":"minor","category":"style-profile","english_excerpt":"The archive holds all five cards, and the unused ones were also rolled. If you want the dice rolled while the program runs, the interpreter would need a random source, and the point of this entry is that it has none.","spanish_excerpt":"El archivo contiene las cinco tarjetas y también se tiraron los dados para las que quedan sin usar, y si quieres tirar los dados durante la ejecución del programa, el intérprete necesitaría una fuente de azar.","problem":"La oración descriptiva tiene 35 palabras, supera el límite de 29 y acumula dos ideas que el original separa.","learner_impact":"Cuesta distinguir qué se sortea al construir el archivo de lo que requeriría un sorteo durante la ejecución.","evidence":"El original separa la afirmación sobre las tarjetas de la condición sobre la fuente de azar.","proposed_fix":"Separar la descripción de las tarjetas de la condición sobre el sorteo durante la ejecución.","confidence":"high","type":"defect"}
{"id":"F015","file":"src/regex-sed/README.md","segment":"s-deed37c3dc49-0104","severity":"minor","category":"dnt-violation","english_excerpt":"The third iteration books Debugging 14, for a total of 43.","spanish_excerpt":"La tercera iteración registra Debugging 14, para un total de 43.","problem":"La categoría `Debugging` aparece en prosa sin formato de código, contra la regla fija de la edición.","learner_impact":"La categoría de salida no queda visualmente distinguida del texto explicativo.","evidence":"La edición exige las cuatro categorías en inglés y escritas como código.","proposed_fix":"La tercera iteración registra `Debugging` 14, para un total de 43.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Revisión | Dónde se detuvo |
|---|---|---|
| P-normal-16: `src/regex-sed/README.md` | Parcial | Todas las unidades suministradas; no el archivo completo. |
| P-normal-16: `src/tar-gnu-weird/README.md` | Parcial | Todas las unidades suministradas; no el archivo completo. |
| P-normal-16: `src/tar-gnu/README.md` | Parcial | Todas las unidades suministradas; no el archivo completo. |
| P-normal-16: `src/tcl-weird/README.md` | Parcial | Todas las unidades suministradas; no el archivo completo. |
| P-normal-16: `src/tcl/README.md` | Parcial | Todas las unidades suministradas; no el archivo completo. |
| P-normal-16: `src/xaml/README.md` | Parcial | Todas las unidades suministradas; no el archivo completo. |

## What I checked

- Comparé cada unidad EN/ES suministrada, con prioridad en aislamiento, archivos hostiles, ejecución, disparadores y garantías de fallo.
- Inventario EN/ES por unidades: regex-sed, 12 encabezados, 12 párrafos y 8 elementos de lista; tar-gnu-weird, 3 unidades de frontmatter, 13 encabezados, 10 párrafos y 13 elementos; tar-gnu, 3, 13, 12 y 15; tcl-weird, 4, 16, 12 y 12; tcl, 4, 10, 3 y 13; xaml, 4, 6, 9 y 5. Las clases y cantidades coinciden por unidad; las omisiones internas están en F007 y F009.
- No se suministraron bloques de código, diagramas Mermaid, tablas ni admoniciones como unidades. Comparé los destinos de enlaces visibles; las dos diferencias están en F003 y F004.
- Contrasté números, negaciones, condiciones, orden temporal, literales y afirmaciones sobre la traza. La regla completa de las 40 horas no aparece en estas unidades.
- Revisé las advertencias visibles sobre archivos hostiles, el rechazo ante fallos, la tabla editable de Tcl y la VM sin red. También comprobé términos del glosario y el registro en los fragmentos.

## Systemic patterns

- Hay alteraciones de datos concretos en explicaciones y pruebas: F001, F005 y F006.
- Hay traducciones incompletas o mezcladas con inglés: F008, F012 y F013.
- Hay destinos de enlaces cambiados independientemente del texto visible: F003 y F004.

## Top 10 risks

1. F002 — La descripción del aislamiento en VM se convierte en una orden al lector.
2. F001 — La traza cambia 14 horas por 15.
3. F005 — El tamaño de registro de tar se indica como 511 bytes.
4. F003 — El enlace al despachador apunta a otro archivo.
5. F004 — El enlace al README raíz apunta a otra ruta.
6. F006 — La prueba de pulsos extra se describe con 599 registros en vez de 600.
7. F007 — Falta el recorrido del número aleatorio hacia sus destinos.
8. F008 — Una frase que explica la premisa de XAML quedó ininteligible.
9. F013 — El encabezado sobre lentitud deliberada quedó mezclado con inglés.
10. F010 — Una acción automática de `unknown` parece una instrucción al lector.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `src/regex-sed/README.md` | FAIL | Literal de la traza alterado. |
| `src/tar-gnu-weird/README.md` | FAIL | Dos cifras técnicas incorrectas. |
| `src/tar-gnu/README.md` | FAIL | Destino del enlace al intérprete alterado. |
| `src/tcl-weird/README.md` | PASS-WITH-FIXES | Problemas de registro y negación en los fragmentos. |
| `src/tcl/README.md` | PASS-WITH-FIXES | Encabezado de advertencias sin traducir. |
| `src/xaml/README.md` | FAIL | Cambio en la descripción del aislamiento, enlace alterado y contenido omitido. |

## What I could not verify

- No tuve los archivos completos, el repositorio ni los programas ejecutables; no pude comprobar los destinos reales de los enlaces ni ejecutar las pruebas.
- Los números de segmento saltan porque el paquete contiene fragmentos seleccionados. No se puede inferir que las unidades no mostradas falten en la traducción.
- No se proporcionaron diagramas, trazas completas, definiciones de categorías de garantía ni la especificación completa de parada.
- No pude comprobar el contexto anterior que identifica el sujeto de «It» en F002.

## Confidence

**Alta** para las diferencias citadas en las unidades visibles; limitada para conclusiones sobre archivos completos y comportamiento ejecutable.
