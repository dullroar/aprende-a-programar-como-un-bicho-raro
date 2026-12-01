```json
{"juror_model":"ChatGPT","lens":"L1","mode":"packet","packets_or_files_reviewed":["P-high-07"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"lessons/languages/apl.md","segment":"s-0a800cef3e4e-0023","severity":"major","category":"omission","english_excerpt":"The straight entry never assumes it; the weird one sets `⎕IO←0` and relies on it.","spanish_excerpt":"`⎕IO` (origen de los índices) es un ajuste a nivel del lenguaje.","problem":"La traducción omite cómo tratan `⎕IO` ambas entradas, incluida la asignación de la versión rara.","learner_impact":"El lector no sabrá que la versión rara fija el origen en cero y depende de ese ajuste.","evidence":"La segunda oración inglesa no tiene correspondencia en la unidad española.","proposed_fix":"Restaurar la comparación y la asignación exacta `⎕IO←0`.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/languages/apl.md","segment":"s-be5d0c8b8af6-0012","severity":"major","category":"link-anchor","english_excerpt":"[README's \"Seeing the glyphs\"](../../src/apl/README.md#seeing-the-glyphs)","spanish_excerpt":"[\"Cómo ver los glifos\" del README](../../src/apl/README-roto.md#seeing-the-glyphs)","problem":"La ruta del enlace cambió de `README.md` a `README-roto.md`.","learner_impact":"El lector puede perder el acceso a las instrucciones para mostrar los glifos.","evidence":"Los destinos difieren en el nombre del archivo; el paquete no incluye el destino español.","proposed_fix":"Restaurar el destino inglés exacto.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/languages/forth.md","segment":"s-458a6d77c79b-0006","severity":"major","category":"link-anchor","english_excerpt":"[`forth/timecards.fs` L34-36](../../src/forth/timecards.fs#L34-L36)","spanish_excerpt":"[`forth/timecards.fs` L34-36](../../src/forth/timecards.fs#L41-L36)","problem":"El enlace español altera el inicio del rango y deja un rango invertido.","learner_impact":"El lector no llega al fragmento de líneas anunciado sobre las categorías.","evidence":"El texto visible dice L34-36, pero el destino dice L41-L36.","proposed_fix":"Restaurar `#L34-L36`.","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-dd2a682da5d9-0011","severity":"major","category":"link-anchor","english_excerpt":"[L37-58](../../src/ModernChallenge1/Program.cs#L37-L58)","spanish_excerpt":"[L37-58](../../src/ModernChallenge1/Program.cs#L44-L58)","problem":"El ancla española empieza siete líneas después de lo indicado y de lo enlazado en inglés.","learner_impact":"El lector puede pasar por alto el comienzo del inicializador.","evidence":"La etiqueta visible conserva L37-58, mientras que el destino empieza en L44.","proposed_fix":"Restaurar `#L37-L58`.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-b944b4e999ac-0077","severity":"major","category":"link-anchor","english_excerpt":"[`main.rs` L19](../../src/RustChallenge1/src/main.rs#L19)","spanish_excerpt":"[`main.rs` L19](../../src/RustChallenge1/src/main.rs#L26)","problem":"El ancla española apunta a otra línea pese a conservar la etiqueta L19.","learner_impact":"El lector puede inspeccionar una línea distinta del bucle de Rust citado.","evidence":"El destino cambia de `#L19` a `#L26`.","proposed_fix":"Restaurar `#L19`.","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/languages/cobol.md","segment":"s-1e07ee0438c4-0025","severity":"major","category":"protected-token","english_excerpt":"That complaint is what got `ALTER` removed.","spanish_excerpt":"Esa queja es lo que hizo que se eliminara `ALTERs`.","problem":"El nombre protegido de la instrucción cambia de `ALTER` a `ALTERs`.","learner_impact":"El lector puede buscar o intentar identificar una instrucción con un nombre incorrecto.","evidence":"El token citado en la explicación inglesa es `ALTER`, no `ALTERs`.","proposed_fix":"Restaurar `ALTER`.","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/goals.md","segment":"s-4bdb2ab684fa-0018","severity":"major","category":"meaning","english_excerpt":"the standard stops short of regex `RS` and `RT`, which are gawk extensions","spanish_excerpt":"el estándar no incluye las expresiones regulares `RS` y `RT`, que son extensiones de gawk","problem":"La traducción llama expresiones regulares tanto a `RS` como a `RT`. `RT` contiene el texto del separador que coincidió; no es una expresión regular.","learner_impact":"El lector puede creer que debe usar `RT` como patrón en vez de examinar la coincidencia almacenada.","evidence":"La formulación española agrupa ambos identificadores bajo \"las expresiones regulares\".","proposed_fix":"Distinguir el uso de expresiones regulares en `RS` de la variable `RT`.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/languages/csharp-linq-xaml.md","segment":"s-04effa219b20-0038","severity":"major","category":"meaning","english_excerpt":"onward is the same demo as nearly all `from`/`where`/`let`/`select`.","spanish_excerpt":"aparece la misma demostración que en casi todos los `from`/`where`/`let`/`select`.","problem":"El inglés describe la misma demostración escrita casi enteramente con esas formas de consulta. El español dice que la demostración aparece en casi todos los `from`/`where`/`let`/`select`.","learner_impact":"El lector no entiende qué distingue la segunda demostración ni cómo está escrita.","evidence":"\"que en casi todos los\" convierte las formas de consulta en lugares de comparación, no en la composición de la demostración.","proposed_fix":"Indicar que la misma demostración está escrita casi por completo con esas formas de consulta.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/languages/find.md","segment":"s-b15a84690178-0006","severity":"major","category":"clarity","english_excerpt":"`-exec` returns the program's exit status","spanish_excerpt":"`-exec` devuelve el estado de salida del programa","problem":"La afirmación es fiel al inglés, pero presenta `-exec` como si devolviera el estado numérico del programa. Como predicado de `find`, su resultado es verdadero o falso según el éxito del comando.","learner_impact":"El lector puede confundir el estado 0 de éxito con un valor booleano falso o esperar que el predicado exponga otros códigos numéricos.","evidence":"El propio texto siguiente describe cómo un `mkdir` fallido hace falsa la cadena `-a`.","proposed_fix":"Explicar que el predicado es verdadero cuando el comando termina con éxito y falso cuando falla.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/languages/awk.md","segment":"s-0bbc74c8ca96-0010","severity":"minor","category":"register","english_excerpt":"See below.","spanish_excerpt":"Mire más abajo.","problem":"El imperativo usa tratamiento de usted, contrario al registro de tú de la edición.","learner_impact":"El cambio de tratamiento rompe la consistencia de la instrucción.","evidence":"`Mire` es la forma imperativa de usted.","proposed_fix":"Mira más abajo.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/languages/find.md","segment":"s-e7877eb380cf-0030","severity":"minor","category":"glossary-violation","english_excerpt":"The entry makes it in a scratch folder and removes the folder on exit, even on Ctrl-C.","spanish_excerpt":"La entrada la crea en una carpeta temporal y elimina la carpeta al salir, incluso con Ctrl-C.","problem":"El glosario exige `directorio` y prohíbe `carpeta` para este concepto.","learner_impact":"El lector encuentra un sinónimo prohibido para el directorio temporal.","evidence":"La unidad usa `carpeta` dos veces; el glosario vincula directory con `directorio`.","proposed_fix":"Sustituir ambas apariciones de `carpeta` por `directorio`.","confidence":"high","type":"defect"}
{"id":"F012","file":"lessons/languages/awk.md","segment":"s-ad15404e2535-0048","severity":"minor","category":"style-profile","english_excerpt":"The first is what a script author writes; the second is what the original design was for, aimed at a stream it was never meant to read.","spanish_excerpt":"La primera es lo que escribe el autor de un script, y la segunda es para lo que se diseñó awk originalmente, apuntada a un flujo que nunca estuvo pensado para leer.","problem":"La oración descriptiva supera el límite de 29 palabras y deja poco claro a qué se refiere `apuntada`.","learner_impact":"Al comparar las entradas, el lector debe reconstruir la relación entre la segunda entrada, awk y el flujo.","evidence":"La oración española tiene 32 palabras separadas por espacios.","proposed_fix":"Dividir la comparación en oraciones más cortas y explicitar el referente de `apuntada`.","confidence":"high","type":"defect"}
```

## Coverage

Los recuentos son de unidades suministradas, no de archivos completos.

| Archivo o paquete | Estado | Recuento EN / ES |
|---|---|---|
| `lessons/goals.md` | Revisado completamente en el paquete | 14 / 14 |
| `lessons/intro.md` | Revisado completamente en el paquete | 16 / 16 |
| `lessons/languages/README.md` | Revisado completamente en el paquete | 15 / 15 |
| `lessons/languages/apl.md` | Revisado completamente en el paquete | 6 / 6 |
| `lessons/languages/awk.md` | Revisado completamente en el paquete | 14 / 14 |
| `lessons/languages/cobol.md` | Revisado completamente en el paquete | 12 / 12 |
| `lessons/languages/csharp-linq-xaml.md` | Revisado completamente en el paquete | 29 / 29 |
| `lessons/languages/editors.md` | Revisado completamente en el paquete | 11 / 11 |
| `lessons/languages/find.md` | Revisado completamente en el paquete | 11 / 11 |
| `lessons/languages/forth.md` | Revisado completamente en el paquete | 6 / 6 |

## What I checked

- Comparé las 134 unidades EN/ES por tipo y contenido. Los recuentos coinciden; F001 identifica una oración omitida dentro de una unidad.
- Revisé las comparaciones, cantidades, condiciones, negaciones y modales suministrados, incluidos `41 THRU 99` y las 41 barras de la regla de parada.
- Revisé las afirmaciones suministradas sobre garantías y sus excepciones. No aparecen las tres etiquetas fijas como etiquetas en estas unidades.
- Comparé literalmente los destinos de enlaces, anclas e identificadores citados.
- Revisé las cuatro etiquetas Mermaid suministradas, la terminología del glosario, el registro y las oraciones descriptivas extensas.
- Comparé el efecto de los pasajes juguetones suministrados.

## Systemic patterns

- **Anclas alteradas en enlaces de código:** `csharp-linq-xaml.md:28` y `:132` (F004–F005), y `forth.md:13` (F003). Además, `apl.md:21` cambia el nombre de un archivo enlazado (F002).

## Top 10 risks

1. F001 — Se pierde la dependencia explícita de `⎕IO←0`.
2. F007 — `RT` queda descrito erróneamente como expresión regular.
3. F009 — La explicación confunde el resultado del predicado `-exec` con un estado numérico.
4. F006 — Una instrucción COBOL aparece con nombre incorrecto.
5. F008 — No queda explicado cómo está escrita la demostración LINQ.
6. F003 — Un rango de líneas enlazado queda invertido.
7. F002 — Se altera la ruta de las instrucciones para mostrar glifos.
8. F004 — El enlace omite el comienzo anunciado del inicializador.
9. F005 — El enlace de Rust apunta a una línea distinta de la anunciada.
10. F011 — Se incumple el término obligatorio para directorio.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `lessons/goals.md` | FAIL | Descripción incorrecta de `RT`. |
| `lessons/intro.md` | PASS | No encontré defectos en las unidades suministradas. |
| `lessons/languages/README.md` | PASS | No encontré defectos en las unidades suministradas. |
| `lessons/languages/apl.md` | FAIL | Omisión técnica y ruta alterada. |
| `lessons/languages/awk.md` | PASS-WITH-FIXES | Tratamiento de usted y oración fuera del perfil. |
| `lessons/languages/cobol.md` | FAIL | Nombre de instrucción alterado. |
| `lessons/languages/csharp-linq-xaml.md` | FAIL | Dos anclas alteradas y explicación LINQ confusa. |
| `lessons/languages/editors.md` | PASS | No encontré defectos en las unidades suministradas. |
| `lessons/languages/find.md` | FAIL | Explicación engañosa de `-exec` y término prohibido. |
| `lessons/languages/forth.md` | FAIL | Rango de líneas enlazado incorrecto. |

## What I could not verify

- El paquete contiene extractos, no los archivos completos: no permite contar secciones, filas, diagramas o bloques ausentes fuera de las unidades.
- No se suministran los destinos de los enlaces ni los archivos fuente; no comprobé su existencia ni ejecuté programas.
- Las cuatro etiquetas Mermaid no incluyen el diagrama completo, sus ramas ni su texto de accesibilidad.
- No aparecen una especificación completa de tarjetas, ejercicios con respuestas, trazas, currículo ni las etiquetas de garantía como tales; no puedo verificar sus demás ocurrencias.
- F009 señala un problema técnico presente también en inglés, no una divergencia de traducción.

## Confidence

**Alta** en las omisiones, diferencias de tokens y anclas citadas; **limitada al paquete** para la integridad de archivos, enlaces y cobertura de reglas.
