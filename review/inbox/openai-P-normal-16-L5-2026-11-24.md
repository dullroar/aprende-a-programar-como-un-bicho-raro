```json
{"juror_model":"gpt-6.1-terra","lens":"L5","mode":"packet","packets_or_files_reviewed":["P-normal-16"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"src/tcl-weird/README.md","segment":"s-9af3618d16e7-0069","severity":"critical","category":"safety-warning","english_excerpt":"this is not a pattern for data other people can edit.","spanish_excerpt":"Aquí el propio programa arma la tabla en memoria.","problem":"Se omite la advertencia de que este patrón no debe usarse con datos editables por otras personas.","learner_impact":"El lector podría aplicar la ejecución de texto de la tabla a datos controlados por terceros.","evidence":"La frase inglesa excluye expresamente ese uso; el párrafo español termina sin esa restricción.","proposed_fix":"Añade: «No uses este patrón con datos que otras personas puedan editar».","confidence":"high","type":"defect"}
{"id":"F002","file":"src/tar-gnu/README.md","segment":"s-dc1d24075fb0-0090","severity":"critical","category":"number-operator","english_excerpt":"The shortest legal run is three cards (19 + 19 + 19).","spanish_excerpt":"La ejecución válida más corta tiene tres tarjetas (20 + 19 + 19).","problem":"El ejemplo de una ejecución válida introduce una tarjeta de 20 horas, fuera del máximo de 19.","learner_impact":"El lector puede creer que una tarjeta de 20 horas es válida.","evidence":"La regla fija permite de 10 a 19 horas enteras por tarjeta.","proposed_fix":"Cambia `20 + 19 + 19` por `19 + 19 + 19`.","confidence":"high","type":"defect"}
{"id":"F003","file":"src/xaml/README.md","segment":"s-4405d39466fc-0035","severity":"major","category":"modal-logic","english_excerpt":"The call is passed through an `x:Array` so that XAML does not try to unwrap it first.","spanish_excerpt":"La llamada pasa por un `x:Array` para que XAML intente desenvolverla primero.","problem":"Se pierde la negación y se invierte el propósito del arreglo.","learner_impact":"El lector entenderá que el arreglo provoca precisamente el intento de desenvolver que busca evitar.","evidence":"El inglés dice «does not try»; el español dice «intente».","proposed_fix":"La llamada pasa por un `x:Array` para que XAML no intente desenvolverla primero.","confidence":"high","type":"defect"}
{"id":"F004","file":"src/regex-sed/README.md","segment":"s-736aa0f5c7eb-0088","severity":"major","category":"number-operator","english_excerpt":"Nothing ever adds 10 to 4.","spanish_excerpt":"El programa nunca suma 11 a 4.","problem":"Se cambia 10 por 11 en la explicación de cómo se forma el texto `14`.","learner_impact":"El ejemplo deja de contrastar la concatenación `1` y `4` con la suma 10 + 4.","evidence":"10 + 4 produce 14; 11 + 4 produce 15.","proposed_fix":"El programa nunca suma 10 a 4.","confidence":"high","type":"defect"}
{"id":"F005","file":"src/regex-sed/README.md","segment":"s-f6b3fcde7963-0114","severity":"major","category":"number-operator","english_excerpt":"the baffling part is that 137 of them in a row book one timecard.","spanish_excerpt":"Lo desconcertante es que hacen falta 136 seguidas para registrar una tarjeta de horas.","problem":"El número de expresiones cambia de 137 a 136.","learner_impact":"El lector recibe una cuenta incorrecta del mecanismo descrito.","evidence":"La cifra inglesa es 137 y la española es 136.","proposed_fix":"Sustituye 136 por 137.","confidence":"high","type":"defect"}
{"id":"F006","file":"src/xaml/README.md","segment":"s-86aa48835075-0034","severity":"major","category":"omission","english_excerpt":"Document order becomes the program counter.","spanish_excerpt":"Se activa en cuanto el analizador lo procesa.","problem":"Falta la explicación que identifica el orden del documento con el contador de programa.","learner_impact":"El lector pierde una pieza central de la explicación del flujo de control.","evidence":"La oración inglesa no tiene equivalente en el elemento español.","proposed_fix":"Añade: «El orden del documento se convierte en el contador de programa».","confidence":"high","type":"defect"}
{"id":"F007","file":"src/xaml/README.md","segment":"s-d93d79683716-0048","severity":"major","category":"omission","english_excerpt":"and [`CHALLENGE.md`](../../CHALLENGE.md) if you want to write your own.","spanish_excerpt":"Consulta el [README de la raíz del repositorio](../../README.md) para comparar esta entrada con las demás.","problem":"Falta la referencia enlazada al reto para escribir una entrada propia.","learner_impact":"El lector pierde el acceso al documento de especificación desde esta entrada.","evidence":"El enlace a `CHALLENGE.md` figura en inglés y no aparece en el párrafo español.","proposed_fix":"Añade una referencia a [`CHALLENGE.md`](../../CHALLENGE.md) para quien quiera escribir su propia entrada.","confidence":"high","type":"defect"}
{"id":"F008","file":"src/regex-sed/README.md","segment":"s-b07681da16d0-0094","severity":"major","category":"omission","english_excerpt":"and the run id is tucked on after a newline for later:","spanish_excerpt":"La fila conserva el total en marcas de conteo.","problem":"Se omite que el identificador de ejecución queda después de un salto de línea para usarlo más adelante.","learner_impact":"El lector no puede seguir de dónde sale el identificador al construir el `INSERT`.","evidence":"El segmento s-74ca54a95c44-0101 vuelve a utilizar el id que sigue al salto de línea.","proposed_fix":"Añade que el id de ejecución se guarda después de un salto de línea para usarlo más adelante.","confidence":"high","type":"defect"}
{"id":"F009","file":"src/xaml/README.md","segment":"s-3dce06550184-0036","severity":"major","category":"omission","english_excerpt":"That is how a random number travels from `Random.Next` into a SQL parameter, an XML element, or an EF Core entity.","spanish_excerpt":"La siguiente llamada lee el arreglo.","problem":"Falta el ejemplo que conecta los arreglos portadores con los tres destinos del número aleatorio.","learner_impact":"El lector pierde la explicación concreta de cómo se transporta el valor entre llamadas y variantes.","evidence":"La oración sobre `Random.Next`, SQL, XML y EF Core no aparece en español.","proposed_fix":"Añade la explicación del recorrido desde `Random.Next` hasta esos tres destinos.","confidence":"high","type":"defect"}
{"id":"F010","file":"src/tcl/README.md","segment":"s-4688a407b2fc-0042","severity":"major","category":"omission","english_excerpt":"without it the process hangs (this showed up under `xvfb-run`).","spanish_excerpt":"Por eso `showWindow` termina con `destroy .`.","problem":"Se omiten la consecuencia de quitar `destroy .` y el contexto en que se observó.","learner_impact":"El lector pierde una pista práctica para diagnosticar un proceso que queda colgado.","evidence":"El inglés explica el bloqueo y menciona `xvfb-run`; el español no incluye ninguno.","proposed_fix":"Añade que sin esa llamada el proceso queda colgado y que se observó con `xvfb-run`.","confidence":"high","type":"defect"}
{"id":"F011","file":"src/tar-gnu/README.md","segment":"s-3bea0248f462-0088","severity":"minor","category":"omission","english_excerpt":"That keeps the bytes reproducible.","spanish_excerpt":"Un archivo pax también agrega `TAR_ATIME` y `TAR_CTIME`, así que esta entrada escribe archivos `ustar`.","problem":"Falta el resultado buscado al escribir archivos `ustar`: mantener reproducibles los bytes.","learner_impact":"El lector ve la elección de formato, pero no su relación con la reproducibilidad.","evidence":"La última oración inglesa no tiene equivalente español.","proposed_fix":"Añade: «Así los bytes son reproducibles».","confidence":"high","type":"defect"}
{"id":"F012","file":"src/regex-sed/README.md","segment":"s-deed37c3dc49-0104","severity":"minor","category":"dnt-violation","english_excerpt":"The third iteration books Debugging 14, for a total of 43.","spanish_excerpt":"La tercera iteración registra Debugging 14, para un total de 43.","problem":"La categoría de salida aparece sin formato de código, contrario a la regla de la edición.","learner_impact":"La categoría no se distingue visualmente como texto literal de salida.","evidence":"Los hechos de edición exigen las cuatro categorías en inglés y escritas como código.","proposed_fix":"Escribe la categoría como `Debugging`.","confidence":"high","type":"defect"}
{"id":"F013","file":"src/tar-gnu-weird/README.md","segment":"s-410c77e6c11f-0031","severity":"minor","category":"glossary-violation","english_excerpt":"The ticks are callbacks that tar runs for the program.","spanish_excerpt":"Los pulsos son llamadas a una función de devolución de llamada (*callback*), una función que tar ejecuta para el programa.","problem":"La glosa conserva `callback`, forma expresamente prohibida por el glosario.","learner_impact":"El lector recibe dos denominaciones para el concepto pese al término vinculante.","evidence":"El glosario fija «función de devolución de llamada» y excluye «callback».","proposed_fix":"Elimina el paréntesis en inglés y conserva «función de devolución de llamada».","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Alcance |
|---|---|---|
| P-normal-16: `src/regex-sed/README.md` | Parcial | Todos los segmentos suministrados; no el archivo completo |
| P-normal-16: `src/tar-gnu-weird/README.md` | Parcial | Todos los segmentos suministrados; no el archivo completo |
| P-normal-16: `src/tar-gnu/README.md` | Parcial | Todos los segmentos suministrados; no el archivo completo |
| P-normal-16: `src/tcl-weird/README.md` | Parcial | Todos los segmentos suministrados; no el archivo completo |
| P-normal-16: `src/tcl/README.md` | Parcial | Todos los segmentos suministrados; no el archivo completo |
| P-normal-16: `src/xaml/README.md` | Parcial | Todos los segmentos suministrados; no el archivo completo |

## What I checked

- Comparé los segmentos EN y ES suministrados, incluidos encabezados, párrafos, elementos de lista y enlaces visibles.
- Revisé cifras, negaciones, condiciones, advertencias y el ejemplo de horas frente a los hechos de edición.
- Revisé términos técnicos, glosario, categorías protegidas y nombres literales visibles.
- Comparé las explicaciones relacionadas entre las entradas de tar y Tcl.

## Systemic patterns

- Hay omisiones de explicaciones técnicas y consecuencias: F006, F008 y F010.
- Hay cifras alteradas en ejemplos o descripciones: F002, F004 y F005.

## Top 10 risks

1. F001 — Falta una advertencia sobre ejecución de datos editables por terceros.
2. F002 — Se presenta una tarjeta de 20 horas como válida.
3. F003 — Se invierte la finalidad de `x:Array`.
4. F004 — Se altera el ejemplo de concatenación y suma.
5. F005 — Se cambia el número de expresiones regulares.
6. F006 — Falta la relación entre orden del documento y contador de programa.
7. F008 — Falta el origen del id usado para el `INSERT`.
8. F007 — Falta el enlace al documento del reto.
9. F009 — Falta el recorrido del número aleatorio.
10. F010 — Falta la consecuencia de omitir `destroy .`.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `src/regex-sed/README.md` | FAIL | Cifras alteradas y omisión del id de ejecución. |
| `src/tar-gnu-weird/README.md` | PASS-WITH-FIXES | Glosa prohibida por el glosario. |
| `src/tar-gnu/README.md` | FAIL | Ejemplo de tarjeta fuera del rango permitido. |
| `src/tcl-weird/README.md` | FAIL | Falta una advertencia de seguridad. |
| `src/tcl/README.md` | PASS-WITH-FIXES | Falta una consecuencia diagnóstica. |
| `src/xaml/README.md` | FAIL | Negación invertida y contenido técnico omitido. |

## What I could not verify

- El paquete contiene fragmentos seleccionados, no los archivos completos: no se pueden contar secciones, diagramas, tablas, bloques de código o enlaces del conjunto.
- No se suministran los destinos de los enlaces ni el código ejecutable; no pude comprobar anclas, comportamiento real ni salida.
- No se incluyen el currículo completo ni las definiciones de garantías para comprobar su consistencia entre archivos.

## Confidence

**Alta** para los hallazgos citados; la evaluación de cada archivo completo queda limitada por la cobertura parcial.
