```json
{"juror_model":"OpenAI ChatGPT","lens":"L8","mode":"packet","packets_or_files_reviewed":["P-high-07"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"lessons/languages/apl.md","segment":"s-0a800cef3e4e-0023","severity":"major","category":"omission","english_excerpt":"The straight entry never assumes it; the weird one sets `⎕IO←0` and relies on it.","spanish_excerpt":"`⎕IO` (origen de los índices) es un ajuste a nivel del lenguaje.","problem":"Falta la comparación entre las dos entradas y su dependencia de `⎕IO`.","learner_impact":"El lector no sabrá que la entrada rara fija el origen en cero y depende de ese ajuste.","evidence":"La unidad española termina después de definir el ajuste; la segunda oración inglesa no aparece.","proposed_fix":"Añadir la comparación omitida, incluida la asignación exacta `⎕IO←0`.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/languages/apl.md","segment":"s-be5d0c8b8af6-0012","severity":"major","category":"link-anchor","english_excerpt":"[README's \"Seeing the glyphs\"](../../src/apl/README.md#seeing-the-glyphs)","spanish_excerpt":"[\"Cómo ver los glifos\" del README](../../src/apl/README-roto.md#seeing-the-glyphs)","problem":"La ruta del enlace cambia de `README.md` a `README-roto.md`.","learner_impact":"El lector puede no llegar a las instrucciones para visualizar los glifos.","evidence":"El destino español contiene un nombre de archivo distinto del destino inglés protegido.","proposed_fix":"Restaurar la ruta inglesa sin modificar el texto visible traducido.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/languages/cobol.md","segment":"s-1e07ee0438c4-0025","severity":"major","category":"protected-token","english_excerpt":"That complaint is what got `ALTER` removed.","spanish_excerpt":"Esa queja es lo que hizo que se eliminara `ALTERs`.","problem":"El identificador de la sentencia COBOL cambia de `ALTER` a `ALTERs`.","learner_impact":"El lector puede buscar una sentencia inexistente o no relacionarla con el resto de la explicación.","evidence":"Los tokens entre acentos graves difieren por una `s` final.","proposed_fix":"Restaurar `ALTER` en la oración española.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-dd2a682da5d9-0011","severity":"major","category":"link-anchor","english_excerpt":"[L37-58](../../src/ModernChallenge1/Program.cs#L37-L58)","spanish_excerpt":"[L37-58](../../src/ModernChallenge1/Program.cs#L44-L58)","problem":"El enlace conserva la etiqueta L37-58, pero cambia el inicio del ancla a L44.","learner_impact":"El lector que sigue el enlace no llega al comienzo del intervalo anunciado.","evidence":"El destino inglés usa `#L37-L58`; el español usa `#L44-L58`.","proposed_fix":"Restaurar el ancla `#L37-L58`.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-b944b4e999ac-0077","severity":"major","category":"link-anchor","english_excerpt":"[`main.rs` L19](../../src/RustChallenge1/src/main.rs#L19)","spanish_excerpt":"[`main.rs` L19](../../src/RustChallenge1/src/main.rs#L26)","problem":"El ancla apunta a L26 aunque la etiqueta visible y el original indican L19.","learner_impact":"El lector que busca el bucle de Rust llega a otra línea.","evidence":"El destino cambia de `#L19` a `#L26`.","proposed_fix":"Restaurar el ancla `#L19`.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/languages/forth.md","segment":"s-458a6d77c79b-0006","severity":"major","category":"link-anchor","english_excerpt":"[`forth/timecards.fs` L34-36](../../src/forth/timecards.fs#L34-L36)","spanish_excerpt":"[`forth/timecards.fs` L34-36](../../src/forth/timecards.fs#L41-L36)","problem":"El ancla española cambia el comienzo de L34 a L41 y deja un intervalo invertido.","learner_impact":"El lector no puede seguir de forma fiable la referencia a la definición mostrada.","evidence":"La etiqueta dice L34-36, mientras que el destino español dice `#L41-L36`.","proposed_fix":"Restaurar el ancla `#L34-L36`.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-04effa219b20-0038","severity":"major","category":"meaning","english_excerpt":"[`LinqChallenge2/Program.cs` L53](../../src/LinqChallenge2/Program.cs#L53) onward is the same demo as nearly all `from`/`where`/`let`/`select`.","spanish_excerpt":"Desde [`LinqChallenge2/Program.cs` L53](../../src/LinqChallenge2/Program.cs#L53) aparece la misma demostración que en casi todos los `from`/`where`/`let`/`select`.","problem":"El original describe la forma de la demostración: está escrita casi por completo con esas cláusulas. El español la presenta como una comparación con «casi todos los» elementos enumerados.","learner_impact":"El lector pierde la explicación de que la misma demostración se expresa principalmente mediante sintaxis de consulta.","evidence":"«La misma demostración que en casi todos los» no indica que esas cláusulas constituyan casi toda la demostración.","proposed_fix":"Indicar que la misma demostración está escrita casi por completo con `from`/`where`/`let`/`select`.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/languages/awk.md","segment":"s-0bbc74c8ca96-0010","severity":"minor","category":"register","english_excerpt":"See below.","spanish_excerpt":"Mire más abajo.","problem":"El imperativo usa tratamiento de usted, contrario al registro de tú de la edición.","learner_impact":"El cambio de tratamiento rompe la consistencia de las instrucciones.","evidence":"«Mire» es la forma de usted; la edición exige imperativos de tú.","proposed_fix":"Usar «Mira más abajo».","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/languages/find.md","segment":"s-e7877eb380cf-0030","severity":"minor","category":"glossary-violation","english_excerpt":"The entry makes it in a scratch folder and removes the folder on exit, even on Ctrl-C.","spanish_excerpt":"La entrada la crea en una carpeta temporal y elimina la carpeta al salir, incluso con Ctrl-C.","problem":"Se usa «carpeta» para el directorio temporal, aunque el glosario exige «directorio».","learner_impact":"El lector encuentra un sinónimo prohibido para un concepto central de esta lección.","evidence":"La entrada del glosario para «directory» prohíbe «carpeta»; aparece dos veces en la oración.","proposed_fix":"Sustituir ambas menciones por «directorio».","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-6f0b1a39f5c3-0079","severity":"minor","category":"clarity","english_excerpt":"before the production bug that teaches them.","spanish_excerpt":"antes de que te lo enseñe un bicho en producción.","problem":"«Bicho en producción» no identifica con claridad el fallo de software al que se refiere «production bug».","learner_impact":"Un principiante puede no entender qué evento en producción enseñaría esas lecciones.","evidence":"La oración española usa «bicho» sin explicar que se trata de un error del programa.","proposed_fix":"Identificar explícitamente el error en producción, conservando el tono juguetón si es posible.","confidence":"medium","type":"defect"}
```

## Coverage

Se revisaron todas las unidades suministradas; ninguna representa necesariamente el archivo completo.

| Archivo | Estado | Límite de la revisión |
|---|---|---|
| `lessons/goals.md` | Parcial | Solo 14 unidades del paquete. |
| `lessons/intro.md` | Parcial | Solo 16 unidades; el diagrama completo no está disponible. |
| `lessons/languages/README.md` | Parcial | Solo 15 unidades. |
| `lessons/languages/apl.md` | Parcial | Solo 6 unidades. |
| `lessons/languages/awk.md` | Parcial | Solo 14 unidades. |
| `lessons/languages/cobol.md` | Parcial | Solo 12 unidades. |
| `lessons/languages/csharp-linq-xaml.md` | Parcial | Solo 29 unidades. |
| `lessons/languages/editors.md` | Parcial | Solo 11 unidades. |
| `lessons/languages/find.md` | Parcial | Solo 11 unidades. |
| `lessons/languages/forth.md` | Parcial | Solo 6 unidades. |

## What I checked

- Comparé cada par EN/ES suministrado para contenido, condiciones, negaciones, términos, registro y voz.
- Inventarié por archivo las unidades de encabezado, párrafo, lista, tabla y etiquetas Mermaid. Cada unidad tiene su contraparte; F001 señala contenido omitido dentro de una unidad.
- Comparé los enlaces presentes: los conteos EN/ES coinciden por archivo; cuatro destinos cambian, F002 y F004–F006.
- Revisé las referencias numéricas disponibles, incluidos los ejemplos de parada COBOL y `find`. El paquete no contiene la especificación completa de tarjetas.
- Comparé los tokens de código y anclas citados en las unidades. No hay bloques de código completos para una comprobación de comportamiento.
- Busqué referencias a las fases BICHO y su orden: las unidades suministradas no contienen la tabla, el diagrama ni la explicación del acrónimo.
- Revisé las etiquetas Mermaid visibles suministradas; no se incluye el diagrama ni sus ramas completas.

## Systemic patterns

- **Destinos de enlaces alterados:** un nombre de archivo en F002 y tres anclas de línea en F004–F006. Las etiquetas visibles de F004–F006 siguen indicando el destino original.
- Fuera de esos enlaces, los demás hallazgos son aislados en las unidades suministradas.

## Top 10 risks

1. F001 — Omisión de la dependencia de `⎕IO` en APL.
2. F003 — Identificador COBOL protegido modificado.
3. F002 — Ruta cambiada hacia otro README.
4. F006 — Intervalo de líneas Forth invertido.
5. F004 — Enlace C# apunta a un inicio de intervalo distinto.
6. F005 — Enlace Rust apunta a otra línea.
7. F007 — Se pierde la forma de la demostración LINQ.
8. F009 — Término prohibido para directorio.
9. F010 — Referencia poco clara a un fallo en producción.
10. F008 — Imperativo de usted en una edición de tú.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `lessons/goals.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/intro.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/languages/README.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/languages/apl.md` | FAIL | Omisión técnica y ruta modificada. |
| `lessons/languages/awk.md` | PASS-WITH-FIXES | Un imperativo de usted. |
| `lessons/languages/cobol.md` | FAIL | Identificador de sentencia alterado. |
| `lessons/languages/csharp-linq-xaml.md` | FAIL | Dos anclas modificadas y una explicación engañosa. |
| `lessons/languages/editors.md` | PASS | Sin defectos identificados en las unidades suministradas. |
| `lessons/languages/find.md` | PASS-WITH-FIXES | Incumplimiento del glosario. |
| `lessons/languages/forth.md` | FAIL | Ancla de intervalo alterada e invertida. |

Los veredictos se limitan a los extractos, no a los archivos completos.

## What I could not verify

- Coherencia de las cinco fases, semanas, identificadores de ejercicios y explicación recursiva de BICHO: no están en las unidades.
- Regla completa de tarjetas, etiquetas de garantía, trazas y respuestas de ejercicios fuera de los extractos.
- Existencia real de los archivos y comportamiento de los enlaces en el repositorio.
- Ramas y accesibilidad del diagrama Mermaid completo.
- Comportamiento del código: el paquete solo incluye fragmentos citados.

## Confidence

**Alta** para las diferencias textuales y de anclas citadas; limitada para el estado de los archivos completos y para la coherencia curricular, que no aparecen en el paquete.
