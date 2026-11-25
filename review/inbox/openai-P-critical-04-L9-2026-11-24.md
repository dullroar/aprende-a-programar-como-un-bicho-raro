```json
{"juror_model":"OpenAI o3","lens":"L9","mode":"packet","packets_or_files_reviewed":["P-critical-04"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-8be8513dfeed-0087","severity":"critical","category":"meaning","english_excerpt":"| `SYSTEM` returns a raw wait status (exit 3 appears as 768) | **implementation-permitted** | A host detail of the tested COBOL runtime. |","spanish_excerpt":"| `SYSTEM` devuelve un estado de espera sin procesar (el estado de salida 3 aparece como 768) | **aprovechado por accidente** | Un detalle del anfitrión del entorno de ejecución de COBOL probado. |","problem":"La etiqueta cambia de «permitido por la implementación» a «aprovechado por accidente». Son clases de garantía distintas.","learner_impact":"El lector creerá que el comportamiento observado no está prometido, en vez de que está permitido por la implementación.","evidence":"La etiqueta inglesa de la misma fila es **implementation-permitted**.","proposed_fix":"Cambiar la etiqueta a **permitido por la implementación**.","confidence":"high","type":"defect"}
{"id":"F002","file":"lessons/study-guides/README.md","segment":"s-f104b97444a0-0007","severity":"critical","category":"safety-warning","english_excerpt":"2. **Before you begin**: the safety model (fictional **DEMO ONLY** data, source review and a sandbox run first), the prediction rule and the vocabulary.","spanish_excerpt":"2. **Antes de empezar**: el modelo de seguridad (datos ficticios marcados con **DEMO ONLY**, revisión del código y una ejecución en el entorno aislado), la regla de predicción y el vocabulario.","problem":"Se omite que la ejecución en el entorno aislado debe hacerse primero. Es una pérdida de orden en una instrucción de seguridad.","learner_impact":"El lector puede entender que basta con ejecutar alguna vez en el entorno aislado, incluso después de una ejecución fuera de él.","evidence":"El inglés dice «a sandbox run first»; la enumeración española no contiene esa prioridad.","proposed_fix":"Restituir que la ejecución en el entorno aislado debe hacerse primero.","confidence":"high","type":"defect"}
{"id":"F003","file":"lessons/languages/lisp.md","segment":"s-321c7098fdde-0038","severity":"major","category":"modal-logic","english_excerpt":"**Definitions must run in order.**","spanish_excerpt":"**Las definiciones pueden ejecutarse en orden.**","problem":"«Must» expresa una obligación; «pueden» presenta el orden como una posibilidad. La explicación siguiente confirma que una clase debe existir antes de que otra herede de ella.","learner_impact":"El lector puede creer que el orden de las definiciones es opcional.","evidence":"El encabezado inglés exige el orden y la segunda oración explica la dependencia entre clases.","proposed_fix":"**Las definiciones deben ejecutarse en orden.**","confidence":"high","type":"defect"}
{"id":"F004","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-efa9ba95bc96-0100","severity":"major","category":"meaning","english_excerpt":"a subject, scaffold, tape or `cats:` list, now with `Meetings` repeated","spanish_excerpt":"una lista de sujetos, de andamios, de cintas o de `cats:`, ahora con `Meetings` repetido","problem":"El inglés enumera cuatro representaciones alternativas: un sujeto, un andamio, una cinta o una lista `cats:`. El español las convierte todas en listas.","learner_impact":"El lector puede buscar listas de sujetos, andamios o cintas en lugar de identificar la representación usada por cada programa.","evidence":"En el inglés, «a subject, scaffold, tape or `cats:` list» no dice que subject, scaffold y tape sean listas.","proposed_fix":"Distinguir el sujeto, el andamio y la cinta de la lista `cats:`.","confidence":"high","type":"defect"}
{"id":"F005","file":"lessons/languages/regex.md","segment":"s-9eb2a057aa33-0035","severity":"minor","category":"glossary-violation","english_excerpt":"**their exit codes steer the match**","spanish_excerpt":"**sus códigos de salida dirigen la coincidencia**","problem":"El glosario exige «estado de salida» y prohíbe «código de salida».","learner_impact":"El lector encuentra un término distinto del empleado para el mismo concepto en las guías.","evidence":"La fila vinculante para «exit status» prescribe «estado de salida».","proposed_fix":"**sus estados de salida dirigen la coincidencia**","confidence":"high","type":"defect"}
{"id":"F006","file":"lessons/study-guides/README.md","segment":"s-f104b97444a0-0007","severity":"minor","category":"glossary-violation","english_excerpt":"**What this guide is for**: three to six learning outcomes, and what is out of scope.","spanish_excerpt":"**Para qué sirve esta guía**: de tres a seis resultados de aprendizaje, y lo que queda fuera del ámbito de la guía.","problem":"Para lo que cubre una guía, el glosario prescribe «alcance», no «ámbito».","learner_impact":"El lector encuentra el término reservado para otro sentido de «scope» donde se describe la cobertura de la guía.","evidence":"El glosario distingue «scope (what a guide covers)» de «scope» como ámbito de programación.","proposed_fix":"Usar «alcance de la guía».","confidence":"high","type":"defect"}
{"id":"F007","file":"lessons/languages/make-cmake.md","segment":"s-a64534109b8a-0054","severity":"minor","category":"protected-token","english_excerpt":"**Four 10-hour cards total exactly 40, which continues**, so the fifth card reuses Meetings (both entries).","spanish_excerpt":"**Cuatro tarjetas de 10 horas suman un total de exactamente 40, que continúa**, así que la quinta tarjeta reutiliza Meetings (ambas entradas).","problem":"La categoría Meetings aparece sin formato de código, contrario a la regla de la edición para las cuatro categorías.","learner_impact":"El formato no identifica visualmente el nombre literal de la categoría como en los demás pasajes conformes.","evidence":"La regla de la edición exige que las categorías se escriban como código.","proposed_fix":"Escribir `Meetings` como código.","confidence":"high","type":"defect"}
{"id":"F008","file":"lessons/study-guides/concepts/comparative-machine-design.md","segment":"s-d33eb34bac66-0004","severity":"minor","category":"style-profile","english_excerpt":"Fill in the seven-question worksheet for any entry: where is the program, where is the state, what repeats, what advances the next step, what makes a decision, what commits effects and what evidence proves the claim.","spanish_excerpt":"Completar la hoja de trabajo de siete preguntas de cualquier entrada: dónde está el programa, dónde está el estado, lo que se repite, lo que hace avanzar el paso siguiente, qué toma una decisión, qué confirma los efectos y qué evidencia respalda la afirmación.","problem":"Los seis puntos del segmento usan infinitivos en lugar de los imperativos de tú exigidos por el perfil.","learner_impact":"Las acciones dirigidas al lector no mantienen el registro instructivo de la edición.","evidence":"El primer punto inglés empieza con «Fill in» y el español con «Completar»; los puntos 2 a 6 siguen el mismo patrón.","proposed_fix":"Convertir los seis verbos iniciales a imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F009","file":"lessons/study-guides/concepts/effects-errors-and-commitment.md","segment":"s-1e3cb5ca3b82-0004","severity":"minor","category":"style-profile","english_excerpt":"Distinguish an effect that is *rolled back* (a database transaction), one that is *unwound* (Perl's `local`) and one that *stays done* (a printed row, a file write, a process already run).","spanish_excerpt":"Distinguir un efecto *revertido* (transacción de base de datos), uno *desenrollado* (el `local` de Perl) y uno que *queda hecho* (fila impresa, escritura en archivo, proceso ya ejecutado).","problem":"Los seis puntos usan infinitivos en vez de los imperativos de tú del perfil.","learner_impact":"Las instrucciones de aprendizaje no mantienen el registro de la edición.","evidence":"El primer punto traduce «Distinguish» como «Distinguir»; los otros cinco también empiezan con infinitivos.","proposed_fix":"Convertir los seis verbos iniciales a imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F010","file":"lessons/study-guides/concepts/evaluation-demand-and-laziness.md","segment":"s-fd6eb3b63390-0004","severity":"minor","category":"style-profile","english_excerpt":"Define eager, lazy by need, deferred and pull evaluation, and say which entries use which.","spanish_excerpt":"Definir la evaluación inmediata, la perezosa, la diferida y la de demanda y decir qué entradas usan cuál.","problem":"Los seis puntos usan infinitivos en vez de imperativos de tú.","learner_impact":"Las acciones dirigidas al lector no mantienen el registro instructivo de la edición.","evidence":"El primer punto traduce «Define» como «Definir»; los puntos siguientes presentan el mismo patrón.","proposed_fix":"Convertir los verbos iniciales a imperativos de tú.","confidence":"high","type":"defect"}
{"id":"F011","file":"lessons/study-guides/concepts/evaluation-demand-and-laziness.md","segment":"s-71a37f3f8839-0100","severity":"minor","category":"grammar-agreement","english_excerpt":"APL: 5, all of the up-front draws.","spanish_excerpt":"APL: 5, todas extracciones por adelantado.","problem":"Falta el artículo en «todas extracciones».","learner_impact":"La respuesta de la traza resulta gramaticalmente defectuosa.","evidence":"La construcción requiere «todas las extracciones».","proposed_fix":"APL: 5, todas las extracciones por adelantado.","confidence":"high","type":"defect"}
```

## Coverage

La revisión cubrió todos los segmentos suministrados; no cubrió los archivos completos.

| Archivo | Estado | Límite |
|---|---|---|
| `lessons/languages/forth.md` | Parcial | Solo el segmento del paquete |
| `lessons/languages/haskell.md` | Parcial | Solo el segmento del paquete |
| `lessons/languages/javascript.md` | Parcial | Solo los segmentos del paquete |
| `lessons/languages/lisp.md` | Parcial | Solo los segmentos del paquete |
| `lessons/languages/m4.md` | Parcial | Solo los segmentos del paquete |
| `lessons/languages/make-cmake.md` | Parcial | Solo los segmentos del paquete |
| `lessons/languages/regex.md` | Parcial | Solo los segmentos del paquete |
| `lessons/languages/tar.md` | Parcial | Solo los segmentos del paquete |
| `lessons/languages/tcl.md` | Parcial | Solo los segmentos del paquete |
| `lessons/patterns.md` | Parcial | Solo los segmentos del paquete |
| `lessons/problems-overcome.md` | Parcial | Solo los segmentos del paquete |
| `lessons/study-guides/README.md` | Parcial | Solo los segmentos del paquete |
| `lessons/study-guides/concepts/comparative-machine-design.md` | Parcial | Solo los segmentos del paquete |
| `lessons/study-guides/concepts/effects-errors-and-commitment.md` | Parcial | Solo los segmentos del paquete |
| `lessons/study-guides/concepts/evaluation-demand-and-laziness.md` | Parcial | Solo los segmentos del paquete |
| `lessons/study-guides/concepts/events-callbacks-and-reactive-control.md` | Parcial | Solo el segmento del paquete |

## What I checked

- Comparé las unidades EN/ES suministradas y los elementos y filas presentes; no encontré elementos ni filas ausentes dentro de esas unidades.
- Revisé las condiciones de parada, el caso de 40, la tarjeta que cruza el límite y los rangos numéricos presentes.
- Comparé las etiquetas de garantía y las advertencias de seguridad, incluidos el orden de ejecución aislada y las restricciones de comandos.
- Revisé las etiquetas Mermaid suministradas, los literales técnicos y los enlaces visibles, sin poder abrir sus destinos.
- Contrasté los términos de alto riesgo y el registro con el glosario y el perfil proporcionados. Revisé también los pasajes lúdicos presentes.

## Systemic patterns

- **Infinitivos en listas de acciones:** además de F008, F009 y F010, ocurre en `events-callbacks-and-reactive-control.md`, segmento `s-4d4d9d673cab-0004`.
- **Desviaciones puntuales del glosario:** F005 usa «códigos de salida» y F006 usa «ámbito» para el alcance de una guía.

## Top 10 risks

1. F001 — Cambio de clase de garantía para `SYSTEM`.
2. F002 — Se pierde la prioridad de ejecutar primero en el entorno aislado.
3. F003 — Un orden obligatorio de definiciones pasa a ser opcional.
4. F004 — Varias representaciones se describen erróneamente como listas.
5. F005 — Término de estado de salida prohibido por el glosario.
6. F006 — Confusión entre alcance de una guía y ámbito.
7. F007 — Categoría literal sin formato de código.
8. F008 — Lista de acciones sin imperativos en diseño comparativo.
9. F009 — Lista de acciones sin imperativos en efectos y errores.
10. F010 — Lista de acciones sin imperativos en evaluación.

## Per-file verdict

| Archivo | Veredicto | Motivo, limitado a los segmentos revisados |
|---|---|---|
| `lessons/languages/forth.md` | PASS | Sin defectos encontrados. |
| `lessons/languages/haskell.md` | PASS | Etiquetas y dependencia preservadas. |
| `lessons/languages/javascript.md` | PASS | Condiciones y etiquetas preservadas. |
| `lessons/languages/lisp.md` | FAIL | F003 cambia una obligación. |
| `lessons/languages/m4.md` | PASS | Condición y etiquetas preservadas. |
| `lessons/languages/make-cmake.md` | PASS-WITH-FIXES | F007: formato de categoría. |
| `lessons/languages/regex.md` | PASS-WITH-FIXES | F005: término prohibido. |
| `lessons/languages/tar.md` | PASS | Condición y etiquetas preservadas. |
| `lessons/languages/tcl.md` | PASS | Condición y etiquetas preservadas. |
| `lessons/patterns.md` | PASS | Filas y etiqueta Mermaid preservadas. |
| `lessons/problems-overcome.md` | PASS | Advertencias suministradas preservadas. |
| `lessons/study-guides/README.md` | FAIL | F002 debilita una instrucción de seguridad. |
| `lessons/study-guides/concepts/comparative-machine-design.md` | FAIL | F004 describe mal las representaciones. |
| `lessons/study-guides/concepts/effects-errors-and-commitment.md` | FAIL | F001 cambia una garantía. |
| `lessons/study-guides/concepts/evaluation-demand-and-laziness.md` | PASS-WITH-FIXES | F010 y F011: perfil y gramática. |
| `lessons/study-guides/concepts/events-callbacks-and-reactive-control.md` | PASS-WITH-FIXES | Infinitivos en la lista de acciones. |

## What I could not verify

- Los archivos completos, las secciones omitidas del paquete y sus recuentos estructurales globales.
- Los destinos reales de enlaces y anclas, el código fuente, las salidas y las ejecuciones.
- Los diagramas Mermaid completos: solo se suministraron etiquetas aisladas.
- La consistencia del acrónimo y de las fases en el currículo: no se suministraron esos archivos.
- Las afirmaciones de comportamiento de lenguajes y herramientas frente a documentación o ejecuciones externas.

## Confidence

**Media:** las comparaciones citadas son directas, pero el paquete contiene fragmentos y no permite verificar el repositorio ni ejecutar los programas.
