```json
{"juror_model":"ChatGPT","lens":"L6","mode":"packet","packets_or_files_reviewed":["P-high-07"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"lessons/languages/apl.md","segment":"s-be5d0c8b8af6-0012","severity":"major","category":"link-anchor","english_excerpt":"[README's \"Seeing the glyphs\"](../../src/apl/README.md#seeing-the-glyphs)","spanish_excerpt":"[\"Cómo ver los glifos\" del README](../../src/apl/README-roto.md#seeing-the-glyphs)","problem":"La ruta protegida cambia de `README.md` a `README-roto.md`. El enlace ya no apunta al archivo indicado por el original.","learner_impact":"El lector puede no encontrar las instrucciones para mostrar los glifos de APL.","evidence":"Los destinos difieren en el nombre del archivo; el ancla permanece igual.","proposed_fix":"Restaurar el destino `../../src/apl/README.md#seeing-the-glyphs`.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/languages/apl.md","segment":"s-0a800cef3e4e-0023","severity":"major","category":"omission","english_excerpt":"The straight entry never assumes it; the weird one sets `⎕IO←0` and relies on it.","spanish_excerpt":"`⎕IO` (origen de los índices) es un ajuste a nivel del lenguaje.","problem":"Falta toda la comparación entre las dos entradas y su dependencia de `⎕IO`.","learner_impact":"El lector no sabe que la entrada rara fija el origen en cero y depende de ese valor.","evidence":"La segunda oración inglesa no tiene equivalente en la unidad española.","proposed_fix":"Restituir la comparación completa de las dos entradas.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/goals.md","segment":"s-4bdb2ab684fa-0018","severity":"major","category":"meaning","english_excerpt":"the standard stops short of regex `RS` and `RT`, which are gawk extensions","spanish_excerpt":"el estándar no incluye las expresiones regulares `RS` y `RT`, que son extensiones de gawk","problem":"La traducción presenta tanto `RS` como `RT` como expresiones regulares. `RT` contiene el texto que coincidió con el separador; no es la expresión regular que define el separador.","learner_impact":"El lector puede creer que debe configurar `RT` como patrón regex.","evidence":"En gawk, `RS` puede ser un patrón regex; `RT` recibe la coincidencia de ese patrón.","proposed_fix":"Distinguir el uso de expresiones regulares en `RS` de la variable `RT`, sin llamar expresión regular a esta última.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-dd2a682da5d9-0011","severity":"major","category":"link-anchor","english_excerpt":"[L37-58](../../src/ModernChallenge1/Program.cs#L37-L58)","spanish_excerpt":"[L37-58](../../src/ModernChallenge1/Program.cs#L44-L58)","problem":"El destino empieza en la línea 44 aunque la etiqueta y el original indican la 37.","learner_impact":"El lector llega a un rango que omite el inicio del inicializador anunciado.","evidence":"El ancla cambia de `#L37-L58` a `#L44-L58`.","proposed_fix":"Restaurar el ancla `#L37-L58`.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-b944b4e999ac-0077","severity":"major","category":"link-anchor","english_excerpt":"[`main.rs` L19](../../src/RustChallenge1/src/main.rs#L19)","spanish_excerpt":"[`main.rs` L19](../../src/RustChallenge1/src/main.rs#L26)","problem":"La etiqueta promete la línea 19, pero el enlace lleva a la 26.","learner_impact":"El lector puede llegar a otra parte del programa en lugar del `for` citado.","evidence":"El ancla inglesa es `#L19` y la española es `#L26`.","proposed_fix":"Restaurar el ancla `#L19`.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/languages/forth.md","segment":"s-458a6d77c79b-0006","severity":"major","category":"link-anchor","english_excerpt":"[`forth/timecards.fs` L34-36](../../src/forth/timecards.fs#L34-L36)","spanish_excerpt":"[`forth/timecards.fs` L34-36](../../src/forth/timecards.fs#L41-L36)","problem":"El enlace cambia el inicio del rango de 34 a 41 y deja un rango invertido.","learner_impact":"El lector no llega al rango de código que muestra la etiqueta.","evidence":"`#L41-L36` comienza después de la línea final y difiere de `#L34-L36`.","proposed_fix":"Restaurar el ancla `#L34-L36`.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/languages/cobol.md","segment":"s-1e07ee0438c4-0025","severity":"major","category":"protected-token","english_excerpt":"That complaint is what got `ALTER` removed.","spanish_excerpt":"Esa queja es lo que hizo que se eliminara `ALTERs`.","problem":"El nombre protegido de la instrucción cambia de `ALTER` a `ALTERs`. Es grave porque señala una instrucción distinta e inconsistente con el resto de la explicación.","learner_impact":"El lector puede buscar una instrucción COBOL llamada `ALTERs` o pensar que se eliminó otra característica.","evidence":"El original y las demás referencias de esta unidad de COBOL usan `ALTER`.","proposed_fix":"Sustituir `ALTERs` por `ALTER`.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-04effa219b20-0038","severity":"major","category":"meaning","english_excerpt":"onward is the same demo as nearly all `from`/`where`/`let`/`select`.","spanish_excerpt":"aparece la misma demostración que en casi todos los `from`/`where`/`let`/`select`.","problem":"El original describe la misma demostración escrita casi enteramente con esas cláusulas. El español la compara con demostraciones presentes en casi todos esos elementos.","learner_impact":"El lector no entiende que la versión presentada usa principalmente sintaxis de consulta.","evidence":"«la misma demostración que en casi todos los» convierte las cláusulas en el término de una comparación, en vez de describir cómo se escribe la demostración.","proposed_fix":"Indicar que la misma demostración está escrita casi por completo con `from`/`where`/`let`/`select`.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-31647e0aaf4e-0032","severity":"major","category":"clarity","english_excerpt":"Tuple elements evaluate **left to right**, which sequences the save after every entity is tracked.","spanish_excerpt":"Los elementos de la tupla se evalúan **de izquierda a derecha**. Esto sitúa el guardado después de que se rastrea cada entidad.","problem":"«Después de que se rastrea cada entidad» puede interpretarse como un guardado después de cada entidad, en vez de un guardado cuando todas ya están rastreadas.","learner_impact":"El lector puede imaginar varias llamadas de guardado en lugar de una al final de esa secuencia.","evidence":"La tupla citada contiene una llamada `ctx.SaveChanges()` y el inglés sitúa esa operación después del rastreo de todas las entidades.","proposed_fix":"Precisar que el guardado ocurre después de que todas las entidades estén rastreadas.","confidence":"high","type":"risk"}
{"id":"F010","file":"lessons/languages/awk.md","segment":"s-0bbc74c8ca96-0010","severity":"minor","category":"register","english_excerpt":"See below.","spanish_excerpt":"Mire más abajo.","problem":"En México, España y Argentina, «Mire» es tratamiento de usted; la edición exige tuteo.","learner_impact":"La instrucción cambia de tratamiento respecto del resto del libro.","evidence":"El imperativo de tú correspondiente es «Mira».","proposed_fix":"Mira más abajo.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/languages/find.md","segment":"s-e7877eb380cf-0030","severity":"minor","category":"glossary-violation","english_excerpt":"The entry makes it in a scratch folder and removes the folder on exit, even on Ctrl-C.","spanish_excerpt":"La entrada la crea en una carpeta temporal y elimina la carpeta al salir, incluso con Ctrl-C.","problem":"En México, España y Argentina se entiende «carpeta», pero el glosario exige «directorio» para este concepto y prohíbe «carpeta».","learner_impact":"El lector encuentra dos términos para el mismo concepto técnico.","evidence":"El glosario fija `directory` → «directorio»; aquí aparecen dos usos de «carpeta».","proposed_fix":"Usar «directorio» en ambos lugares.","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-6f0b1a39f5c3-0079","severity":"minor","category":"dialect","english_excerpt":"the production bug that teaches them","spanish_excerpt":"un bicho en producción","problem":"En México, España y Argentina, «bicho» no identifica claramente un error de software. El juego con el título sacrifica la referencia técnica que el inglés comunica mediante «bug».","learner_impact":"El lector puede entender un animal o algo raro en producción, en vez de un fallo del programa.","evidence":"El contexto habla de un fallo de producción que enseña esas lecciones; la traducción no lo nombra.","proposed_fix":"Nombrar el fallo de producción y, si se conserva el juego con «bicho», hacerlo sin ocultar ese significado.","confidence":"medium","type":"defect"}
{"id":"F013","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-04effa219b20-0038","severity":"minor","category":"playfulness","english_excerpt":"Turtles all the way down, on purpose.","spanish_excerpt":"Tortugas hasta el fondo, a propósito.","problem":"La traducción literal de la alusión inglesa a una sucesión interminable de tortugas no explica ni recrea el chiste para quien no conoce esa expresión.","learner_impact":"El lector puede no relacionar la frase con el anidamiento deliberado de consultas.","evidence":"La frase española aparece sin contexto que permita interpretar las tortugas como una cadena de niveles anidados.","proposed_fix":"Recrear el chiste de niveles anidados con una imagen reconocible en español.","confidence":"medium","type":"defect"}
```

## Coverage

Las valoraciones se refieren a los fragmentos del paquete, no a archivos completos.

| Archivo | Estado | Dónde terminó la revisión |
|---|---|---|
| `lessons/goals.md` | Parcial | Todas las unidades suministradas |
| `lessons/intro.md` | Parcial | Todas las unidades suministradas |
| `lessons/languages/README.md` | Parcial | Todas las unidades suministradas |
| `lessons/languages/apl.md` | Parcial | Todas las unidades suministradas |
| `lessons/languages/awk.md` | Parcial | Todas las unidades suministradas |
| `lessons/languages/cobol.md` | Parcial | Todas las unidades suministradas |
| `lessons/languages/csharp-linq-xaml.md` | Parcial | Todas las unidades suministradas |
| `lessons/languages/editors.md` | Parcial | Todas las unidades suministradas |
| `lessons/languages/find.md` | Parcial | Todas las unidades suministradas |
| `lessons/languages/forth.md` | Parcial | Todas las unidades suministradas |

## What I checked

- Comparé los tipos y cantidades de unidades EN/ES: no hay unidades completas sin pareja. Inventario: goals, 1 encabezado, 1 párrafo y 12 filas; intro, 4 etiquetas Mermaid, 10 filas y 2 párrafos; índice de lenguajes, 15 filas; APL, 5 elementos de lista y 1 párrafo; AWK, 3 párrafos, 6 filas y 5 elementos; COBOL, 5 filas, 3 párrafos y 4 elementos; C#, 21 filas, 4 párrafos y 4 elementos; editores, 6 filas, 1 párrafo y 4 elementos; find, 6 filas, 2 párrafos y 3 elementos; Forth, 2 párrafos, 3 filas y 1 elemento.
- Comparé condiciones, negaciones, números y orden temporal de las unidades disponibles, incluida la parada de 41 barras y el rango COBOL `41 THRU 99`. El paquete no contiene la especificación completa de tarjetas.
- Revisé términos del glosario, nombres de instrucciones, rutas, anclas y etiquetas Mermaid visibles.
- Revisé tratamiento, posibles lecturas dialectales en México, España y Argentina, longitud y tono de las unidades suministradas.
- Contrasté las referencias a garantías y comportamiento de implementación que aparecen en los fragmentos; no se suministran las tres definiciones en sus tablas originales.

## Systemic patterns

- **Destinos alterados en enlaces de código:** APL `s-be5d0c8b8af6-0012`, C# `s-dd2a682da5d9-0011` y Forth `s-458a6d77c79b-0006`. También aparece en la referencia Rust `s-b944b4e999ac-0077`.
- **Traducción literal que debilita el efecto o la claridad:** C# `s-04effa219b20-0038` y `s-6f0b1a39f5c3-0079`.

## Top 10 risks

1. F002 — se omite la dependencia de `⎕IO` en la entrada rara.
2. F003 — se presenta `RT` como una expresión regular.
3. F007 — se cambia el nombre de la instrucción COBOL.
4. F001 — se cambia el archivo de destino de las instrucciones de glifos.
5. F006 — se introduce un rango de líneas invertido.
6. F004 — el enlace del inicializador omite el comienzo anunciado.
7. F005 — el enlace de Rust contradice su etiqueta de línea.
8. F008 — se pierde cómo está escrita la demostración LINQ.
9. F009 — la frase permite entender que hay guardados repetidos.
10. F012 — «bicho» puede ocultar que se habla de un fallo de software.

## Per-file verdict

| Archivo | Veredicto | Razón |
|---|---|---|
| `lessons/goals.md` | FAIL | La descripción de `RT` es técnicamente engañosa. |
| `lessons/intro.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/languages/README.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/languages/apl.md` | FAIL | Omisión técnica y ruta alterada. |
| `lessons/languages/awk.md` | PASS-WITH-FIXES | Un imperativo usa usted. |
| `lessons/languages/cobol.md` | FAIL | Se altera el nombre de `ALTER`. |
| `lessons/languages/csharp-linq-xaml.md` | FAIL | Anclas alteradas y problemas de significado y claridad. |
| `lessons/languages/editors.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/languages/find.md` | PASS-WITH-FIXES | «Carpeta» incumple el glosario. |
| `lessons/languages/forth.md` | FAIL | Un enlace contiene un rango de líneas invertido. |

## What I could not verify

- No se suministran los archivos completos, el código fuente ni los destinos de los enlaces; no pude comprobar la existencia física de los archivos ni el contenido de las líneas enlazadas.
- Las unidades son extractos discontinuos: no permiten comparar la estructura completa, todas las filas, diagramas, bloques de código, admoniciones o enlaces de cada archivo.
- No se incluyen las lecciones completas de tarjetas, ejercicios, guía de estudio ni currículo; no pude verificar todas las apariciones de la regla de 40, las garantías o BICHO.
- Las etiquetas Mermaid suministradas no incluyen el diagrama completo ni sus ramas.
- La valoración dialectal es una revisión lingüística, no una prueba con lectores de cada país.

## Confidence

**Media.** Las discrepancias citadas se pueden contrastar directamente, pero el paquete es parcial y no permite verificar código, destinos ni contexto completo.
