```json
{"juror_model":"ChatGPT","lens":"L7","mode":"packet","packets_or_files_reviewed":["P-normal-16"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"src/regex-sed/README.md","segment":"s-736aa0f5c7eb-0088","severity":"major","category":"clarity","english_excerpt":null,"spanish_excerpt":"Ahora las horas son *el texto* `1` seguido de `5`.","problem":"El resultado descrito es 15, pero el mismo recorrido convierte `0100` en `4` y después construye 14 marcas para las horas.","learner_impact":"El lector esperará 15 horas aunque el ejemplo posterior registra 14.","evidence":"Los segmentos s-30f2c47e663e-0087 y s-77c8b4fc2473-0090 muestran `d:4` y `D:##########4`; s-deed37c3dc49-0104 registra 14 horas.","proposed_fix":"Corrige el dígito de las horas para que coincida con el recorrido y comprueba el ejemplo contra el programa.","confidence":"high","type":"defect"}
{"id":"F002","file":"src/tar-gnu-weird/README.md","segment":"s-49d76d6f963f-0076","severity":"major","category":"number-operator","english_excerpt":null,"spanish_excerpt":"Con `-b 1`, un registro tiene 511 bytes.","problem":"El tamaño indicado contradice tanto el tamaño de bloque de tar como la explicación anterior del mismo archivo.","learner_impact":"El lector calculará incorrectamente el tamaño de los registros y los pulsos del reloj.","evidence":"s-7e8ba5e039c7-0035 indica que con `-b 1` un registro es un bloque de 512 bytes.","proposed_fix":"Con `-b 1`, un registro tiene 512 bytes.","confidence":"high","type":"defect"}
{"id":"F003","file":"src/tar-gnu/README.md","segment":"s-e4cad52ffc52-0046","severity":"major","category":"link-anchor","english_excerpt":null,"spanish_excerpt":"[`dispatch.sh`](dispatch-roto.sh)","problem":"El enlace anunciado como `dispatch.sh` apunta a otro nombre de archivo.","learner_impact":"El lector no llegará al intérprete anunciado, incluso si el destino diferente existe.","evidence":"El texto del enlace es `dispatch.sh`, pero su destino es `dispatch-roto.sh`.","proposed_fix":"Apunta el enlace al archivo real del intérprete y verifica que exista.","confidence":"high","type":"defect"}
{"id":"F004","file":"src/xaml/README.md","segment":"s-d93d79683716-0048","severity":"major","category":"link-anchor","english_excerpt":null,"spanish_excerpt":"[README de la raíz del repositorio](../../README-roto.md)","problem":"El destino no corresponde al README de la raíz anunciado por el enlace.","learner_impact":"El lector no llegará a la comparación prometida.","evidence":"El enlace apunta a `README-roto.md`; los otros README del paquete apuntan a `../../README.md`.","proposed_fix":"Apunta al README de la raíz y comprueba el destino.","confidence":"high","type":"defect"}
{"id":"F005","file":"src/tcl-weird/README.md","segment":"s-eb0f1d2ec2e7-0065","severity":"major","category":"meaning","english_excerpt":null,"spanish_excerpt":"si se llamara dos veces a una función aleatoria, daría dos valores distintos y el total acumulado dejaría de cuadrar.","problem":"Dos sorteos independientes pueden coincidir. El texto presenta como seguro un resultado que solo es posible.","learner_impact":"El lector puede creer que la doble evaluación siempre se detecta porque siempre produce un total incorrecto.","evidence":"Dos llamadas podrían devolver 14 y 14; en ese caso, el total seguiría cuadrando pese a la doble llamada.","proposed_fix":"Si se llamara dos veces a una función aleatoria, podría dar valores distintos y el total acumulado podría dejar de cuadrar.","confidence":"high","type":"defect"}
{"id":"F006","file":"src/xaml/README.md","segment":"s-93910f78e558-0006","severity":"minor","category":"untranslated-english","english_excerpt":null,"spanish_excerpt":"esto entry treats eso promise as un dare.","problem":"La oración mezcla inglés y español y no comunica con claridad la idea al lector hispanohablante.","learner_impact":"El lector puede no entender el planteamiento del ejemplo.","evidence":"Las palabras `entry treats`, `promise as` y `dare` son prosa inglesa dentro de la oración española.","proposed_fix":"Traduce la oración completa y contrástala con el original antes de elegir su formulación.","confidence":"high","type":"defect"}
{"id":"F007","file":"src/tar-gnu-weird/README.md","segment":"s-4d6591da1f6f-0083","severity":"minor","category":"untranslated-english","english_excerpt":null,"spanish_excerpt":"**eso es slow en purpose.**","problem":"El encabezado mezcla inglés y español en lugar de expresar la idea en español.","learner_impact":"El lector puede no entender que la lentitud es intencional.","evidence":"`slow` y `purpose` permanecen en inglés dentro del encabezado.","proposed_fix":"Traduce el encabezado completo, tras consultar el original.","confidence":"high","type":"defect"}
{"id":"F008","file":"src/tcl/README.md","segment":"s-dfde1f7f40df-0040","severity":"minor","category":"untranslated-english","english_excerpt":null,"spanish_excerpt":"Gotchas worth knowing","problem":"El encabezado de prosa permanece en inglés.","learner_impact":"El lector recibe una sección sin traducir y el título difiere de los usados para la misma sección en otros archivos.","evidence":"Los segmentos s-5a0ad00b10fc-0064 y s-5a0ad00b10fc-0082 usan `Trampas que conviene conocer`.","proposed_fix":"Trampas que conviene conocer","confidence":"high","type":"defect"}
{"id":"F009","file":"src/tcl-weird/README.md","segment":"s-70fc127bd77c-0038","severity":"minor","category":"register","english_excerpt":null,"spanish_excerpt":"Use el texto de la fila como cuerpo y **repite la llamada**.","problem":"`Use` introduce una forma de usted o de subjuntivo en una explicación que usa tú y tercera persona; además no concuerda con `repite`.","learner_impact":"El lector puede interpretar erróneamente la explicación del mecanismo como una instrucción dirigida a él.","evidence":"La oración anterior describe lo que hace la versión de `unknown`, y la siguiente continúa describiendo el procedimiento.","proposed_fix":"Usa el texto de la fila como cuerpo y **repite la llamada**.","confidence":"high","type":"defect"}
{"id":"F010","file":"src/xaml/README.md","segment":"s-c3db77564ae8-0051","severity":"minor","category":"clarity","english_excerpt":null,"spanish_excerpt":"Ejecute la entrada en una máquina virtual desechable con la red desactivada. Toma una captura de la ventana, le pide que se cierre e imprime lo que guardó.","problem":"No queda claro si `Toma` es una instrucción al lector o una descripción de lo que hace la entrada. La primera oración también usa usted en lugar de tú.","learner_impact":"El lector puede no saber si debe tomar la captura y cerrar la ventana por su cuenta.","evidence":"La segunda oración no identifica su sujeto y `Toma` puede ser imperativo de tú o tercera persona.","proposed_fix":"Identifica explícitamente quién toma la captura y usa tú en la instrucción inicial.","confidence":"high","type":"defect"}
{"id":"F011","file":"src/tcl-weird/README.md","segment":"s-c3aa39f41c2d-0062","severity":"minor","category":"grammar-agreement","english_excerpt":null,"spanish_excerpt":"Si quitas los comentarios, en el archivo aparece ninguno de estos comandos:","problem":"La negación está mal construida: `ninguno` aparece después del verbo sin `no`.","learner_impact":"La frase dificulta entender que los comandos enumerados están ausentes.","evidence":"La construcción española requiere `no aparece ninguno` o `ninguno aparece`.","proposed_fix":"Si quitas los comentarios, en el archivo no aparece ninguno de estos comandos:","confidence":"high","type":"defect"}
{"id":"F012","file":"src/regex-sed/README.md","segment":"s-deed37c3dc49-0104","severity":"minor","category":"dnt-violation","english_excerpt":null,"spanish_excerpt":"La tercera iteración registra Debugging 14, para un total de 43.","problem":"El nombre protegido de la categoría aparece sin formato de código.","learner_impact":"El lector puede no distinguir el valor literal de salida de la prosa.","evidence":"Las instrucciones de la edición exigen que las cuatro categorías se escriban como código.","proposed_fix":"Escribe `Debugging` como código.","confidence":"high","type":"defect"}
```

## Coverage

Los conteos corresponden únicamente a las unidades entregadas, no a los archivos completos. El paquete no incluye las unidades inglesas para compararlas.

| Archivo | Estado | Inventario español revisado |
|---|---|---|
| `src/regex-sed/README.md` | Parcialmente | 12 encabezados, 12 párrafos, 8 elementos de lista |
| `src/tar-gnu-weird/README.md` | Parcialmente | 4 unidades de frontmatter, 13 encabezados, 10 párrafos, 13 elementos de lista |
| `src/tar-gnu/README.md` | Parcialmente | 3 unidades de frontmatter, 13 encabezados, 12 párrafos, 15 elementos de lista |
| `src/tcl-weird/README.md` | Parcialmente | 4 unidades de frontmatter, 16 encabezados, 12 párrafos, 12 elementos de lista |
| `src/tcl/README.md` | Parcialmente | 4 unidades de frontmatter, 10 encabezados, 3 párrafos, 13 elementos de lista |
| `src/xaml/README.md` | Parcialmente | 4 unidades de frontmatter, 6 encabezados, 9 párrafos, 5 elementos de lista |

Se revisaron todas las unidades suministradas; no se revisaron las unidades omitidas ni el contenido restante de esos archivos.

## What I checked

- Conté las unidades españolas por tipo y examiné los enlaces visibles. No hay bloques de código, diagramas Mermaid ni admoniciones entre las unidades entregadas.
- Seguí el ejemplo de marcas de conteo y contrasté los tamaños de registro de tar dentro del paquete.
- Revisé las afirmaciones visibles sobre condiciones, cantidades, azar, errores y seguridad.
- Revisé registro, prosa sin traducir, claridad y formato de la categoría visible.
- No se proporcionaron preguntas de comprensión adicionales para L7.

## Systemic patterns

- Prosa inglesa residual: `src/xaml/README.md:20` y `src/tar-gnu-weird/README.md:172` mezclan idiomas; `src/tcl/README.md:107` deja un encabezado entero en inglés.
- La identificación del actor o destinatario se vuelve confusa en `src/tcl-weird/README.md:108` y `src/xaml/README.md:108`.
- Dos enlaces anuncian un archivo distinto del destino escrito: `src/tar-gnu/README.md:125` y `src/xaml/README.md:98`.

## Top 10 risks

1. F001 — El recorrido de sed describe 15 horas y después usa 14.
2. F002 — El tamaño de registro de tar se da como 511 bytes.
3. F003 — El enlace al despachador apunta a otro nombre.
4. F004 — El enlace al README raíz apunta a otro nombre.
5. F005 — Dos sorteos se presentan como necesariamente distintos.
6. F010 — No queda claro quién debe capturar y cerrar la ventana.
7. F006 — Una oración de XAML mezcla inglés y español.
8. F007 — Un encabezado de tar mezcla inglés y español.
9. F008 — Un encabezado de Tcl permanece en inglés.
10. F009 — Una explicación cambia de persona y registro.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `src/regex-sed/README.md` | FAIL | El ejemplo de horas se contradice. |
| `src/tar-gnu-weird/README.md` | FAIL | Tamaño de registro incorrecto. |
| `src/tar-gnu/README.md` | FAIL | El enlace al intérprete apunta a otro archivo. |
| `src/tcl-weird/README.md` | FAIL | La explicación de sorteos afirma una certeza falsa. |
| `src/tcl/README.md` | PASS-WITH-FIXES | Queda un encabezado en inglés. |
| `src/xaml/README.md` | FAIL | Enlace al README equivocado y prosa parcialmente ilegible. |

## What I could not verify

- No se proporcionaron originales ingleses: no pude comparar fidelidad, estructura, omisiones ni chistes.
- Faltan los hechos de edición, el glosario y el límite de palabras; no pude comprobarlos.
- No se entregaron los programas, salidas, diagramas ni archivos de destino. No pude ejecutar ejemplos ni comprobar físicamente los enlaces.
- Los huecos entre segmentos no prueban que falte contenido en los archivos.
- No aparecen en las unidades entregadas las definiciones completas de la regla de 40, las etiquetas de garantía ni las fases curriculares.

## Confidence

**Alta** para las contradicciones internas, los enlaces con nombres discrepantes y los problemas lingüísticos citados. **Limitada** para el estado global de los archivos, porque el paquete es parcial y solo contiene español.
