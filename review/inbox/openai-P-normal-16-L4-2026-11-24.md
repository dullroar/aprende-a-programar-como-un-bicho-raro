```json
{"juror_model":"OpenAI o3","lens":"L4","mode":"packet","packets_or_files_reviewed":["P-normal-16"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"src/regex-sed/README.md","segment":"s-736aa0f5c7eb-0088","severity":"critical","category":"protected-token","english_excerpt":"The hours are now *the text* `1` followed by `4`.","spanish_excerpt":"Ahora las horas son *el texto* `1` seguido de `5`.","problem":"Se cambió el dígito protegido `4` por `5`, alterando el resultado descrito.","learner_impact":"El lector espera 15 horas en una traza que produce 14.","evidence":"El paso anterior convierte `d:0100` en `d:4`; el siguiente utiliza 14 marcas.","proposed_fix":"Ahora las horas son *el texto* `1` seguido de `4`.","confidence":"high","type":"defect"}
{"id":"F002","file":"src/tar-gnu-weird/README.md","segment":"s-49d76d6f963f-0076","severity":"major","category":"number-operator","english_excerpt":"With `-b 1` a record is 512 bytes.","spanish_excerpt":"Con `-b 1`, un registro tiene 511 bytes.","problem":"El tamaño del registro cambió de 512 a 511 bytes.","learner_impact":"El lector calcula incorrectamente el tamaño del archivo y la frecuencia de los puntos de control.","evidence":"La unidad s-7e8ba5e039c7-0035 también indica 512 bytes por registro con `-b 1`.","proposed_fix":"Con `-b 1`, un registro tiene 512 bytes.","confidence":"high","type":"defect"}
{"id":"F003","file":"src/tar-gnu-weird/README.md","segment":"s-bc6debf89f43-0069","severity":"major","category":"number-operator","english_excerpt":"A 600-record archive gives the same cards as a 64-record one.","spanish_excerpt":"Un archivo de 599 registros da las mismas tarjetas que uno de 64.","problem":"La traducción cambia el tamaño del archivo usado en la comprobación de 600 a 599 registros.","learner_impact":"El lector entiende mal qué caso comprueba `check.sh`.","evidence":"El elemento inglés especifica 600 registros; el español especifica 599.","proposed_fix":"Un archivo de 600 registros da las mismas tarjetas que uno de 64.","confidence":"high","type":"defect"}
{"id":"F004","file":"src/tar-gnu/README.md","segment":"s-e4cad52ffc52-0046","severity":"major","category":"link-anchor","english_excerpt":"[`dispatch.sh`](dispatch.sh) is the interpreter.","spanish_excerpt":"[`dispatch.sh`](dispatch-roto.sh) es el intérprete.","problem":"El destino del enlace cambia de `dispatch.sh` a `dispatch-roto.sh`.","learner_impact":"El lector no llega al intérprete anunciado y puede encontrar un enlace roto.","evidence":"El texto visible y el destino inglés nombran `dispatch.sh`, pero el destino español es distinto.","proposed_fix":"Cambia el destino del enlace a `dispatch.sh`.","confidence":"high","type":"defect"}
{"id":"F005","file":"src/xaml/README.md","segment":"s-d93d79683716-0048","severity":"major","category":"link-anchor","english_excerpt":"[root README](../../README.md)","spanish_excerpt":"[README de la raíz del repositorio](../../README-roto.md)","problem":"El destino del enlace al README raíz se cambió a otro archivo.","learner_impact":"El lector no llega a la comparación anunciada y puede encontrar un enlace roto.","evidence":"El destino inglés es `../../README.md`; el español añade `-roto`.","proposed_fix":"Cambia el destino a `../../README.md`.","confidence":"high","type":"defect"}
{"id":"F006","file":"src/xaml/README.md","segment":"s-3dce06550184-0036","severity":"major","category":"omission","english_excerpt":"That is how a random number travels from `Random.Next` into a SQL parameter, an XML element, or an EF Core entity.","spanish_excerpt":"La siguiente llamada lee el arreglo.","problem":"Falta toda la oración que explica el recorrido del número aleatorio desde su origen hasta tres destinos.","learner_impact":"El lector pierde un ejemplo concreto de cómo los arreglos transportan datos entre llamadas.","evidence":"La unidad española termina después de decir que la siguiente llamada lee el arreglo; no menciona `Random.Next` ni los destinos.","proposed_fix":"Añade la oración omitida, conservando los identificadores y los tres destinos.","confidence":"high","type":"defect"}
{"id":"F007","file":"src/regex-sed/README.md","segment":"s-bacff2715eb1-0103","severity":"major","category":"omission","english_excerpt":"The next iteration starts with:","spanish_excerpt":"Se borran los campos auxiliares de cada entrada y la ejecución vuelve al inicio.","problem":"Se omite la frase que identifica el estado mostrado a continuación como inicio de la siguiente iteración.","learner_impact":"El lector puede no saber a qué momento de la traza corresponde el estado siguiente.","evidence":"La unidad española termina con la vuelta al inicio y no introduce la siguiente iteración.","proposed_fix":"Añade: \"La siguiente iteración empieza con:\"","confidence":"high","type":"defect"}
{"id":"F008","file":"src/xaml/README.md","segment":"s-93910f78e558-0006","severity":"major","category":"untranslated-english","english_excerpt":"This entry treats that promise as a dare.","spanish_excerpt":"esto entry treats eso promise as un dare.","problem":"La oración quedó mezclada entre inglés y español y no comunica claramente la idea original.","learner_impact":"El lector puede no entender que la entrada toma la promesa como un reto.","evidence":"La oración conserva palabras inglesas como `entry`, `treats`, `promise` y `dare`.","proposed_fix":"Esta entrada toma esa promesa como un reto.","confidence":"high","type":"defect"}
{"id":"F009","file":"src/tar-gnu-weird/README.md","segment":"s-4d6591da1f6f-0083","severity":"major","category":"untranslated-english","english_excerpt":"**It is slow on purpose.**","spanish_excerpt":"**eso es slow en purpose.**","problem":"El encabezado quedó mezclado entre inglés y español, en lugar de explicar que la lentitud es deliberada.","learner_impact":"El lector puede no comprender la advertencia sobre el rendimiento del ejemplo.","evidence":"Las palabras `slow` y `purpose` permanecen en una oración española defectuosa.","proposed_fix":"**Es lento a propósito.**","confidence":"high","type":"defect"}
{"id":"F010","file":"src/xaml/README.md","segment":"s-c3db77564ae8-0051","severity":"major","category":"meaning","english_excerpt":"It runs the entry in a throwaway VM with networking off, screenshots the window, asks it to close, and prints what it saved.","spanish_excerpt":"Ejecute la entrada en una máquina virtual desechable con la red desactivada.","problem":"Una descripción de lo que hace una herramienta se convirtió en una instrucción al lector, además en registro de usted.","learner_impact":"El lector puede creer que debe ejecutar manualmente la entrada en la máquina virtual, en vez de que la herramienta lo haga.","evidence":"El inglés tiene como sujeto `It`; la oración española comienza con el imperativo `Ejecute`.","proposed_fix":"Ejecuta la entrada en una máquina virtual desechable con la red desactivada.","confidence":"high","type":"defect"}
{"id":"F011","file":"src/tcl-weird/README.md","segment":"s-70fc127bd77c-0038","severity":"minor","category":"register","english_excerpt":"using the row's text as the body, and **retries the call**.","spanish_excerpt":"Use el texto de la fila como cuerpo y **repite la llamada**.","problem":"`Use` introduce una forma de usted o de subjuntivo donde se describe lo que hace el reemplazo de `unknown`; además no concuerda con `repite`.","learner_impact":"El lector puede interpretar erróneamente que debe realizar una instrucción manual.","evidence":"La oración anterior describe al mismo reemplazo: busca el nombre y crea el procedimiento.","proposed_fix":"Usa el texto de la fila como cuerpo y **repite la llamada**.","confidence":"high","type":"defect"}
{"id":"F012","file":"src/tcl-weird/README.md","segment":"s-c3aa39f41c2d-0062","severity":"minor","category":"grammar-agreement","english_excerpt":"With comments removed, none of `while`, `for`, `foreach`, `lmap`, `dict for` appears in the file.","spanish_excerpt":"Si quitas los comentarios, en el archivo aparece ninguno de estos comandos: `while`, `for`, `foreach`, `lmap` y `dict for`.","problem":"La negación posverbal `ninguno` necesita `no` antes del verbo.","learner_impact":"La formulación dificulta entender que ninguno de los comandos aparece.","evidence":"La oración dice `aparece ninguno` en vez de `no aparece ninguno`.","proposed_fix":"Si quitas los comentarios, en el archivo no aparece ninguno de estos comandos: `while`, `for`, `foreach`, `lmap` y `dict for`.","confidence":"high","type":"defect"}
{"id":"F013","file":"src/tcl-weird/README.md","segment":"s-eb0f1d2ec2e7-0065","severity":"minor","category":"style-profile","english_excerpt":"The hours appear twice in the new row (as the hours and inside the running total). Called twice, a random function would give two different values and the running total would stop adding up.","spanish_excerpt":"Las horas aparecen dos veces en la fila nueva (como horas y dentro del total acumulado), y si se llamara dos veces a una función aleatoria, daría dos valores distintos y el total acumulado dejaría de cuadrar.","problem":"La oración descriptiva supera el límite de 29 palabras y acumula la observación y su consecuencia en una sola frase.","learner_impact":"Cuesta distinguir la duplicación del valor del riesgo de llamar dos veces a la función.","evidence":"La oración tiene 37 palabras y corresponde a dos oraciones inglesas.","proposed_fix":"Las horas aparecen dos veces en la fila nueva: como horas y dentro del total acumulado. Si se llamara dos veces a una función aleatoria, podría dar valores distintos y el total dejaría de cuadrar.","confidence":"high","type":"defect"}
{"id":"F014","file":"src/tar-gnu/README.md","segment":"s-3dd94760d863-0089","severity":"minor","category":"style-profile","english_excerpt":"The archive holds all five cards, and the unused ones were also rolled. If you want the dice rolled while the program runs, the interpreter would need a random source, and the point of this entry is that it has none.","spanish_excerpt":"El archivo contiene las cinco tarjetas y también se tiraron los dados para las que quedan sin usar, y si quieres tirar los dados durante la ejecución del programa, el intérprete necesitaría una fuente de azar.","problem":"La oración supera el límite de 29 palabras y une la preparación de las tarjetas con una condición hipotética distinta.","learner_impact":"Es más difícil separar lo que ya ocurre de lo que requeriría otro diseño.","evidence":"La oración tiene más de 29 palabras; el inglés separa esas ideas en dos oraciones.","proposed_fix":"Separa la información sobre las tarjetas de la condición sobre los sorteos durante la ejecución.","confidence":"high","type":"defect"}
{"id":"F015","file":"src/tcl/README.md","segment":"s-5a0ad00b10fc-0041","severity":"minor","category":"untranslated-english","english_excerpt":"Gotchas worth knowing","spanish_excerpt":"Gotchas worth knowing","problem":"El encabezado descriptivo quedó en inglés.","learner_impact":"El lector puede no identificar la sección de advertencias.","evidence":"El mismo encabezado se traduce como `Trampas que conviene conocer` en las otras entradas del paquete.","proposed_fix":"Trampas que conviene conocer","confidence":"high","type":"defect"}
{"id":"F016","file":"src/regex-sed/README.md","segment":"s-deed37c3dc49-0104","severity":"minor","category":"dnt-violation","english_excerpt":"The third iteration books Debugging 14, for a total of 43.","spanish_excerpt":"La tercera iteración registra Debugging 14, para un total de 43.","problem":"La categoría de salida `Debugging` aparece sin formato de código, contrario a la regla de la edición.","learner_impact":"El lector puede confundir una categoría literal de salida con prosa traducible.","evidence":"Las instrucciones de edición exigen que las cuatro categorías aparezcan como código.","proposed_fix":"La tercera iteración registra `Debugging` 14, para un total de 43.","confidence":"high","type":"defect"}
```

## Coverage

Las cifras son unidades visibles del paquete, no recuentos de los archivos completos. En cada unidad hay un texto EN y uno ES de la misma clase.

| Archivo o paquete | Estado | Alcance |
|---|---|---|
| `src/regex-sed/README.md` | Parcial | 12 encabezados, 12 párrafos y 8 elementos de lista por idioma; solo los segmentos suministrados. |
| `src/tar-gnu-weird/README.md` | Parcial | 4 unidades de frontmatter, 13 encabezados, 10 párrafos y 13 elementos de lista por idioma; solo los segmentos suministrados. |
| `src/tar-gnu/README.md` | Parcial | 3 unidades de frontmatter, 13 encabezados, 12 párrafos y 15 elementos de lista por idioma; solo los segmentos suministrados. |
| `src/tcl-weird/README.md` | Parcial | 4 unidades de frontmatter, 15 encabezados, 12 párrafos y 12 elementos de lista por idioma; solo los segmentos suministrados. |
| `src/tcl/README.md` | Parcial | 4 unidades de frontmatter, 10 encabezados, 3 párrafos y 13 elementos de lista por idioma; solo los segmentos suministrados. |
| `src/xaml/README.md` | Parcial | 4 unidades de frontmatter, 6 encabezados, 9 párrafos y 5 elementos de lista por idioma; solo los segmentos suministrados. |

## What I checked

- Comparé los pares EN/ES visibles por tipo de unidad y busqué contenido omitido dentro de cada par.
- Revisé números, negaciones, condiciones, orden de eventos y la traza de 14 y 43 horas.
- Comparé los destinos de los enlaces visibles; encontré dos cambios en F004 y F005.
- Revisé terminología, registro, oraciones largas, claridad y conservación de identificadores y categorías.
- Revisé las advertencias visibles sobre archivos hostiles, ejecución de datos y aislamiento.
- Comparé la voz y los encabezados lúdicos visibles, y busqué inconsistencias entre los archivos suministrados.

## Systemic patterns

- Hay residuos de inglés en prosa española en `src/xaml/README.md:20`, `src/tar-gnu-weird/README.md:172` y `src/tcl/README.md:107` (F008, F009, F015).
- Hay cifras alteradas en explicaciones o pruebas en `src/regex-sed/README.md:277`, `src/tar-gnu-weird/README.md:156` y `:165` (F001–F003).
- Dos enlaces cambian de destino: `src/tar-gnu/README.md:125` y `src/xaml/README.md:98` (F004–F005).

## Top 10 risks

1. F001 — La traza cambia 14 por 15.
2. F002 — El tamaño de registro se indica como 511 bytes.
3. F003 — Se cambia el tamaño del archivo usado en una comprobación.
4. F004 — El enlace al intérprete apunta a otro destino.
5. F005 — El enlace al README raíz apunta a otro destino.
6. F006 — Falta la explicación del recorrido del número aleatorio.
7. F007 — Falta la introducción al estado de la siguiente iteración.
8. F008 — Una oración sobre el propósito de XAML quedó incomprensible.
9. F009 — La advertencia sobre lentitud deliberada quedó parcialmente en inglés.
10. F010 — Una descripción de ejecución aislada se transforma en instrucción.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `src/regex-sed/README.md` | FAIL | La traza altera un dígito y omite una transición. |
| `src/tar-gnu-weird/README.md` | FAIL | Dos cifras técnicas cambian y hay prosa sin traducir. |
| `src/tar-gnu/README.md` | FAIL | El enlace al intérprete cambia de destino. |
| `src/tcl-weird/README.md` | PASS-WITH-FIXES | Hay problemas de registro, negación y longitud. |
| `src/tcl/README.md` | PASS-WITH-FIXES | Un encabezado quedó en inglés. |
| `src/xaml/README.md` | FAIL | Hay una omisión técnica, un enlace alterado y prosa defectuosa. |

## What I could not verify

- El paquete contiene fragmentos seleccionados, no los archivos completos: no permite comprobar la estructura global ni detectar secciones no incluidas.
- No se suministran bloques de código, diagramas Mermaid, tablas ni admoniciones completos para compararlos.
- No pude ejecutar los programas o pruebas ni confirmar físicamente los destinos de los enlaces.
- No se proporcionan las secciones del currículo, las definiciones de garantías ni la especificación completa de tarjetas; no pude verificar su consistencia global.

## Confidence

**Alta** para los hallazgos citados en los pares visibles; **limitada** para el estado de los archivos completos y el comportamiento ejecutable.
