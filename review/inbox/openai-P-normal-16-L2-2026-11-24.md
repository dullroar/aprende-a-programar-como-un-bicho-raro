```json
{"juror_model":"OpenAI o3","lens":"L2","mode":"packet","packets_or_files_reviewed":["P-normal-16"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"src/regex-sed/README.md","segment":"s-736aa0f5c7eb-0088","severity":"critical","category":"protected-token","english_excerpt":"The hours are now *the text* `1` followed by `4`.","spanish_excerpt":"Ahora las horas son *el texto* `1` seguido de `5`.","problem":"La traducción cambia un literal protegido y el resultado de la traza: 14 pasa a 15.","learner_impact":"El lector esperará horas distintas de las que produce la conversión descrita.","evidence":"La unidad anterior convierte `d:0100` en `d:4`; el segundo dígito es `4`, no `5`.","proposed_fix":"Ahora las horas son *el texto* `1` seguido de `4`.","confidence":"high","type":"defect"}
{"id":"F002","file":"src/regex-sed/README.md","segment":"s-bacff2715eb1-0103","severity":"major","category":"omission","english_excerpt":"The next iteration starts with:","spanish_excerpt":"`g` recupera el estado guardado del espacio de retención. Se borran los campos auxiliares de cada entrada y la ejecución vuelve al inicio.","problem":"Falta la frase que introduce el estado con el que empieza la siguiente iteración.","learner_impact":"El lector pierde la conexión entre la explicación y el estado o ejemplo que la sigue en el original.","evidence":"La frase final del párrafo inglés no tiene correspondencia en el español.","proposed_fix":"Añade: La siguiente iteración empieza con:","confidence":"high","type":"defect"}
{"id":"F003","file":"src/xaml/README.md","segment":"s-3dce06550184-0036","severity":"major","category":"omission","english_excerpt":"That is how a random number travels from `Random.Next` into a SQL parameter, an XML element, or an EF Core entity.","spanish_excerpt":"La siguiente llamada lee el arreglo.","problem":"Se omite toda la frase que explica las tres aplicaciones concretas de los arreglos portadores.","learner_impact":"El lector no ve cómo viaja el número aleatorio hacia SQL, XML o EF Core.","evidence":"Tras la frase sobre la segunda llamada, la unidad española termina; la inglesa continúa con esos tres destinos.","proposed_fix":"Restituye la frase sobre el recorrido desde `Random.Next` hasta los tres destinos.","confidence":"high","type":"defect"}
{"id":"F004","file":"src/tar-gnu-weird/README.md","segment":"s-49d76d6f963f-0076","severity":"major","category":"number-operator","english_excerpt":"With `-b 1` a record is 512 bytes.","spanish_excerpt":"Con `-b 1`, un registro tiene 511 bytes.","problem":"La traducción atribuye 511 bytes a un registro que tiene 512.","learner_impact":"El lector calculará mal el tamaño de los registros y los pulsos del reloj.","evidence":"La unidad s-7e8ba5e039c7-0035 también establece 512 bytes para `-b 1`.","proposed_fix":"Con `-b 1`, un registro tiene 512 bytes.","confidence":"high","type":"defect"}
{"id":"F005","file":"src/tar-gnu-weird/README.md","segment":"s-bc6debf89f43-0069","severity":"major","category":"number-operator","english_excerpt":"A 600-record archive gives the same cards as a 64-record one.","spanish_excerpt":"Un archivo de 599 registros da las mismas tarjetas que uno de 64.","problem":"La traducción cambia el tamaño del archivo usado en la comprobación de 600 a 599 registros.","learner_impact":"El lector identificará incorrectamente el caso que verifica `check.sh`.","evidence":"El original especifica 600; el español especifica 599.","proposed_fix":"Un archivo de 600 registros da las mismas tarjetas que uno de 64.","confidence":"high","type":"defect"}
{"id":"F006","file":"src/tar-gnu/README.md","segment":"s-e4cad52ffc52-0046","severity":"major","category":"link-anchor","english_excerpt":"[`dispatch.sh`](dispatch.sh)","spanish_excerpt":"[`dispatch.sh`](dispatch-roto.sh)","problem":"El destino del enlace cambia respecto del original y ya no coincide con el archivo mostrado.","learner_impact":"El lector puede abrir una ruta inexistente o equivocada en lugar del intérprete.","evidence":"El destino inglés es `dispatch.sh`; el español es `dispatch-roto.sh`.","proposed_fix":"Restaura el destino `dispatch.sh`.","confidence":"high","type":"defect"}
{"id":"F007","file":"src/xaml/README.md","segment":"s-d93d79683716-0048","severity":"major","category":"link-anchor","english_excerpt":"[root README](../../README.md)","spanish_excerpt":"[README de la raíz del repositorio](../../README-roto.md)","problem":"El enlace al README raíz apunta a una ruta diferente de la original.","learner_impact":"El lector puede llegar a una página inexistente o equivocada en vez de la comparación de entradas.","evidence":"El destino inglés termina en `README.md`; el español, en `README-roto.md`.","proposed_fix":"Restaura el destino `../../README.md`.","confidence":"high","type":"defect"}
{"id":"F008","file":"src/xaml/README.md","segment":"s-c3db77564ae8-0051","severity":"major","category":"meaning","english_excerpt":"It runs the entry in a throwaway VM with networking off, screenshots the window, asks it to close, and prints what it saved.","spanish_excerpt":"Ejecute la entrada en una máquina virtual desechable con la red desactivada. Toma una captura de la ventana, le pide que se cierre e imprime lo que guardó.","problem":"La primera acción, descrita en inglés como algo que hace el sujeto anterior, se convierte en una orden al lector. También introduce el tratamiento de usted.","learner_impact":"El lector puede creer que debe ejecutar manualmente la entrada en la máquina virtual, en vez de entender que el sujeto descrito realiza esa acción.","evidence":"El inglés usa el declarativo “It runs”; el español comienza con el imperativo “Ejecute”. El antecedente de “It” no aparece en el paquete.","proposed_fix":"Conserva la primera acción como descripción del mismo sujeto que toma la captura y pide cerrar la ventana.","confidence":"high","type":"defect"}
{"id":"F009","file":"src/xaml/README.md","segment":"s-93910f78e558-0006","severity":"major","category":"untranslated-english","english_excerpt":"This entry treats that promise as a dare.","spanish_excerpt":"esto entry treats eso promise as un dare.","problem":"La frase quedó como una mezcla ininteligible de inglés y español, en vez de traducir la idea y el tono desafiante.","learner_impact":"El lector no entiende por qué la entrada convierte la promesa de XAML en un reto.","evidence":"La frase conserva, entre otras palabras inglesas, “entry treats” y “promise”.","proposed_fix":"Esta entrada toma esa promesa como un reto.","confidence":"high","type":"defect"}
{"id":"F010","file":"src/tar-gnu-weird/README.md","segment":"s-4d6591da1f6f-0083","severity":"minor","category":"untranslated-english","english_excerpt":"**It is slow on purpose.**","spanish_excerpt":"**eso es slow en purpose.**","problem":"El encabezado quedó parcialmente en inglés y no forma una frase española válida.","learner_impact":"El lector recibe una explicación difícil de entender sobre la lentitud deliberada.","evidence":"“slow” y “purpose” permanecen en inglés dentro de la frase española.","proposed_fix":"**Es lento a propósito.**","confidence":"high","type":"defect"}
{"id":"F011","file":"src/tcl/README.md","segment":"s-5a0ad00b10fc-0041","severity":"minor","category":"untranslated-english","english_excerpt":"Gotchas worth knowing","spanish_excerpt":"Gotchas worth knowing","problem":"El encabezado no se tradujo, a diferencia de los encabezados equivalentes de las otras entradas del paquete.","learner_impact":"El lector encuentra una sección en inglés dentro de la edición española.","evidence":"Por ejemplo, s-5a0ad00b10fc-0064 usa “Trampas que conviene conocer”.","proposed_fix":"Trampas que conviene conocer","confidence":"high","type":"defect"}
{"id":"F012","file":"src/tcl-weird/README.md","segment":"s-70fc127bd77c-0038","severity":"minor","category":"register","english_excerpt":"using the row's text as the body, and **retries the call**.","spanish_excerpt":"Use el texto de la fila como cuerpo y **repite la llamada**.","problem":"“Use” introduce una forma de usted o una forma verbal equivocada en una descripción cuyo sujeto es la implementación de `unknown`.","learner_impact":"El lector puede interpretar la frase como una instrucción a él, en vez de una acción automática del comando.","evidence":"La oración anterior describe lo que hace “Esta versión”; la siguiente continúa con “repite”.","proposed_fix":"Usa el texto de la fila como cuerpo y **repite la llamada**.","confidence":"high","type":"defect"}
{"id":"F013","file":"src/regex-sed/README.md","segment":"s-deed37c3dc49-0104","severity":"minor","category":"dnt-violation","english_excerpt":"The third iteration books Debugging 14, for a total of 43.","spanish_excerpt":"La tercera iteración registra Debugging 14, para un total de 43.","problem":"La categoría de tarjeta aparece sin formato de código, aunque la edición exige que las cuatro categorías se escriban como código.","learner_impact":"La categoría no se distingue visualmente de la prosa como valor literal de salida.","evidence":"Las Edition facts exigen la forma `Debugging`.","proposed_fix":"Escribe la categoría como `Debugging`.","confidence":"high","type":"defect"}
{"id":"F014","file":"src/tcl-weird/README.md","segment":"s-c3aa39f41c2d-0062","severity":"minor","category":"grammar-agreement","english_excerpt":"With comments removed, none of `while`, `for`, `foreach`, `lmap`, `dict for` appears in the file.","spanish_excerpt":"Si quitas los comentarios, en el archivo aparece ninguno de estos comandos: `while`, `for`, `foreach`, `lmap` y `dict for`.","problem":"La negación posverbal necesita “no”: “aparece ninguno” es agramatical.","learner_impact":"La formulación dificulta leer la afirmación de que no aparece ninguno de los comandos.","evidence":"En la frase, “ninguno” sigue al verbo y no hay un “no” previo.","proposed_fix":"Si quitas los comentarios, en el archivo no aparece ninguno de estos comandos: `while`, `for`, `foreach`, `lmap` y `dict for`.","confidence":"high","type":"defect"}
{"id":"F015","file":"src/tcl-weird/README.md","segment":"s-eb0f1d2ec2e7-0065","severity":"minor","category":"style-profile","english_excerpt":"The hours appear twice in the new row (as the hours and inside the running total). Called twice, a random function would give two different values and the running total would stop adding up.","spanish_excerpt":"Las horas aparecen dos veces en la fila nueva (como horas y dentro del total acumulado), y si se llamara dos veces a una función aleatoria, daría dos valores distintos y el total acumulado dejaría de cuadrar.","problem":"La traducción fusiona dos oraciones en una descriptiva de más de 29 palabras y varias ideas.","learner_impact":"La condición y su consecuencia quedan más difíciles de seguir.","evidence":"La oración española supera el límite N=29 de la edición; el original separa las dos ideas.","proposed_fix":"Separa la descripción de las dos apariciones de la condición sobre la función aleatoria.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Alcance |
|---|---|---|
| P-normal-16: `src/regex-sed/README.md` | Revisado completamente | Todas las unidades suministradas; no el archivo completo |
| P-normal-16: `src/tar-gnu-weird/README.md` | Revisado completamente | Todas las unidades suministradas; no el archivo completo |
| P-normal-16: `src/tar-gnu/README.md` | Revisado completamente | Todas las unidades suministradas; no el archivo completo |
| P-normal-16: `src/tcl-weird/README.md` | Revisado completamente | Todas las unidades suministradas; no el archivo completo |
| P-normal-16: `src/tcl/README.md` | Revisado completamente | Todas las unidades suministradas; no el archivo completo |
| P-normal-16: `src/xaml/README.md` | Revisado completamente | Todas las unidades suministradas; no el archivo completo |

## What I checked

- Comparé las unidades EN y ES suministradas por tipo. Cada celda indica el conteo EN/ES; los conteos son de unidades, no de archivos completos.

| Archivo | Frontmatter | Encabezados | Párrafos | Elementos de lista | Enlaces e imágenes |
|---|---:|---:|---:|---:|---:|
| `regex-sed` | 0/0 | 12/12 | 12/12 | 8/8 | 0/0 |
| `tar-gnu-weird` | 4/4 | 13/13 | 10/10 | 13/13 | 3/3 |
| `tar-gnu` | 3/3 | 13/13 | 12/12 | 15/15 | 5/5 |
| `tcl-weird` | 4/4 | 16/16 | 12/12 | 12/12 | 1/1 |
| `tcl` | 4/4 | 10/10 | 3/3 | 13/13 | 0/0 |
| `xaml` | 4/4 | 6/6 | 9/9 | 5/5 | 3/3 |

- No se suministraron vallas de código, diagramas Mermaid, filas de tablas ni admoniciones en las unidades; el conteo disponible es 0/0 para cada clase.
- Comparé las frases dentro de cada unidad, además de sus conteos. Las omisiones internas aparecen en F002 y F003; las divisiones de frases que conservan contenido no se trataron como defectos estructurales.
- Revisé números, condiciones, negaciones y orden de ejecución visibles; contrasté los literales y destinos de enlaces con sus equivalentes ingleses.
- Revisé las advertencias visibles sobre archivos hostiles, ejecución en máquina virtual, datos editables y generadores aleatorios; también el registro, el glosario y el inglés residual.

## Systemic patterns

- Hay texto inglés residual o mezclado con español: `src/xaml/README.md`, s-93910f78e558-0006; `src/tar-gnu-weird/README.md`, s-4d6591da1f6f-0083; `src/tcl/README.md`, s-5a0ad00b10fc-0041.
- Dos destinos de enlace fueron alterados: `src/tar-gnu/README.md`, s-e4cad52ffc52-0046; `src/xaml/README.md`, s-d93d79683716-0048.
- Se cambiaron cifras en explicaciones técnicas: `src/regex-sed/README.md`, s-736aa0f5c7eb-0088; `src/tar-gnu-weird/README.md`, s-49d76d6f963f-0076 y s-bc6debf89f43-0069.

## Top 10 risks

1. F001 — La traza cambia 14 por 15 y altera un literal.
2. F004 — El tamaño de registro se da como 511 en vez de 512 bytes.
3. F006 — El enlace al intérprete apunta a otra ruta.
4. F007 — El enlace al README raíz apunta a otra ruta.
5. F008 — Una operación automatizada en una VM pasa a ser una orden al lector.
6. F003 — Se omite cómo viaja el número aleatorio a tres destinos.
7. F002 — Falta la introducción al estado de la siguiente iteración.
8. F005 — Se cambia el tamaño del caso de prueba de 600 a 599 registros.
9. F009 — Una frase central de XAML queda ininteligible.
10. F010 — Una advertencia sobre lentitud queda mezclada con inglés.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `src/regex-sed/README.md` | FAIL | Literal y resultado de traza cambiados; falta una frase. |
| `src/tar-gnu-weird/README.md` | FAIL | Dos cifras técnicas incorrectas y texto inglés residual. |
| `src/tar-gnu/README.md` | FAIL | Destino del enlace al intérprete alterado. |
| `src/tcl-weird/README.md` | PASS-WITH-FIXES | Problemas de registro, gramática y longitud de oración. |
| `src/tcl/README.md` | PASS-WITH-FIXES | Encabezado sin traducir. |
| `src/xaml/README.md` | FAIL | Omisión, enlace alterado, frase ininteligible y cambio de actor. |

## What I could not verify

- El paquete omite segmentos entre las unidades mostradas. No permite contar ni comparar secciones, tablas, diagramas, bloques de código o admoniciones de los archivos completos.
- No se suministraron los archivos de código ni el repositorio: no ejecuté pruebas ni comprobé la existencia efectiva de los destinos de F006 y F007.
- No aparece el antecedente inglés de “It” en F008.
- Las reglas completas de tarjetas, las etiquetas de garantía y las fases curriculares no aparecen desarrolladas en estas unidades; no se puede certificar su consistencia global.

## Confidence

**Alta** para las diferencias citadas en las unidades; limitada al paquete suministrado y no a los archivos completos.
