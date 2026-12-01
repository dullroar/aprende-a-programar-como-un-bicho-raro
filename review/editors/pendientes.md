# Preguntas abiertas para la lectora o el lector nativo

Son 44 preguntas, de P01 a P44. Cada una tiene la frase, el lugar, las opciones y una pregunta. Responde con el número (por ejemplo `P07: la opción B`). Puedes saltar las que no te digan nada.

Las páginas son las de los PDF que recibes. Si una pregunta no da página, busca la cita o el título de la sección. "Libro", "guías" y "programa" son los tres documentos del `README.md`.

Las preguntas siguen este orden:

- P01 a P04: humor que una revisión marcó para ti.
- P05 a P11: comentarios en el código de ejemplo.
- P12 a P17: palabras de gusto que quedaron sin decidir.
- P18 a P25: referencias, formas y notas que quedaron de la revisión de los PDF.
- P26 a P28: defectos menores de la lectura en frío.
- P29 a P42: las decisiones ya tomadas, para que puedas objetar.
- P43 a P44: el marco "Úsalo cuando / Evítalo cuando" y las frases muy cortas.

## A. Humor marcado para ti (registro de humor)

### P01. "¿Cómo es posible siquiera?"

- Frase: "¿Cómo es posible siquiera?"
- Lugar: libro, encabezado de la lección de C# con LINQ y XAML. El original dice *How is that even possible?*, una voz incrédula, hermana más suave de "¿Cómo demonios funciona eso?".
- Opciones: A) dejar "¿Cómo es posible siquiera?"; B) "¿Cómo diablos es posible?" (*How on earth is that possible?*).
- Pregunta: ¿"siquiera" suena rígido en este encabezado? ¿Cuál opción suena más natural?

### P02. "Un bucle hecho de reescaneo"

- Frase: "Un bucle hecho de reescaneo"
- Lugar: libro, encabezado de la lección de m4. El original dice *A loop made of rescanning*, una metáfora sobria.
- Opciones: A) dejar "reescaneo"; B) "Un bucle hecho de relecturas" (*A loop made of rereadings*).
- Pregunta: ¿"reescaneo" suena técnico y calcado del inglés? ¿"relecturas" conserva la sobriedad?

### P03. "Ponerlo en marcha"

- Frase: "Ponerlo en marcha" (en la frase que sigue a un `INSERT` de la tarjeta 1).
- Lugar: libro y guías, texto de la entrada que usa SQL (fila H046 del registro de humor, `translation/humor-register.jsonl`). El original dice que el `INSERT` "brings it to life".
- Opciones: A) dejar "Ponerlo en marcha"; B) "Un `INSERT` de la tarjeta 1 lo hace cobrar vida:" (*One INSERT of card 1 makes it come to life*).
- Pregunta: ¿"Ponerlo en marcha" pierde la imagen de dar vida? ¿La opción B suena a un libro, o suena a una película?

### P04. "Deja escapar"

- Frase: "Deja escapar" (sobre una idea que Microsoft no abandona).
- Lugar: libro, lección de C# (fila H060 del registro de humor). El original dice que Microsoft *never gives up on* una idea.
- Opciones: A) dejar el texto; B) "Microsoft nunca abandona una idea." (*Microsoft never abandons an idea*).
- Pregunta: ¿"deja escapar" se entiende al revés, como "no la cuida"? ¿B es más claro, aunque sea menos gracioso?

## B. Comentarios en el código de ejemplo

Estos comentarios están en el código de las entradas del repositorio (`src/`). Quizá no estén en los PDF. Si la entrada aparece citada en el libro, mira ahí. Si no, se pueden ver en el repositorio.

### P05. "corre" y "corrida" por "ejecutar" y "ejecución"

- Frase: comentarios con "corre" y "corrida".
- Lugar: `src/tcl/check.sh` y `src/cmake/check.sh` (hallazgos F041 y F054).
- Opciones: A) dejar "corre/corrida" (es natural en América Latina); B) usar "ejecutar/ejecución", como el glosario del libro.
- Pregunta: en un comentario de código, ¿importa que sea el mismo término del libro, o prefieres lo natural?

### P06. "cañería" por "plumbing"

- Frase: "cañería" en un comentario.
- Lugar: `src/tcl/timecards.tcl` (F042). La forma aprobada en el libro es "plomería" ("SQLite es pura plomería.").
- Opciones: A) "cañería"; B) "plomería".
- Pregunta: ¿conviene la misma palabra en el código y en el libro?

### P07. "regex" como sustantivo

- Frase: "regex" en un comentario.
- Lugar: `src/cmake/timecards.cmake` (F055).
- Opciones: A) dejar "regex"; B) "expresión regular".
- Pregunta: ¿"regex" es normal entre programadores hispanohablantes, o se siente como inglés que sobra?

### P08. Rutas traducidas en un comentario

- Frase: "/ruta/a/tclsh".
- Lugar: comentario de `src/tcl/check.sh` (F045 y F077).
- Opciones: A) dejar la ruta traducida; B) volver a una ruta en inglés (`/path/to/tclsh`).
- Pregunta: ¿una ruta de ejemplo en un comentario debe estar en español?

### P09. "SOLO DEMO" en un comentario

- Frase: "SOLO DEMO".
- Lugar: comentario de `src/awk-weird/timecards.awk` (F062 y F075). El programa imprime `DEMO ONLY`. El libro lo explica como "solo demostración" (decisión P30).
- Opciones: A) escribir `DEMO ONLY` en el comentario (es lo que imprime el programa); B) dejar "SOLO DEMO".
- Pregunta: ¿el comentario debe citar lo que el programa imprime?

### P10. Prosa en inglés dentro de dos comentarios

- Frase: dos comentarios con prosa en inglés.
- Lugar: `src/awk-weird/timecards.awk` (F063 y F074).
- Opciones: A) traducirlos; B) dejarlos como están.
- Pregunta: ¿cómo suenan al lado del resto del comentario en español? Si ya conoces una forma mejor, anótala.

### P11. Frases largas en un comentario

- Frase: una frase larga en un comentario.
- Lugar: `src/cmake/timecards.cmake` (F064 y F076).
- Opciones: A) dejarla; B) partirla en dos o tres frases.
- Pregunta: ¿se lee bien en una sola frase? Si no, ¿dónde la partirías?

## C. Palabras de gusto que quedaron sin decidir

### P12. "escuchador" u "oyente"

- Frase: "Un programa Node construido con escuchadores de eventos es una conversación."
- Lugar: libro, páginas 12, 46 y 189, y en muchos otros sitios. El glosario del libro exige "escuchador de eventos".
- Opciones: A) "escuchador" (hoy); B) "oyente"; C) "manejador de eventos"; D) "listener" en cursiva.
- Pregunta: ¿cuál usarías al hablar con colegas? Si no es A, avísanos: cambiarlo exige tocar el glosario.

### P13. "tick", "tics", "pulsos"

- Frase: "Esos tics" / "cada tick posterior" / "con 45 ticks" (ejercicio) / "Con 45 tics" (respuesta).
- Lugar: libro, páginas 189, 354, 378 y 399; guías, página 240.
- Opciones: A) "pulsos" en todas partes; B) "ticks" en cursiva, con una glosa la primera vez; C) "tics" en todas partes.
- Pregunta: ¿qué palabra entiendes sin pensar? ¿"tics" te suena a otra cosa?

### P14. "ansioso (eager)" y "operador inmediato"

- Frase: "el único operador de LinqChallenge1/Program.cs que es ansioso (eager)" y "El operador inmediato que fuerza la cola diferida".
- Lugar: libro, páginas 372 y 393 (ejercicio y respuesta).
- Opciones: A) "evaluación inmediata (*eager*)" en los dos lugares; B) "ansioso" en los dos; C) como está.
- Pregunta: ¿"ansioso" es una traducción aceptable de *eager* en este contexto, o hace sonreír por error?

### P15. Las ranuras del encabezado de un `for`

- Frase: "C# for Tres espacios para expresiones" / "Go Tres posiciones de expresión" / "tres ranuras que hacen todo el trabajo".
- Lugar: libro, páginas 18 y 19; guías, página 24.
- Opciones: A) "ranuras" en todas partes; B) "posiciones"; C) "espacios".
- Pregunta: ¿cuál de las tres palabras describe mejor las partes `inicio; condición; paso`?

### P16. "tirada", "extracción" y "sorteo"

- Frase: "apl usa cinco tiradas y un take-while" / "Cinco extracciones al...".
- Lugar: libro, páginas 22 y 90. En el original, *draw* es sacar una tarjeta de un grupo.
- Opciones: A) "sorteo" en todas partes; B) "extracción"; C) "tirada".
- Pregunta: ¿qué palabra suena a sacar una tarjeta al azar?

### P17. Comentario en inglés en un cambio de código citado

- Frase: "{ /* Intentionally empty. */ }"
- Lugar: libro, página 218 (hallazgo N11 de la segunda revisión). Puede ser texto del programa, y no un comentario del libro.
- Opciones: A) dejarlo en inglés; B) "{ /* Vacío a propósito. */ }".
- Pregunta: ¿es mejor tocar un fragmento de código que cita un cambio real, o dejarlo literal?

## D. Referencias, formas y notas de la revisión de los PDF

### P18. Títulos de referencias cruzadas que no coinciden (X1)

- Frase: guías, página 73: "Guías de concepto. Cómo leer programas adversariales y Diseño comparativo de máquinas". Guías, páginas 88 y 101: "La página del lenguaje es Expresiones regulares: cinco motores".
- Lugar: el capítulo del libro se llama "Cómo leer un programa adversarial" y la guía, "Lectura de programas adversariales". El libro llama a la lección "Expresiones regulares: cinco motores, cinco personalidades". El título "Eventos, retrollamadas y control reactivo" (la guía) aparece en las guías 36, 125, 189 y 191, y no dice si se refiere a la guía o al capítulo "Eventos, retrollamadas y flujo de control reactivo".
- Opciones: A) corregir cada título al nombre impreso exacto; B) decir siempre "la guía" o "el capítulo" delante del título.
- Pregunta: al seguir estas referencias, ¿encuentras con facilidad el documento correcto? ¿Qué forma prefieres?

### P19. La rúbrica del programa suma mal (SI-040)

- Frase: "La bitácora de predicciones usa las cuatro dimensiones marcadas con B, de hasta 2 puntos cada una, así que una entrada vale hasta 8 puntos."
- Lugar: programa, página 12. La tabla de arriba marca cinco filas con B, y cinco por 2 son 10 puntos. El libro original tiene el mismo conflicto (registrado como SI-040).
- Opciones: A) cambiar a "cinco dimensiones" y "10 puntos"; B) quitar una marca B de la tabla; C) dejarlo y que decida el autor.
- Pregunta: como docente o estudiante, ¿cuál lectura esperarías? Esto cambia un hecho del libro. Solo lo cambia el dueño.

### P20. Cita en inglés en prosa en español

- Frase: "La afirmación que debes probar es la de CONTRIBUTING.md: "no invisible or direction-changing Unicode characters. APL glyphs and other visible Unicode are fine.""
- Lugar: libro, página 386 (X4). El archivo está en inglés.
- Opciones: A) dejar la cita en inglés; B) añadir una glosa en español tras la cita; C) traducir la cita.
- Pregunta: ¿cómo se lee? ¿Qué forma te parece mejor?

### P21. El título de la obra inglesa, sin cursiva

- Frase: "Edición en español de Learn Programming the Weird Way! (v5), de Jim Lehmer y Ken Astl."
- Lugar: libro 2, guías 2, programa 1 (X6). La decisión D6 lo escribió con cursiva, y el PDF lo imprime en letra normal.
- Opciones: A) cursiva; B) letra normal.
- Pregunta: ¿cuál es la costumbre en una página de derechos en español?

### P22. Dos formas de la nota sobre las categorías en inglés y nombres tipo archivo (X7)

- Frase: guías, página 23: "Este programa congelado imprime los nombres entre paréntesis, en inglés." La forma decidida está en las guías 90, 95 y 96: "Esta entrada imprime las categorías en inglés." Además, libro, página 19, columna "Lección": "lisp", "editores", "forth", "find", "make-cmake".
- Lugar: los sitios de arriba.
- Opciones: A) dejar las dos formas de la nota; B) usar una sola; C) en la columna, usar el título de la lección en español.
- Pregunta: ¿qué te estorba más, la nota con dos formas o los nombres tipo archivo en la columna?

### P23. "Este documento es un plan"

- Frase: "Este documento es un plan."
- Lugar: programa, página 12 (X8). El documento ahora se llama "Programa del curso".
- Opciones: A) dejar "plan"; B) "Este documento es un programa."; C) "Este programa del curso es un plan de trabajo." (o una forma tuya).
- Pregunta: ¿suena a que el nombre viejo quedó pegado?

### P24. "La página del lenguaje" y "La página del libro"

- Frase: "La página del lenguaje es ..." (guías 49, 88, 114) y "La página del libro es ..." (guías 64, 75, 103, 127, 137, 147, 171).
- Lugar: las guías de lenguaje (X9).
- Opciones: A) una sola forma, "La lección del libro es ..."; B) dejar las dos; C) otra.
- Pregunta: ¿qué es "la página del libro"? ¿Suena a una página del libro o a una página web?

### P25. "Thunks (cómputos diferidos)" y "Crear thunks (diferidos)"

- Frase: "Thunks (cómputos diferidos)" en el texto y "Crear thunks (diferidos)" en la etiqueta de un diagrama.
- Lugar: libro 77 y guías 193 (diagrama). La glosa completa no cabe en el diagrama (el cuerpo de letra mínimo de 8,4 pt).
- Opciones: A) dejar las dos formas; B) usar "Crear thunks" en la etiqueta y definir el término en el texto de al lado; C) acortar la glosa a "(diferidos)" en todas partes.
- Pregunta: ¿se entiende "(diferidos)" solo, sin la glosa completa?

## E. Defectos menores de la lectura en frío

### P26. Posible errata "dyn"

- Frase: "y los registros a, dyn"
- Lugar: libro, página 19 (CR-35). La página 342 dice "los registros a, d y n". La cita no apareció en el archivo de traducción, y quizá ya esté corregida.
- Pregunta: ¿ves "a, dyn" o "a, d y n" en el PDF que recibes? Si ves el primero, es un error.

### P27. Paréntesis doble tras un enlace, y "(en inglés)" en una columna

- Frase: "consulta John Hughes (en inglés))" y "Tcl (en inglés) 1988".
- Lugar: programa, páginas 6 y 9 (CR-47).
- Opciones: A) dejar el paréntesis doble y la marca en la columna; B) mover la marca "(en inglés)" tras el enlace y cerrar un solo paréntesis.
- Pregunta: ¿qué se ve mal al leer la tabla?

### P28. "(por qué span )"

- Frase: "Es la misma trampa que en takeWhile de Haskell (por qué span )."
- Lugar: libro, página 255 (CR-51). Es un fragmento heredado del inglés.
- Opciones: A) "(por eso Haskell usa `span`)"; B) quitar el paréntesis.
- Pregunta: ¿se entiende la frase tal como está? Si no, ¿cómo la dirías?

## F. Las decisiones tomadas

El dueño del libro aprobó estas decisiones el 2026-11-30. Cada una dice la redacción elegida y qué reemplazó. Si objetas una, dilo y explica por qué.

### P29. D1. El acrónimo BICHO y las cinco fases

- Redacción elegida: "Bicho raro, Impulso, Camino indirecto, Huellas y Octetos", y la frase siguiente, "Mentira, claro."
- Reemplazó: "Bicho raro, Interpreta, Camino indirecto, Hallazgos y Octetos" y "Claro que no.". "Interpreta" era un verbo entre sustantivos, y "Hallazgos" no respondía a la pregunta de la fase ("¿Qué sobrevive al fallo?").
- Lugar: programa, página 3 y diagrama de la página 4; libro, introducción.
- Pregunta: ¿suena bien el acrónimo? ¿"Mentira, claro." tiene gracia?

### P30. D2. El marcador `DEMO ONLY`

- Redacción elegida: se queda `DEMO ONLY` como marcador literal, con la glosa "solo demostración" una vez en cada documento.
- Reemplazó: nada. Es la salida de los programas y no se puede traducir sin tocar el código.
- Pregunta: ¿la glosa se ve natural? ¿Sobra o hace falta?

### P31. D3. La palabra para *callback*

- Redacción elegida: "retrollamada", con "(*callback*)" la primera vez en cada capítulo.
- Reemplazó: "función de devolución de llamada" (96 usos, cinco palabras, hasta en los encabezados).
- Pregunta: ¿"retrollamada" te suena natural, o preferirías "devolución de llamada" o "callback" a secas?

### P32. D4. El nombre del documento del curso

- Redacción elegida: "Programa del curso".
- Reemplazó: "Plan de estudios", que en español es el currículo de toda una carrera.
- Pregunta: ¿"Programa del curso" es el nombre que usaría un profesor?

### P33. D5. Los enlaces a Wikipedia

- Redacción elegida: enlace al artículo de `es.wikipedia.org` cuando existe, y al inglés con la marca "(en inglés)" cuando no.
- Reemplazó: 192 enlaces con título en español que abrían una página en inglés.
- Pregunta: al abrir un enlace, ¿encuentras lo que el texto promete?

### P34. D6. El crédito de la edición

- Redacción elegida: "Edición en español de *Learn Programming the Weird Way!* (v5), de Jim Lehmer y Ken Astl. Traducción y adaptación hechas con modelos de lenguaje y revisadas por personas. El texto vinculante de la licencia es el archivo `LICENSE`, en inglés."
- Reemplazó: no había crédito. Hoy los PDF imprimen la frase sin "y revisadas por personas". Esas palabras se añaden cuando termines.
- Pregunta: ¿la frase es clara? Y la más importante: cuando termines, ¿podemos decir "revisadas por personas"?

### P35. D7. El subtítulo

- Redacción elegida: "Programas que no deberías escribir. Características de los lenguajes que sí deberías entender."
- Reemplazó: cuatro formas distintas. Dos decían "Funciones", que es un error para *language features*.
- Pregunta: ¿se entiende que "Características" son las de los lenguajes?

### P36. D8. "bicho" como palabra de la casa para *bug*

- Redacción elegida: se queda "bicho", con una frase nueva en la introducción: "En este libro, un *bug* es un bicho. El bicho raro eres tú."
- Reemplazó: nada. El texto ya decía "bicho" 14 veces sin presentarlo. La frase no existe en el original.
- Lugar: libro, página 11.
- Pregunta: ¿funciona el chiste? ¿"bicho" para *bug* te suena natural?

### P37. D9. Un nombre para la disciplina

- Redacción elegida: "informática" en todas partes. "Cómputo" se queda para la acción de computar.
- Reemplazó: "ciencias de la computación" (26 usos) junto a "informática" (55).
- Pregunta: ¿"informática" es la palabra que usan tus colegas?

### P38. D10. Cinco cambios de humor

- Redacción elegida: a) "Contempla el engendro"; b) "Haz esto en producción y te despiden"; c) "SQLite es pura plomería."; d) "Letra chica, pero honesta"; e) "Pst, oye, tú".
- Reemplazó: a) "Contempla la monstruosidad"; b) "Haz esto en producción y estás despedido"; c) "SQLite se encarga de cómo viaja el dato."; d) "Letra pequeña, pero honesta"; e) "Psst, oye, chico".
- Lugar: a) y b) en 21 encabezados de lecciones; d) lección de C# (libro, página 222).
- Pregunta: ¿alguno de los cinco te hace fruncir la nariz? Señala la letra.

### P39. D11. Categorías en las 10 familias congeladas

- Redacción elegida: la prosa usa las palabras en español. Donde el texto muestra la salida literal de una familia congelada, esa salida queda en inglés y el primer lugar de cada capítulo dice: "Esta entrada imprime las categorías en inglés."
- Reemplazó: nombres de categoría en español puestos en el código y en la salida de familias que imprimen inglés (un error que la lectura en frío encontró en las guías).
- Lugar: libro, página 309; guías, páginas 90, 95 y 96.
- Pregunta: ¿la nota alcanza para que el lector entienda por qué cambia el idioma?

### P40. D12. Nombres de archivo y andamios

- Redacción elegida: `lessons/ejercicios.md`, `ENTORNO-AISLADO.md`, `docs/ejecutar-con-gradle.md`. Los archivos de traducción pasan a `translation/`.
- Reemplazó: `lessons/exercises.md`, `SANDBOX-SETUP.md` y `docs/running-with-gradle.md`, y los archivos de trabajo que estaban en la raíz.
- Pregunta: ¿"entorno aislado" es la forma en que dirías *sandbox*?

### P41. Regla: "callout"

- Redacción elegida: se queda la palabra, en cursiva. La primera vez en cada capítulo, lección o guía lleva glosa: "*callout* (llamada de salida)". En un encabezado va en cursiva y sin glosa. En un diagrama, sin marcas.
- Reemplazó: "llamadas a código" y "llamada de salida" sin regla fija. *Callout* es el nombre de una característica de PCRE2.
- Lugar: libro, páginas 23, 59, 60, 100 y 115; guías, páginas 88, 180, 199, 209 y 225; diagramas en libro 314 y 316, y guías 92.
- Pregunta: ¿conviene una traducción como "llamada de salida", o es mejor dejar "callout" sin glosa?

### P42. Regla: "thunk"

- Redacción elegida: se queda la palabra, en cursiva. La primera vez en cada capítulo, lección o guía lleva glosa: "*thunk* (cómputo diferido)". En un diagrama dice "Crear thunks (diferidos)".
- Reemplazó: versiones que traducían la palabra de varias maneras.
- Lugar: libro, página 77; guías, página 193.
- Pregunta: ¿"cómputo diferido" explica bien un *thunk*? ¿Prefieres otra glosa?

## G. Dos rasgos de estilo

### P43. El marco "Úsalo cuando / Evítalo cuando"

- Frase: "Úsalo cuando: siempre." / "Evítalo cuando: lo trates como un documento que se escribe una sola vez."
- Lugar: libro, capítulos de conceptos (páginas 36, 41, 42 y 162, y en todos los demás capítulos de ese tipo). La lectura en frío vio que, cuando la segunda línea es una advertencia y no un caso de no uso, el marco dice lo contrario de lo que se quiere.
- Opciones: A) dejar el marco con los dos rótulos, y corregir solo los casos dudosos; B) cambiar los rótulos para esos casos ("Error común:", "Cuidado:"), como se hizo en dos conceptos (modelo de amenazas y seguridad por capacidades); C) otro rótulo de uso general.
- Pregunta: lee cuatro o cinco capítulos. ¿Hay otros casos donde "Evítalo cuando" dice lo contrario de lo que debería? Indica los capítulos.

### P44. Series de frases muy cortas

- Frase: "Para cada idea hay una explicación breve y sencilla. Verás por qué existe, por qué se usa y cuándo conviene usarla. También verás cuándo no conviene. Luego verás qué entradas de este repositorio usan esa idea."
- Lugar: libro, página 25, y en los tres PDF. Aparece sobre todo en las aperturas de capítulo y en "Para qué sirve esta guía". Se corrigió la apertura de los conceptos y tres líneas de la introducción. El mismo patrón sigue en otras aperturas.
- Opciones: A) dejarlo (el original también usa frases cortas); B) unir las frases de las aperturas en una o dos frases con dos puntos y comas, por ejemplo: "Para cada idea hay una explicación breve: por qué existe, para qué se usa, cuándo conviene y cuándo no, y qué entradas del repositorio la usan."
- Pregunta: ¿se lee como prosa en español o como un texto simplificado? Indica dos o tres aperturas que te suenen peor.

## Defectos de maquetación que ya conocemos

No son preguntas para ti. Los anotamos para que no los repitas. Si te estorban, dilo.

- Guías, página 96: un acento grave suelto en una celda de tabla ("`(?(b)...").
- Programa, página 5: la sangría del punto 4 de la lista es distinta de la de los demás.
- Libro, páginas 55, 125 y 264, y programa, página 4: una línea de flecha cruza una etiqueta. Se lee, pero se ve feo.
- Guías, página 164: dos etiquetas en inglés ("after step 1 (categories are addresses):") que imprime una copia de trabajo de `ed-weird`. Es la salida de un programa.
