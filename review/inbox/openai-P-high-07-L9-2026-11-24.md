```json
{"juror_model":"OpenAI (model name unavailable)","lens":"L9","mode":"packet","packets_or_files_reviewed":["P-high-07"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"lessons/languages/apl.md","segment":"s-be5d0c8b8af6-0012","severity":"major","category":"link-anchor","english_excerpt":"[README's \"Seeing the glyphs\"](../../src/apl/README.md#seeing-the-glyphs)","spanish_excerpt":"[\"Cómo ver los glifos\" del README](../../src/apl/README-roto.md#seeing-the-glyphs)","problem":"El enlace cambia el nombre protegido del archivo de destino. Apunta a otro README, no al señalado por el original.","learner_impact":"Puede impedir que el lector encuentre las instrucciones para mostrar los glifos de APL.","evidence":"El destino inglés usa `README.md`; el español usa `README-roto.md`.","proposed_fix":"Restaurar el destino `../../src/apl/README.md#seeing-the-glyphs`.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/languages/apl.md","segment":"s-0a800cef3e4e-0023","severity":"major","category":"omission","english_excerpt":"The straight entry never assumes it; the weird one sets `⎕IO←0` and relies on it.","spanish_excerpt":"`⎕IO` (origen de los índices) es un ajuste a nivel del lenguaje.","problem":"Falta toda la comparación sobre el uso de `⎕IO` en las dos entradas.","learner_impact":"El lector no sabe que la entrada rara fija el origen en cero y depende de ese ajuste.","evidence":"El segmento español solo conserva la primera oración del original.","proposed_fix":"Añadir que la entrada directa no presupone el ajuste y que la rara fija `⎕IO←0` y depende de él.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/languages/cobol.md","segment":"s-1e07ee0438c4-0025","severity":"major","category":"protected-token","english_excerpt":"That complaint is what got `ALTER` removed.","spanish_excerpt":"Esa queja es lo que hizo que se eliminara `ALTERs`.","problem":"Se cambió el identificador COBOL `ALTER` por `ALTERs`. Se clasifica como major porque altera el nombre de la instrucción en la explicación, aunque no se muestra código modificado.","learner_impact":"El lector puede buscar una instrucción inexistente o no relacionar la afirmación con `ALTER`.","evidence":"El identificador del original termina en `R`; el español añade una `s` dentro del código.","proposed_fix":"Cambiar `ALTERs` por `ALTER`.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/goals.md","segment":"s-4bdb2ab684fa-0018","severity":"major","category":"meaning","english_excerpt":"the standard stops short of regex `RS` and `RT`, which are gawk extensions","spanish_excerpt":"el estándar no incluye las expresiones regulares `RS` y `RT`, que son extensiones de gawk","problem":"La traducción llama expresiones regulares a `RS` y `RT`. En particular, `RT` es una variable que contiene el terminador de registro reconocido, no una expresión regular.","learner_impact":"El lector puede confundir la configuración del separador con la variable que devuelve el terminador coincidente.","evidence":"La extensión es el uso de una expresión regular en `RS`, junto con la variable `RT`; no dos expresiones regulares llamadas `RS` y `RT`.","proposed_fix":"Distinguir el uso de expresiones regulares en `RS` de la variable `RT`.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/languages/forth.md","segment":"s-458a6d77c79b-0006","severity":"major","category":"link-anchor","english_excerpt":"[`forth/timecards.fs` L34-36](../../src/forth/timecards.fs#L34-L36)","spanish_excerpt":"[`forth/timecards.fs` L34-36](../../src/forth/timecards.fs#L41-L36)","problem":"El ancla cambia el inicio del intervalo y queda invertida, aunque el texto visible sigue indicando L34-36.","learner_impact":"El enlace no señala el intervalo de código prometido.","evidence":"El destino pasa de `#L34-L36` a `#L41-L36`.","proposed_fix":"Restaurar el ancla `#L34-L36`.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-dd2a682da5d9-0011","severity":"major","category":"link-anchor","english_excerpt":"[L37-58](../../src/ModernChallenge1/Program.cs#L37-L58)","spanish_excerpt":"[L37-58](../../src/ModernChallenge1/Program.cs#L44-L58)","problem":"El destino comienza siete líneas después del intervalo indicado por el texto visible y el original.","learner_impact":"El lector puede perder el inicio del inicializador que se le pide consultar.","evidence":"El ancla española es `#L44-L58`, no `#L37-L58`.","proposed_fix":"Restaurar el ancla `#L37-L58`.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-b944b4e999ac-0077","severity":"major","category":"link-anchor","english_excerpt":"[`main.rs` L19](../../src/RustChallenge1/src/main.rs#L19)","spanish_excerpt":"[`main.rs` L19](../../src/RustChallenge1/src/main.rs#L26)","problem":"El enlace anuncia la línea 19, pero apunta a la 26.","learner_impact":"El lector llega a una línea distinta de la referencia para el `for` de Rust.","evidence":"El ancla cambió de `#L19` a `#L26`.","proposed_fix":"Restaurar el ancla `#L19`.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-04effa219b20-0038","severity":"major","category":"meaning","english_excerpt":"onward is the same demo as nearly all `from`/`where`/`let`/`select`.","spanish_excerpt":"aparece la misma demostración que en casi todos los `from`/`where`/`let`/`select`.","problem":"El original dice que la misma demostración está expresada casi por completo con esas cláusulas; el español parece compararla con demostraciones que aparecen en otras cláusulas.","learner_impact":"El lector puede no entender que se trata de la misma demostración reescrita principalmente con sintaxis de consulta.","evidence":"El español introduce la relación comparativa \"la misma demostración que en\", ausente de ese sentido del original.","proposed_fix":"Indicar que la misma demostración se expresa casi por completo mediante `from`/`where`/`let`/`select`.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-31647e0aaf4e-0032","severity":"major","category":"clarity","english_excerpt":"which sequences the save after every entity is tracked.","spanish_excerpt":"Esto sitúa el guardado después de que se rastrea cada entidad.","problem":"La frase española puede leerse como un guardado después de cada entidad, en vez de un guardado una vez rastreadas todas. Es major por el posible cambio en la secuencia técnica que el lector infiere.","learner_impact":"Puede esperar varios guardados intercalados con el rastreo.","evidence":"La expresión \"después de que se rastrea cada entidad\" admite una lectura distributiva; el original sitúa el guardado después del rastreo de todas.","proposed_fix":"Precisar que el guardado ocurre después de que todas las entidades estén rastreadas.","confidence":"medium","type":"risk"}
{"id":"F010","file":"lessons/languages/awk.md","segment":"s-0bbc74c8ca96-0010","severity":"minor","category":"register","english_excerpt":"See below.","spanish_excerpt":"Mire más abajo.","problem":"El imperativo usa usted, contrario al registro de tú de la edición.","learner_impact":"El tratamiento cambia dentro de la lección.","evidence":"\"Mire\" es imperativo de usted; la edición exige imperativos de tú.","proposed_fix":"Mira más abajo.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/languages/find.md","segment":"s-e7877eb380cf-0030","severity":"minor","category":"glossary-violation","english_excerpt":"The entry makes it in a scratch folder and removes the folder on exit, even on Ctrl-C.","spanish_excerpt":"La entrada la crea en una carpeta temporal y elimina la carpeta al salir, incluso con Ctrl-C.","problem":"La explicación del directorio temporal usa dos veces \"carpeta\", término prohibido para directory por el glosario.","learner_impact":"El lector encuentra dos nombres para el mismo concepto de sistema de archivos.","evidence":"El glosario exige \"directorio\" y prohíbe \"carpeta\".","proposed_fix":"Usar \"directorio temporal\" y \"directorio\".","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-6f0b1a39f5c3-0079","severity":"minor","category":"playfulness","english_excerpt":"before the production bug that teaches them.","spanish_excerpt":"antes de que te lo enseñe un bicho en producción.","problem":"La traducción literal de \"bug\" como \"bicho\" no comunica claramente que se trata de un fallo de software; la broma pierde su anclaje técnico.","learner_impact":"El lector puede no captar que el aprendizaje llegaría demasiado tarde, a través de un fallo en producción.","evidence":"En el contexto inglés, \"production bug\" designa un fallo del programa; \"bicho en producción\" sugiere literalmente un animal.","proposed_fix":"Conservar la advertencia sobre un fallo en producción y buscar un giro juguetón que no oscurezca su significado.","confidence":"high","type":"defect"}
```

## Coverage

Se revisaron completos los **fragmentos suministrados**, no los archivos completos.

| Archivo | Estado | Límite de la revisión |
|---|---|---|
| `lessons/goals.md` | Revisado completamente | Solo unidades del paquete |
| `lessons/intro.md` | Revisado completamente | Solo unidades del paquete |
| `lessons/languages/README.md` | Revisado completamente | Solo unidades del paquete |
| `lessons/languages/apl.md` | Revisado completamente | Solo unidades del paquete |
| `lessons/languages/awk.md` | Revisado completamente | Solo unidades del paquete |
| `lessons/languages/cobol.md` | Revisado completamente | Solo unidades del paquete |
| `lessons/languages/csharp-linq-xaml.md` | Revisado completamente | Solo unidades del paquete |
| `lessons/languages/editors.md` | Revisado completamente | Solo unidades del paquete |
| `lessons/languages/find.md` | Revisado completamente | Solo unidades del paquete |
| `lessons/languages/forth.md` | Revisado completamente | Solo unidades del paquete |

## What I checked

- Inventario EN/ES de las unidades: `goals` 1 encabezado, 1 párrafo, 12 filas y 1 enlace; `intro` 4 etiquetas Mermaid, 2 párrafos, 10 filas y 5 enlaces; índice de lenguajes 15 filas y 14 enlaces.
- Inventario restante EN/ES: APL 5 ítems, 1 párrafo y 3 enlaces; AWK 5 ítems, 3 párrafos, 6 filas y 10 enlaces; COBOL 4 ítems, 3 párrafos, 5 filas y 15 enlaces; C# 4 ítems, 4 párrafos, 21 filas y 16 enlaces; editores 4 ítems, 1 párrafo y 6 filas; find 3 ítems, 3 párrafos, 5 filas y 3 enlaces; Forth 1 ítem, 2 párrafos, 3 filas y 4 enlaces. Las cantidades coinciden entre idiomas; los destinos alterados se detallan en los hallazgos.
- No se suministraron bloques de código completos, diagramas Mermaid completos ni admoniciones. Las cuatro etiquetas Mermaid disponibles se compararon individualmente.
- Comparé condiciones, negaciones, cantidades y orden temporal disponibles, incluidos `41 THRU 99`, las 41 barras y las advertencias de AWK sobre `/dev/urandom`.
- Revisé identificadores, rutas y anclas visibles; terminología del glosario; registro; frases descriptivas frente al límite de 29 palabras; y las bromas disponibles.
- Revisé las advertencias visibles sobre fallo silencioso, limpieza de directorios, dependencias de implementación y comportamiento modificable.

## Systemic patterns

- Anclas de líneas alteradas mientras el texto visible conserva el intervalo original: F005, F006 y F007.
- Referencias protegidas modificadas en la traducción: el archivo de F001 y el identificador de F003.
- Explicaciones técnicas que pierden precisión al traducirse: F004, F008 y F009.

## Top 10 risks

1. F001 — El enlace de accesibilidad de glifos apunta a otro archivo.
2. F002 — Se omite la dependencia de `⎕IO` en la entrada rara.
3. F003 — Se cambia el nombre de la instrucción `ALTER`.
4. F004 — Se presenta `RT` como una expresión regular.
5. F005 — El intervalo enlazado de Forth queda invertido.
6. F006 — El enlace del inicializador omite el comienzo del intervalo.
7. F007 — El enlace de Rust apunta a otra línea.
8. F008 — Se oscurece cómo está escrita la demostración LINQ.
9. F009 — La secuencia de rastreo y guardado admite una lectura equivocada.
10. F012 — La broma sobre un fallo en producción pierde claridad técnica.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `lessons/goals.md` | FAIL | Explicación incorrecta de `RS` y `RT`. |
| `lessons/intro.md` | PASS | Sin defectos detectados en las unidades suministradas. |
| `lessons/languages/README.md` | PASS | Sin defectos detectados en las unidades suministradas. |
| `lessons/languages/apl.md` | FAIL | Destino cambiado y explicación omitida. |
| `lessons/languages/awk.md` | PASS-WITH-FIXES | Desliz de registro. |
| `lessons/languages/cobol.md` | FAIL | Identificador COBOL alterado. |
| `lessons/languages/csharp-linq-xaml.md` | FAIL | Dos anclas cambiadas y problemas de explicación. |
| `lessons/languages/editors.md` | PASS | Sin defectos detectados en las unidades suministradas. |
| `lessons/languages/find.md` | PASS-WITH-FIXES | Término prohibido por el glosario. |
| `lessons/languages/forth.md` | FAIL | Ancla de líneas alterada e invertida. |

## What I could not verify

- No se suministró el repositorio: no pude abrir los destinos ni comprobar que las líneas citadas contienen el código descrito.
- No se suministró la especificación completa de tarjetas, los diagramas completos, las etiquetas de garantía, el currículo ni la guía de estudio.
- Los veredictos se limitan a las unidades del paquete; no establecen la integridad estructural de los archivos completos.
- No ejecuté los programas ni comprobé las afirmaciones de comportamiento frente a las implementaciones.

## Confidence

**Media-alta.** Las diferencias de rutas, identificadores y contenido omitido son directas; la revisión de comportamiento y estructura completa está limitada por los fragmentos disponibles.
