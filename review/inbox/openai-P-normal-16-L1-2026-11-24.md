```json
{"juror_model":"gpt-6.1-terra","lens":"L1","mode":"packet","packets_or_files_reviewed":["P-normal-16"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"src/tcl-weird/README.md","segment":"s-9af3618d16e7-0069","severity":"critical","category":"safety-warning","english_excerpt":"this is not a pattern for data other people can edit.","spanish_excerpt":"Aquí el propio programa arma la tabla en memoria.","problem":"Se omite la advertencia de no aplicar este patrón a datos que otras personas puedan editar.","learner_impact":"Un lector podría ejecutar texto editable por terceros mediante `unknown` sin advertir el riesgo.","evidence":"El inglés distingue explícitamente la tabla privada del ejemplo de los datos editables por otros; el español conserva solo la primera parte.","proposed_fix":"Añade la advertencia de que este patrón no sirve para datos que otras personas puedan editar.","confidence":"high","type":"defect"}
{"id":"F002","file":"src/xaml/README.md","segment":"s-4405d39466fc-0035","severity":"critical","category":"modal-logic","english_excerpt":"The call is passed through an `x:Array` so that XAML does not try to unwrap it first.","spanish_excerpt":"La llamada pasa por un `x:Array` para que XAML intente desenvolverla primero.","problem":"Se elimina la negación e invierte el propósito del arreglo portador.","learner_impact":"El lector entenderá que el arreglo provoca el desenvolvimiento previo, cuando lo evita.","evidence":"El inglés dice “does not try”; el español dice “intente”.","proposed_fix":"La llamada pasa por un `x:Array` para que XAML no intente desenvolverla primero.","confidence":"high","type":"defect"}
{"id":"F003","file":"src/tar-gnu/README.md","segment":"s-dc1d24075fb0-0090","severity":"critical","category":"number-operator","english_excerpt":"The shortest legal run is three cards (19 + 19 + 19).","spanish_excerpt":"La ejecución válida más corta tiene tres tarjetas (20 + 19 + 19).","problem":"El ejemplo cambia 19 por 20 y presenta como válida una tarjeta fuera del intervalo permitido de 10 a 19 horas.","learner_impact":"El lector puede creer que una tarjeta de 20 horas es válida.","evidence":"20 supera el máximo de 19 fijado por la edición.","proposed_fix":"La ejecución válida más corta tiene tres tarjetas (19 + 19 + 19).","confidence":"high","type":"defect"}
{"id":"F004","file":"src/regex-sed/README.md","segment":"s-736aa0f5c7eb-0088","severity":"major","category":"number-operator","english_excerpt":"Nothing ever adds 10 to 4.","spanish_excerpt":"El programa nunca suma 11 a 4.","problem":"Se cambia 10 por 11 en la explicación de cómo se forma el texto `14`.","learner_impact":"El contraste entre concatenar `1` y `4` y sumar 10 a 4 deja de explicar el resultado 14.","evidence":"10 + 4 = 14; 11 + 4 = 15.","proposed_fix":"El programa nunca suma 10 a 4.","confidence":"high","type":"defect"}
{"id":"F005","file":"src/regex-sed/README.md","segment":"s-f6b3fcde7963-0114","severity":"major","category":"number-operator","english_excerpt":"the baffling part is that 137 of them in a row book one timecard.","spanish_excerpt":"Lo desconcertante es que hacen falta 136 seguidas para registrar una tarjeta de horas.","problem":"El número de expresiones regulares cambia de 137 a 136.","learner_impact":"El lector recibe una cifra incorrecta sobre la composición del programa.","evidence":"El inglés especifica 137; el español especifica 136.","proposed_fix":"Corrige 136 por 137.","confidence":"high","type":"defect"}
{"id":"F006","file":"src/regex-sed/README.md","segment":"s-b07681da16d0-0094","severity":"major","category":"omission","english_excerpt":"the run id is tucked on after a newline for later:","spanish_excerpt":"La fila conserva el total en marcas de conteo.","problem":"Se omite que el identificador de ejecución queda después de un salto de línea para usarlo más tarde.","learner_impact":"El lector no puede seguir de dónde procede el identificador utilizado para construir el `INSERT`.","evidence":"El segmento s-74ca54a95c44-0101 vuelve a usar el identificador después del salto de línea.","proposed_fix":"Añade que el identificador de ejecución queda después de un salto de línea para usarlo más tarde.","confidence":"high","type":"defect"}
{"id":"F007","file":"src/xaml/README.md","segment":"s-86aa48835075-0034","severity":"major","category":"omission","english_excerpt":"Document order becomes the program counter.","spanish_excerpt":"Se activa en cuanto el analizador lo procesa.","problem":"Falta la explicación de que el orden del documento funciona como contador de programa.","learner_impact":"El lector pierde la relación entre el orden del marcado y el avance del programa.","evidence":"La frase inglesa no tiene correspondencia en el elemento español.","proposed_fix":"Añade que el orden del documento se convierte en el contador de programa.","confidence":"high","type":"defect"}
{"id":"F008","file":"src/xaml/README.md","segment":"s-3dce06550184-0036","severity":"major","category":"omission","english_excerpt":"That is how a random number travels from `Random.Next` into a SQL parameter, an XML element, or an EF Core entity.","spanish_excerpt":"La siguiente llamada lee el arreglo.","problem":"Se omiten los destinos concretos del número aleatorio y su relación con los arreglos portadores.","learner_impact":"El lector no ve cómo se transmiten los datos entre los proveedores y los tres tipos de destino.","evidence":"El inglés nombra `Random.Next`, un parámetro SQL, un elemento XML y una entidad EF Core; ninguno aparece en el elemento español.","proposed_fix":"Restituye la frase que explica esos destinos.","confidence":"high","type":"defect"}
{"id":"F009","file":"src/xaml/README.md","segment":"s-d93d79683716-0048","severity":"major","category":"omission","english_excerpt":"and [`CHALLENGE.md`](../../CHALLENGE.md) if you want to write your own.","spanish_excerpt":"Consulta el [README de la raíz del repositorio](../../README.md) para comparar esta entrada con las demás.","problem":"Se omite la referencia y el enlace al reto para quien quiera escribir una entrada.","learner_impact":"El lector pierde el acceso desde esta página a las instrucciones del reto.","evidence":"El enlace `../../CHALLENGE.md` aparece en inglés y no aparece en el segmento español.","proposed_fix":"Restituye la frase y el enlace a `CHALLENGE.md`.","confidence":"high","type":"defect"}
{"id":"F010","file":"src/tcl/README.md","segment":"s-4688a407b2fc-0042","severity":"major","category":"omission","english_excerpt":"without it the process hangs (this showed up under `xvfb-run`).","spanish_excerpt":"Por eso `showWindow` termina con `destroy .`.","problem":"Se omiten la consecuencia de quitar `destroy .` y el contexto en que se observó.","learner_impact":"El lector puede no anticipar que el proceso queda bloqueado, por ejemplo en una ejecución bajo `xvfb-run`.","evidence":"El inglés advierte expresamente que el proceso se cuelga sin esa llamada; el español solo indica que se usa.","proposed_fix":"Añade que sin esa llamada el proceso se bloquea y que se observó bajo `xvfb-run`.","confidence":"high","type":"defect"}
{"id":"F011","file":"src/tar-gnu/README.md","segment":"s-3bea0248f462-0088","severity":"major","category":"omission","english_excerpt":"That keeps the bytes reproducible.","spanish_excerpt":"Un archivo pax también agrega `TAR_ATIME` y `TAR_CTIME`, así que esta entrada escribe archivos `ustar`.","problem":"Se omite el motivo de reproducibilidad para elegir `ustar`.","learner_impact":"El lector ve la elección de formato pero no la propiedad de los bytes que pretende preservar.","evidence":"La última frase inglesa no tiene equivalente español.","proposed_fix":"Añade que esa elección mantiene reproducibles los bytes.","confidence":"high","type":"defect"}
{"id":"F012","file":"src/regex-sed/README.md","segment":"s-deed37c3dc49-0104","severity":"minor","category":"dnt-violation","english_excerpt":"The third iteration books Debugging 14, for a total of 43.","spanish_excerpt":"La tercera iteración registra Debugging 14, para un total de 43.","problem":"La categoría de salida aparece sin formato de código, contrario a la regla de la edición.","learner_impact":"La categoría de salida no queda identificada visualmente como texto literal del programa.","evidence":"Edition facts exige que las categorías inglesas se escriban como código.","proposed_fix":"Escribe `Debugging` con formato de código.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo | Estado | Dónde terminó la revisión |
|---|---|---|
| `src/regex-sed/README.md` | Parcial | Todos los segmentos incluidos; no el archivo completo. |
| `src/tar-gnu-weird/README.md` | Parcial | Todos los segmentos incluidos; no el archivo completo. |
| `src/tar-gnu/README.md` | Parcial | Todos los segmentos incluidos; no el archivo completo. |
| `src/tcl-weird/README.md` | Parcial | Todos los segmentos incluidos; no el archivo completo. |
| `src/tcl/README.md` | Parcial | Todos los segmentos incluidos; no el archivo completo. |
| `src/xaml/README.md` | Parcial | Todos los segmentos incluidos; no el archivo completo. |

## What I checked

- Comparé los segmentos emparejados y su tipo; cada unidad presentada tiene EN y ES. Los saltos de identificadores impiden contar la estructura de los archivos completos.
- Revisé números, negaciones, condiciones, orden y advertencias, incluidas las menciones visibles a la parada y al intervalo de horas.
- Busqué etiquetas de aseguramiento: no se incluyen etiquetas fijas en los segmentos revisados.
- Comparé identificadores, comandos y enlaces visibles; revisé terminología, registro y pasajes lúdicos de los extractos.
- Revisé omisiones dentro de párrafos y elementos, además de los elementos completos.

## Systemic patterns

- Omisiones de información técnica dentro de elementos conservados: `regex-sed` s-b07681da16d0-0094, `tar-gnu` s-3bea0248f462-0088 y `xaml` s-86aa48835075-0034.
- Cifras alteradas en explicaciones y ejemplos: `regex-sed` s-736aa0f5c7eb-0088 y s-f6b3fcde7963-0114; `tar-gnu` s-dc1d24075fb0-0090.

## Top 10 risks

1. F001 — Falta una advertencia sobre ejecución de datos editables por terceros.
2. F002 — Una negación invertida cambia el propósito de `x:Array`.
3. F003 — Una tarjeta de 20 horas se presenta como válida.
4. F004 — La explicación de concatenación usa una suma equivocada.
5. F005 — Cambia el número de expresiones regulares.
6. F006 — Falta el origen del identificador usado en el `INSERT`.
7. F007 — Falta la relación entre orden del documento y contador de programa.
8. F008 — Faltan los destinos de datos de los arreglos portadores.
9. F009 — Falta el enlace al reto.
10. F010 — Falta la consecuencia de omitir `destroy .`.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `src/regex-sed/README.md` | FAIL | Cifras incorrectas y omisión técnica. |
| `src/tar-gnu-weird/README.md` | PASS | Sin defectos identificados en los segmentos incluidos. |
| `src/tar-gnu/README.md` | FAIL | Ejemplo de horas inválido y omisión de reproducibilidad. |
| `src/tcl-weird/README.md` | FAIL | Falta una advertencia de seguridad. |
| `src/tcl/README.md` | PASS-WITH-FIXES | Falta la consecuencia de omitir `destroy .`. |
| `src/xaml/README.md` | FAIL | Negación invertida y varias omisiones. |

## What I could not verify

- Los archivos completos, secciones intermedias, diagramas, bloques de código y salidas que no aparecen en el paquete.
- La existencia de los destinos de enlaces y anclas en el repositorio.
- La ejecución de los programas y las afirmaciones sobre su comportamiento frente al código.
- La regla de 40 y las etiquetas de aseguramiento en pasajes no incluidos.

## Confidence

**Alta** para las diferencias citadas; limitada al contenido proporcionado en el paquete.
