```json
{"juror_model":"gpt-6.1-terra","lens":"L3","mode":"packet","packets_or_files_reviewed":["P-normal-16"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"src/tcl-weird/README.md","segment":"s-9af3618d16e7-0069","severity":"critical","category":"safety-warning","english_excerpt":"Here the table is built by the program itself in memory; this is not a pattern for data other people can edit.","spanish_excerpt":"Aquí el propio programa arma la tabla en memoria.","problem":"Se omite la advertencia de no usar este patrón con datos editables por otras personas.","learner_impact":"El lector podría ejecutar como código contenido que controla otra persona.","evidence":"El párrafo indica que `unknown` ejecuta cualquier texto de la tabla; falta la restricción de confianza.","proposed_fix":"Añade: «Este patrón no es adecuado para datos que otras personas pueden editar».","confidence":"high","type":"defect"}
{"id":"F002","file":"src/xaml/README.md","segment":"s-4405d39466fc-0035","severity":"critical","category":"modal-logic","english_excerpt":"The call is passed through an `x:Array` so that XAML does not try to unwrap it first.","spanish_excerpt":"La llamada pasa por un `x:Array` para que XAML intente desenvolverla primero.","problem":"Se elimina la negación y se invierte el propósito del arreglo.","learner_impact":"El lector creerá que el arreglo provoca el desenvolvimiento que en realidad evita.","evidence":"El inglés dice «does not try»; el español dice «intente».","proposed_fix":"La llamada pasa por un `x:Array` para que XAML no intente desenvolverla primero.","confidence":"high","type":"defect"}
{"id":"F003","file":"src/tar-gnu/README.md","segment":"s-dc1d24075fb0-0090","severity":"critical","category":"number-operator","english_excerpt":"The shortest legal run is three cards (19 + 19 + 19).","spanish_excerpt":"La ejecución válida más corta tiene tres tarjetas (20 + 19 + 19).","problem":"El ejemplo cambia 19 por 20 horas y presenta como válida una tarjeta fuera del intervalo permitido.","learner_impact":"El lector puede creer que una tarjeta de 20 horas es conforme.","evidence":"Las reglas de la edición limitan cada tarjeta a 10–19 horas enteras.","proposed_fix":"La ejecución válida más corta tiene tres tarjetas (19 + 19 + 19).","confidence":"high","type":"defect"}
{"id":"F004","file":"src/regex-sed/README.md","segment":"s-736aa0f5c7eb-0088","severity":"major","category":"number-operator","english_excerpt":"Nothing ever adds 10 to 4.","spanish_excerpt":"El programa nunca suma 11 a 4.","problem":"La traducción cambia el número cuyo uso aritmético se niega.","learner_impact":"El lector pierde el contraste entre concatenar los dígitos para formar 14 y sumar 10 más 4.","evidence":"El inglés niega la suma 10 + 4; el español niega 11 + 4.","proposed_fix":"El programa nunca suma 10 a 4.","confidence":"high","type":"defect"}
{"id":"F005","file":"src/regex-sed/README.md","segment":"s-f6b3fcde7963-0114","severity":"major","category":"number-operator","english_excerpt":"the baffling part is that 137 of them in a row book one timecard.","spanish_excerpt":"Lo desconcertante es que hacen falta 136 seguidas para registrar una tarjeta de horas.","problem":"La cantidad de expresiones regulares cambia de 137 a 136.","learner_impact":"El lector recibe un recuento incorrecto del mecanismo.","evidence":"137 en inglés no coincide con 136 en español.","proposed_fix":"Lo desconcertante es que hacen falta 137 seguidas para registrar una tarjeta de horas.","confidence":"high","type":"defect"}
{"id":"F006","file":"src/regex-sed/README.md","segment":"s-b07681da16d0-0094","severity":"major","category":"omission","english_excerpt":"The row still has the total in tally marks, and the run id is tucked on after a newline for later:","spanish_excerpt":"La fila conserva el total en marcas de conteo.","problem":"Se omite que el identificador de ejecución queda después de un salto de línea para usarlo más adelante.","learner_impact":"El lector no puede seguir de dónde sale el identificador usado después para construir el `INSERT`.","evidence":"El segmento s-74ca54a95c44-0101 usa el id después del salto de línea; este paso ya no explica cómo llegó allí.","proposed_fix":"Añade que el id de ejecución se guarda después de un salto de línea para usarlo más adelante.","confidence":"high","type":"defect"}
{"id":"F007","file":"src/xaml/README.md","segment":"s-86aa48835075-0034","severity":"major","category":"omission","english_excerpt":"Document order becomes the program counter.","spanish_excerpt":"Se activa en cuanto el analizador lo procesa.","problem":"Falta la explicación de que el orden del documento funciona como contador de programa.","learner_impact":"El lector pierde una pieza central de la explicación del flujo de control.","evidence":"La oración inglesa no tiene equivalente en el elemento español.","proposed_fix":"Añade: «El orden del documento se convierte en el contador de programa».","confidence":"high","type":"defect"}
{"id":"F008","file":"src/xaml/README.md","segment":"s-3dce06550184-0036","severity":"major","category":"omission","english_excerpt":"That is how a random number travels from `Random.Next` into a SQL parameter, an XML element, or an EF Core entity.","spanish_excerpt":"La siguiente llamada lee el arreglo.","problem":"Se omiten los destinos concretos del número aleatorio y su conexión con el arreglo portador.","learner_impact":"El lector no ve cómo el mecanismo transporta valores a SQL, XML o EF Core.","evidence":"La oración inglesa enumera tres destinos; ninguno aparece en el elemento español.","proposed_fix":"Añade la explicación del recorrido desde `Random.Next` hasta los tres destinos.","confidence":"high","type":"defect"}
{"id":"F009","file":"src/xaml/README.md","segment":"s-d93d79683716-0048","severity":"major","category":"omission","english_excerpt":"and [`CHALLENGE.md`](../../CHALLENGE.md) if you want to write your own.","spanish_excerpt":"Consulta el [README de la raíz del repositorio](../../README.md) para comparar esta entrada con las demás.","problem":"Se omite el enlace al reto para quienes quieran escribir su propia entrada.","learner_impact":"El lector pierde el acceso contextual a las instrucciones del reto.","evidence":"El párrafo inglés tiene dos enlaces y el español solo uno.","proposed_fix":"Restituye el enlace a [`CHALLENGE.md`](../../CHALLENGE.md) y su propósito.","confidence":"high","type":"defect"}
{"id":"F010","file":"src/tcl/README.md","segment":"s-4688a407b2fc-0042","severity":"major","category":"omission","english_excerpt":"without it the process hangs (this showed up under `xvfb-run`).","spanish_excerpt":"Por eso `showWindow` termina con `destroy .`.","problem":"Se omiten la consecuencia de no destruir la ventana y el contexto en que se observó.","learner_impact":"El lector puede no reconocer por qué el proceso queda bloqueado, especialmente bajo `xvfb-run`.","evidence":"El inglés advierte que el proceso se bloquea sin esa llamada; el español no lo dice.","proposed_fix":"Añade que sin esa llamada el proceso queda bloqueado y que se observó con `xvfb-run`.","confidence":"high","type":"defect"}
{"id":"F011","file":"src/tar-gnu/README.md","segment":"s-3bea0248f462-0088","severity":"major","category":"omission","english_excerpt":"That keeps the bytes reproducible.","spanish_excerpt":"Un archivo pax también agrega `TAR_ATIME` y `TAR_CTIME`, así que esta entrada escribe archivos `ustar`.","problem":"Se omite el motivo de reproducibilidad de los bytes para elegir `ustar`.","learner_impact":"El lector ve la elección del formato sin saber qué propiedad pretende conservar.","evidence":"La última oración inglesa no tiene equivalente español.","proposed_fix":"Añade: «Así se mantiene la reproducibilidad de los bytes».","confidence":"high","type":"defect"}
{"id":"F012","file":"src/tar-gnu/README.md","segment":"s-57c0fe3891ab-0091","severity":"major","category":"playfulness","english_excerpt":"**SQLite is plumbing.**","spanish_excerpt":"**SQLite se encarga de cómo viaja el dato.**","problem":"Puntuación 2/5: la metáfora es confusa y atribuye a SQLite el transporte del dato, en vez de presentarlo como infraestructura del programa.","learner_impact":"El lector puede creer que el papel principal de SQLite aquí es transportar datos, aunque el texto explica su papel en la suma.","evidence":"El inglés usa «plumbing» como metáfora de infraestructura; el español la reduce a la forma en que viaja el dato.","proposed_fix":"**SQLite hace de tubería interna.**","confidence":"medium","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Alcance |
|---|---|---|
| Edition facts y glosario | Revisados íntegramente | Reglas aplicables al paquete |
| `src/regex-sed/README.md` | Revisado parcialmente | Todos los fragmentos suministrados; no el archivo completo |
| `src/tar-gnu-weird/README.md` | Revisado parcialmente | Todos los fragmentos suministrados; no el archivo completo |
| `src/tar-gnu/README.md` | Revisado parcialmente | Todos los fragmentos suministrados; no el archivo completo |
| `src/tcl-weird/README.md` | Revisado parcialmente | Todos los fragmentos suministrados; no el archivo completo |
| `src/tcl/README.md` | Revisado parcialmente | Todos los fragmentos suministrados; no el archivo completo |
| `src/xaml/README.md` | Revisado parcialmente | Todos los fragmentos suministrados; no el archivo completo |

## What I checked

- Comparé las unidades EN y ES suministradas, incluidas cifras, negaciones, condiciones y advertencias.
- Revisé la estructura dentro de cada unidad y los enlaces visibles; no inferí contenido ausente entre segmentos.
- Contrasté los ejemplos de tarjetas con el intervalo de horas y la regla de parada de la edición.
- Revisé las explicaciones de control, estado, llamadas y seguridad, así como términos del glosario.
- Revisé las formulaciones juguetonas visibles. No se proporcionó el registro de humor anunciado por la lente.

## Systemic patterns

- Omisiones dentro de elementos presentes: datos necesarios para seguir el estado en `regex-sed` s-b07681da16d0-0094 y mecanismos en XAML s-86aa48835075-0034 y s-3dce06550184-0036.
- Cambios de cifras: `regex-sed` s-736aa0f5c7eb-0088 y s-f6b3fcde7963-0114; `tar-gnu` s-dc1d24075fb0-0090.

## Top 10 risks

1. F001 — Falta la advertencia sobre ejecutar datos editables por terceros.
2. F002 — Se invierte la finalidad de `x:Array`.
3. F003 — Se presenta una tarjeta de 20 horas como válida.
4. F004 — Se altera la explicación de 10 + 4.
5. F005 — Recuento incorrecto de expresiones regulares.
6. F006 — Falta el origen del id usado en el `INSERT`.
7. F007 — Falta la relación entre orden del documento y contador de programa.
8. F008 — Falta el recorrido del valor aleatorio.
9. F009 — Falta el enlace al reto.
10. F010 — Falta la advertencia de bloqueo del proceso.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `src/regex-sed/README.md` | FAIL | Cifras alteradas y omisión en la traza. |
| `src/tar-gnu-weird/README.md` | PASS | No detecté defectos en los fragmentos revisados. |
| `src/tar-gnu/README.md` | FAIL | Ejemplo de horas inválido y otras pérdidas de explicación. |
| `src/tcl-weird/README.md` | FAIL | Falta una advertencia de confianza esencial. |
| `src/tcl/README.md` | PASS-WITH-FIXES | Se omite la consecuencia de no cerrar Tk. |
| `src/xaml/README.md` | FAIL | Negación invertida y varias omisiones. |

## What I could not verify

- Los archivos completos, el código, las salidas, los diagramas y las secciones omitidas del paquete.
- Los destinos reales de los enlaces y el comportamiento ejecutable.
- La revisión cruzada de fases, garantías y regla de 40 en archivos no suministrados.
- Las bromas y notas del registro de humor anunciado, que no aparece en el paquete.

## Confidence

**Alta** en los defectos citados: se comprueban directamente contra las unidades bilingües y las reglas suministradas. La cobertura de cada archivo completo es limitada.
