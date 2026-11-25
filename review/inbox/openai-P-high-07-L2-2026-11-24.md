```json
{"juror_model":"OpenAI (model unspecified)","lens":"L2","mode":"packet","packets_or_files_reviewed":["P-high-07"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"lessons/languages/apl.md","segment":"s-0a800cef3e4e-0023","severity":"major","category":"omission","english_excerpt":"The straight entry never assumes it; the weird one sets `⎕IO←0` and relies on it.","spanish_excerpt":"`⎕IO` (origen de los índices) es un ajuste a nivel del lenguaje.","problem":"La traducción omite toda la comparación entre las dos entradas y su dependencia de `⎕IO`.","learner_impact":"El lector no sabe que la entrada rara fija el origen en cero y depende de ese ajuste.","evidence":"La segunda oración inglesa no aparece en el elemento español.","proposed_fix":"Restituir la oración omitida, conservando `⎕IO←0`.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/languages/apl.md","segment":"s-be5d0c8b8af6-0012","severity":"major","category":"link-anchor","english_excerpt":"[README's \"Seeing the glyphs\"](../../src/apl/README.md#seeing-the-glyphs)","spanish_excerpt":"[\"Cómo ver los glifos\" del README](../../src/apl/README-roto.md#seeing-the-glyphs)","problem":"La ruta del enlace cambia de `README.md` a `README-roto.md`.","learner_impact":"El lector puede llegar a un archivo inexistente o distinto del README indicado.","evidence":"Los destinos de los dos enlaces difieren en el nombre del archivo.","proposed_fix":"Restaurar el destino `../../src/apl/README.md#seeing-the-glyphs`.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-dd2a682da5d9-0011","severity":"major","category":"link-anchor","english_excerpt":"[L37-58](../../src/ModernChallenge1/Program.cs#L37-L58)","spanish_excerpt":"[L37-58](../../src/ModernChallenge1/Program.cs#L44-L58)","problem":"El destino empieza en la línea 44, aunque la etiqueta y el original indican la 37.","learner_impact":"El enlace omite el comienzo del inicializador que se pide consultar.","evidence":"El ancla inglesa es `#L37-L58`; la española es `#L44-L58`.","proposed_fix":"Restaurar el ancla `#L37-L58`.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-b944b4e999ac-0077","severity":"major","category":"link-anchor","english_excerpt":"[`main.rs` L19](../../src/RustChallenge1/src/main.rs#L19)","spanish_excerpt":"[`main.rs` L19](../../src/RustChallenge1/src/main.rs#L26)","problem":"El enlace apunta a la línea 26 pese a que su texto y el original indican la 19.","learner_impact":"El lector consulta una línea distinta de la referencia del bucle.","evidence":"El ancla cambia de `#L19` a `#L26`.","proposed_fix":"Restaurar el ancla `#L19`.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/languages/forth.md","segment":"s-458a6d77c79b-0006","severity":"major","category":"link-anchor","english_excerpt":"[`forth/timecards.fs` L34-36](../../src/forth/timecards.fs#L34-L36)","spanish_excerpt":"[`forth/timecards.fs` L34-36](../../src/forth/timecards.fs#L41-L36)","problem":"El enlace cambia el inicio del rango y deja un rango invertido, de la línea 41 a la 36.","learner_impact":"El enlace no señala el fragmento de código descrito por la etiqueta.","evidence":"El original usa `#L34-L36` y la traducción usa `#L41-L36`.","proposed_fix":"Restaurar el ancla `#L34-L36`.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/languages/cobol.md","segment":"s-1e07ee0438c4-0025","severity":"major","category":"protected-token","english_excerpt":"That complaint is what got `ALTER` removed.","spanish_excerpt":"Esa queja es lo que hizo que se eliminara `ALTERs`.","problem":"La instrucción COBOL `ALTER` se convierte en el identificador inexistente `ALTERs` dentro de la explicación.","learner_impact":"El lector puede buscar o atribuir la eliminación a una instrucción distinta.","evidence":"El token entre acentos graves difiere del original y de las demás referencias a `ALTER` del paquete.","proposed_fix":"Cambiar `ALTERs` por `ALTER`.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/goals.md","segment":"s-4bdb2ab684fa-0018","severity":"major","category":"clarity","english_excerpt":"the standard stops short of regex `RS` and `RT`, which are gawk extensions","spanish_excerpt":"el estándar no incluye las expresiones regulares `RS` y `RT`, que son extensiones de gawk","problem":"La redacción española presenta `RS` y `RT` como expresiones regulares. `RT` es una variable que contiene el texto del separador reconocido, no una expresión regular.","learner_impact":"El lector puede creer que debe escribir un patrón en `RT`, en vez de leer de ella el texto coincidente.","evidence":"En gawk, `RS` puede contener un patrón de separador y `RT` recibe el texto que coincide con él.","proposed_fix":"Distinguir el uso de expresiones regulares en `RS` de la variable `RT`.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/languages/awk.md","segment":"s-0bbc74c8ca96-0010","severity":"minor","category":"register","english_excerpt":"See below.","spanish_excerpt":"Mire más abajo.","problem":"El imperativo usa usted, en lugar del registro de tú obligatorio.","learner_impact":"La instrucción rompe el trato uniforme al lector.","evidence":"`Mire` es imperativo de usted; el perfil exige imperativos de tú.","proposed_fix":"Consulta más abajo.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/languages/find.md","segment":"s-e7877eb380cf-0030","severity":"minor","category":"glossary-violation","english_excerpt":"The entry makes it in a scratch folder and removes the folder on exit, even on Ctrl-C.","spanish_excerpt":"La entrada la crea en una carpeta temporal y elimina la carpeta al salir, incluso con Ctrl-C.","problem":"Se usa dos veces `carpeta` para el directorio, término prohibido por el glosario.","learner_impact":"El lector encuentra un sinónimo distinto del término técnico fijado para el mismo concepto.","evidence":"El glosario prescribe `directorio` y prohíbe `carpeta` para directory.","proposed_fix":"Usar `directorio` en ambas referencias.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-6f0b1a39f5c3-0079","severity":"minor","category":"clarity","english_excerpt":"before the production bug that teaches them","spanish_excerpt":"antes de que te lo enseñe un bicho en producción.","problem":"El calco de «bug» como `bicho` no identifica claramente un error de software, especialmente en un libro cuyo título usa «bicho raro» para una persona.","learner_impact":"Un principiante puede no entender que se habla de un fallo en producción.","evidence":"El original identifica un `production bug`; la traducción no incluye `error` ni otro término técnico equivalente.","proposed_fix":"Sustituir `bicho` por una expresión que identifique un error en producción.","confidence":"medium","type":"defect"}
```

## Coverage

| Archivo | Estado | Alcance |
|---|---|---|
| `lessons/goals.md` | Parcial | Todos los segmentos proporcionados; no el archivo completo. |
| `lessons/intro.md` | Parcial | Todos los segmentos proporcionados; no el archivo completo. |
| `lessons/languages/README.md` | Parcial | Todos los segmentos proporcionados; no el archivo completo. |
| `lessons/languages/apl.md` | Parcial | Todos los segmentos proporcionados; no el archivo completo. |
| `lessons/languages/awk.md` | Parcial | Todos los segmentos proporcionados; no el archivo completo. |
| `lessons/languages/cobol.md` | Parcial | Todos los segmentos proporcionados; no el archivo completo. |
| `lessons/languages/csharp-linq-xaml.md` | Parcial | Todos los segmentos proporcionados; no el archivo completo. |
| `lessons/languages/editors.md` | Parcial | Todos los segmentos proporcionados; no el archivo completo. |
| `lessons/languages/find.md` | Parcial | Todos los segmentos proporcionados; no el archivo completo. |
| `lessons/languages/forth.md` | Parcial | Todos los segmentos proporcionados; no el archivo completo. |

## What I checked

- Comparé los segmentos EN y ES en el orden presentado. Los conteos siguientes son de **unidades del paquete**, no de secciones completas de los archivos. Cada celda representa el mismo conteo EN/ES.

| Archivo | Encabezados | Párrafos | Elementos de lista | Filas de tabla | Etiquetas Mermaid | Enlaces Markdown |
|---|---:|---:|---:|---:|---:|---:|
| `goals.md` | 1 | 1 | 0 | 12 | 0 | 1 |
| `intro.md` | 0 | 2 | 0 | 10 | 4 | 5 |
| `languages/README.md` | 0 | 0 | 0 | 15 | 0 | 14 |
| `apl.md` | 0 | 1 | 5 | 0 | 0 | 3 |
| `awk.md` | 0 | 3 | 5 | 6 | 0 | 10 |
| `cobol.md` | 0 | 3 | 4 | 5 | 0 | 15 |
| `csharp-linq-xaml.md` | 0 | 4 | 4 | 21 | 0 | 16 |
| `editors.md` | 0 | 1 | 4 | 6 | 0 | 0 |
| `find.md` | 0 | 3 | 3 | 5 | 0 | 3 |
| `forth.md` | 0 | 2 | 1 | 3 | 0 | 4 |

- No se proporcionan bloques de código, diagramas Mermaid completos ni admoniciones. Los conteos iguales no detectan por sí solos una oración omitida dentro de una unidad: véase F001.
- Revisé números, condiciones, negaciones, términos del glosario, registro y texto visible de las cuatro etiquetas Mermaid incluidas.
- Comparé destinos de enlaces y tokens protegidos entre EN y ES; comprobé también la claridad y la voz juguetona en los pasajes disponibles.

## Systemic patterns

- Hay deriva en destinos de enlaces pese a conservar etiquetas correctas: F003 y F004 en `csharp-linq-xaml.md`, y F005 en `forth.md`.
- Los segmentos no bastan para establecer otros patrones recurrentes con confianza. F008 y F009 son infracciones localizadas de registro y glosario.

## Top 10 risks

1. F001 — Falta la dependencia de `⎕IO` en la entrada APL rara.
2. F002 — El enlace al README de APL cambia de archivo.
3. F005 — El enlace Forth tiene un rango de líneas invertido.
4. F003 — El enlace del inicializador C# excluye las primeras líneas indicadas.
5. F004 — El enlace de Rust señala otra línea.
6. F006 — La instrucción COBOL aparece como `ALTERs`.
7. F007 — La explicación presenta `RT` como expresión regular.
8. F010 — `bicho` puede ocultar que se trata de un error en producción.
9. F009 — `carpeta` contradice el glosario.
10. F008 — Un imperativo cambia de tú a usted.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `lessons/goals.md` | FAIL | Explicación engañosa de `RT` (F007). |
| `lessons/intro.md` | PASS | Sin defectos identificados en los segmentos recibidos. |
| `lessons/languages/README.md` | PASS | Sin defectos identificados en los segmentos recibidos. |
| `lessons/languages/apl.md` | FAIL | Oración omitida y ruta alterada (F001–F002). |
| `lessons/languages/awk.md` | PASS-WITH-FIXES | Imperativo de usted (F008). |
| `lessons/languages/cobol.md` | FAIL | Token de instrucción alterado (F006). |
| `lessons/languages/csharp-linq-xaml.md` | FAIL | Dos anclas alteradas y una expresión ambigua (F003–F004, F010). |
| `lessons/languages/editors.md` | PASS | Sin defectos identificados en los segmentos recibidos. |
| `lessons/languages/find.md` | PASS-WITH-FIXES | Término prohibido por el glosario (F009). |
| `lessons/languages/forth.md` | FAIL | Rango de enlace alterado (F005). |

Los veredictos se limitan a los segmentos del paquete.

## What I could not verify

- Los fragmentos no permiten contar ni comparar las secciones completas, sus contenidos ausentes, bloques de código o diagramas.
- No se proporcionan los archivos de destino: no pude abrir enlaces ni verificar qué contenido hay realmente en las líneas señaladas.
- No se incluyen la especificación completa del reto, las definiciones de garantías, los ejercicios completos, la guía de estudio ni el currículo; no pude auditarlos.
- No se proporciona código ejecutable para comprobar comportamiento u output.

## Confidence

**Media.** La comparación de los segmentos y de sus destinos es directa, pero el paquete es selectivo y no permite verificar archivos completos ni enlaces en el repositorio.
