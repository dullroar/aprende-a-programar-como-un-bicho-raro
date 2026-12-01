# Preguntas abiertas para la lectora o el lector nativo

Son 41 preguntas, de P01 a P41. Cada una tiene la frase, el lugar, las opciones y una pregunta. Responde con el número (por ejemplo `P07: la opción B`). Puedes saltar las que no te digan nada.

Las páginas son las de los PDF que recibes. Si una pregunta no da página, busca la cita o el título del capítulo y de la sección. "Libro", "guías" y "programa" son los tres documentos del `README.md`. Los capítulos llevan el número del libro (Parte I: 1 a 10; Parte II: 11 a 25; Parte III: 26 y 27; Parte IV: 28 y 29).

Las preguntas siguen este orden:

- P01 a P04: humor que una revisión marcó para ti.
- P05 a P11: comentarios en el código de ejemplo.
- P12 a P16: palabras de gusto que quedaron sin decidir.
- P17 a P25: formas, términos y defectos menores que quedaron de las revisiones de los PDF.
- P26 a P39: las decisiones ya tomadas, para que puedas objetar.
- P40 a P41: el marco "Úsalo cuando / Evítalo cuando" y las frases muy cortas.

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
- Lugar: comentario de `src/awk-weird/timecards.awk` (F062 y F075). El programa imprime `DEMO ONLY`. El libro lo explica como "solo demostración" (decisión P27).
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

### P12. "oyente" para *listener*

- Frase: "diez oyentes de eventos sobre un mismo EventEmitter" y "los oyentes de eventos".
- Lugar: libro, páginas 12, 173 y 177, y en muchos otros sitios; guías, en la guía de eventos y en el glosario. La primera vez en cada capítulo o guía lleva "(*listener*)". Una revisión leyó 26 frases con "oyente" y las encontró naturales. "Oyente de eventos" es largo, pero claro.
- Opciones: A) "oyente (*listener*)" (hoy); B) "manejador de eventos"; C) "listener" en cursiva, sin traducir.
- Pregunta: ¿qué dirías al hablar con colegas? Si no es A, avísanos: cambiarlo exige tocar el glosario.

### P13. "tics" por *ticks*

- Frase: "46 tics" y "65 tics".
- Lugar: libro, páginas 381 y 382 (ejercicio y respuesta), y la guía de eventos. En la prosa se escribe "tic" y "tics". El código, los nombres de archivo y las opciones (`--ticks`) conservan `tick`.
- Opciones: A) "tics" en la prosa (hoy); B) "pulsos" en todas partes; C) "ticks" en cursiva, con una glosa la primera vez.
- Pregunta: ¿qué palabra entiendes sin pensar? ¿"tics" te suena a otra cosa?

### P14. Las ranuras del encabezado de un `for`

- Frase: "tres ranuras" (guía de C#, LINQ y XAML), "Tres espacios para expresiones" (C# y JavaScript) y "Tres posiciones de expresión" (Go y Java).
- Lugar: libro, tablas del capítulo 9 (casos de estudio comparativos) y de la tabla por objetivo, y la lección de C#, LINQ y XAML; guías, la guía de C#.
- Opciones: A) "ranuras" en todas partes; B) "posiciones"; C) "espacios".
- Pregunta: ¿cuál de las tres palabras describe mejor las partes `inicio; condición; paso`?

### P15. "tirada", "extracción" y "sorteo"

- Frase: "cinco tiradas y un *take-while*" y "Cinco extracciones".
- Lugar: libro, capítulo 4 (evaluación y demanda) y lección de APL; guías, guía de APL. En el original, *draw* es sacar una tarjeta de un grupo.
- Opciones: A) "sorteo" en todas partes; B) "extracción"; C) "tirada".
- Pregunta: ¿qué palabra suena a sacar una tarjeta al azar?

### P16. Comentario en inglés en un cambio de código citado

- Frase: "{ /* Intentionally empty. */ }"
- Lugar: libro, lección de C#, LINQ y XAML, y capítulo 28 (ejercicios). Es el comentario del programa congelado, y no un comentario del libro. El verificador de ejercicios busca ese texto exacto.
- Opciones: A) dejarlo en inglés, como está; B) "{ /* Vacío a propósito. */ }" (tocaría el programa).
- Pregunta: ¿es mejor tocar un fragmento de código que cita un cambio real, o dejarlo literal?

## D. Formas, términos y defectos menores de las revisiones de los PDF

### P17. "Thunks (cómputos diferidos)" y "Crear thunks (diferidos)"

- Frase: "Thunks (cómputos diferidos)" en el texto y "Crear thunks (diferidos)" en la etiqueta de un diagrama.
- Lugar: libro, capítulo 4 (evaluación y demanda), el texto y el diagrama; guías, la guía de evaluación, demanda y pereza (diagrama). La glosa completa no cabe en el diagrama (el cuerpo de letra mínimo es de 8,4 pt).
- Opciones: A) dejar las dos formas; B) usar "Crear thunks" en la etiqueta y definir el término en el texto de al lado; C) acortar la glosa a "(diferidos)" en todas partes.
- Pregunta: ¿se entiende "(diferidos)" solo, sin la glosa completa?

### P18. Paréntesis doble tras un enlace

- Frase: "consulta John Hughes (en inglés))"
- Lugar: programa, la tabla de lecturas de la semana de Haskell (celda de Hughes, "Why Functional Programming Matters"). El enlace termina en un paréntesis, y el cierre de la frase añade otro.
- Opciones: A) dejar el paréntesis doble; B) mover la marca "(en inglés)" antes del enlace y cerrar un solo paréntesis.
- Pregunta: ¿qué se ve mal al leer la tabla?

### P19. "entrada de datos" por *input*

- Frase: "procesador de entrada de datos", "lenguaje de entrada de datos".
- Lugar: libro y guías, en muchos sitios.
- Opciones: A) dejar "entrada de datos"; B) "entrada" a secas, donde el contexto lo permita.
- Pregunta: ¿un programador dice "entrada de datos" o solo "entrada"? ¿La frase larga se siente pesada?

### P20. Palabras sueltas de gusto

- Frase: "arreglo", "sortea", "hilo", "corte", "engendro".
- Lugar: libro y guías, en todas partes. "Arreglo" es *array*; "hilo", *thread*; "corte", *slice* o *cut*, según el caso; "engendro", el *monstrosity* de los encabezados.
- Opciones: A) dejar las cinco; B) marcar las que te suenan mal y proponer otra (por ejemplo "arreglo" por "arreglo (*array*)" o "matriz").
- Pregunta: ¿alguna de las cinco te hace dudar? Indica la palabra y dónde la viste.

### P21. Comillas rectas en la prosa

- Frase: las comillas de la prosa, por ejemplo "así".
- Lugar: los tres PDF. La prosa usa comillas rectas ("..."), y no las angulares («...») ni las curvas.
- Opciones: A) dejar las comillas rectas; B) usar las comillas angulares en la prosa y dejar las rectas en el código.
- Pregunta: ¿te estorban las comillas rectas al leer? ¿Cuál es la costumbre en un libro técnico en español?

### P22. Dos títulos para el apartado D de los ejercicios

- Frase: "D. Adapta el reto" (capítulo 28) y "D. Adaptación del reto" (capítulo 29). Además, "E1. Ejecuta y lee la evidencia" (capítulo 28) y "E1. Ejecuta y lee la evidencia (Windows Sandbox)" (capítulo 29).
- Lugar: libro, páginas 371 y 393, y el índice (28.5, 28.6, 29.27 y 29.28). La glosa "(Windows Sandbox)" es la misma en el original en inglés.
- Opciones: A) un solo título en los dos capítulos ("D. Adapta el reto" o "D. Adaptación del reto"); B) dejar las dos formas.
- Pregunta: al pasar del ejercicio a su respuesta, ¿te estorba que el título cambie?

### P23. Una frase sin verbo en una tabla

- Frase: "Tcl documentado. Aquí no entraña riesgo solo porque la tabla es privada."
- Lugar: guías, página 20, celda de una tabla. La primera frase es un fragmento.
- Opciones: A) dejarlo; B) "Está documentado en Tcl. Aquí no entraña riesgo solo porque la tabla es privada."
- Pregunta: ¿se entiende la celda? ¿Cómo la dirías?

### P24. Texto y salida: "tres o cuatro"

- Frase: "Existen cinco métodos. Se ejecutan tres o cuatro de ellos."
- Lugar: libro, página 255, lección de Common Lisp. La salida del programa dice "5 OR methods and 3 ran". El texto y la salida no coinciden a primera vista. Si el original en inglés dice lo mismo, el defecto viene de él.
- Opciones: A) dejarlo; B) cambiarlo por el número que imprime la salida.
- Pregunta: ¿te parece que el texto y la salida se contradicen? Esto es un hecho del libro: solo lo cambia el dueño.

### P25. Primer uso de "oyentes de eventos" sin glosa

- Frase: "diez oyentes de eventos sobre un mismo EventEmitter"
- Lugar: libro, página 173, capítulo 9. La glosa "(*listener*)" aparece cuatro páginas después, en una tabla (página 177).
- Opciones: A) poner "(*listener*)" en el primer uso del texto; B) dejarlo.
- Pregunta: ¿te falta la glosa en la página 173?

## E. Las decisiones tomadas

El dueño del libro aprobó estas decisiones el 2026-11-30. Cada una dice la redacción elegida y qué reemplazó. Si objetas una, dilo y explica por qué.

### P26. D1. El acrónimo BICHO y las cinco fases

- Redacción elegida: "Bicho raro, Impulso, Camino indirecto, Huellas y Octetos", y la frase siguiente, "Mentira, claro."
- Reemplazó: "Bicho raro, Interpreta, Camino indirecto, Hallazgos y Octetos" y "Claro que no.". "Interpreta" era un verbo entre sustantivos, y "Hallazgos" no respondía a la pregunta de la fase ("¿Qué sobrevive al fallo?").
- Lugar: programa, la sección que explica el método y su diagrama; libro, introducción.
- Pregunta: ¿suena bien el acrónimo? ¿"Mentira, claro." tiene gracia?

### P27. D2. El marcador `DEMO ONLY`

- Redacción elegida: se queda `DEMO ONLY` como marcador literal, con la glosa "solo demostración" una vez en cada documento.
- Reemplazó: nada. Es la salida de los programas y no se puede traducir sin tocar el código.
- Pregunta: ¿la glosa se ve natural? ¿Sobra o hace falta?

### P28. D3. La palabra para *callback*

- Redacción elegida: "retrollamada", con "(*callback*)" la primera vez en cada capítulo.
- Reemplazó: "función de devolución de llamada" (96 usos, cinco palabras, hasta en los encabezados).
- Pregunta: ¿"retrollamada" te suena natural, o preferirías "devolución de llamada" o "callback" a secas?

### P29. D4. El nombre del documento del curso

- Redacción elegida: "Programa del curso".
- Reemplazó: "Plan de estudios", que en español es el currículo de toda una carrera.
- Lugar: programa, página 12: "Este programa del curso es un plan."
- Pregunta: ¿"Programa del curso" es el nombre que usaría un profesor? ¿Suena bien "Este programa del curso es un plan."?

### P30. D5. Los enlaces a Wikipedia

- Redacción elegida: enlace al artículo de `es.wikipedia.org` cuando existe, y al inglés con la marca "(en inglés)" cuando no.
- Reemplazó: 192 enlaces con título en español que abrían una página en inglés.
- Pregunta: al abrir un enlace, ¿encuentras lo que el texto promete?

### P31. D6. El crédito de la edición

- Redacción elegida: "Edición en español de *Learn Programming the Weird Way!* (v6), de Jim Lehmer y Ken Astl. Traducción y adaptación hechas con modelos de lenguaje y revisadas por personas. El texto vinculante de la licencia es el archivo `LICENSE`, en inglés."
- Reemplazó: no había crédito. Hoy los PDF imprimen la frase sin "y revisadas por personas". Esas palabras se añaden cuando termines.
- Pregunta: ¿la frase es clara? Y la más importante: cuando termines, ¿podemos decir "revisadas por personas"?

### P32. D7. El subtítulo

- Redacción elegida: "Programas que no deberías escribir. Características de los lenguajes que sí deberías entender."
- Reemplazó: cuatro formas distintas. Dos decían "Funciones", que es un error para *language features*.
- Pregunta: ¿se entiende que "Características" son las de los lenguajes?

### P33. D8. "bicho" como palabra de la casa para *bug*

- Redacción elegida: se queda "bicho", con una frase nueva en la introducción: "En este libro, un *bug* es un bicho. El bicho raro eres tú."
- Reemplazó: nada. El texto ya decía "bicho" 14 veces sin presentarlo. La frase no existe en el original.
- Lugar: libro, introducción.
- Pregunta: ¿funciona el chiste? ¿"bicho" para *bug* te suena natural?

### P34. D9. Un nombre para la disciplina

- Redacción elegida: "informática" en todas partes. "Cómputo" se queda para la acción de computar.
- Reemplazó: "ciencias de la computación" (26 usos) junto a "informática" (55).
- Pregunta: ¿"informática" es la palabra que usan tus colegas?

### P35. D10. Cinco cambios de humor

- Redacción elegida: a) "Contempla el engendro"; b) "Haz esto en producción y te despiden"; c) "SQLite es pura plomería."; d) "Letra chica, pero honesta"; e) "Pst, oye, tú".
- Reemplazó: a) "Contempla la monstruosidad"; b) "Haz esto en producción y estás despedido"; c) "SQLite se encarga de cómo viaja el dato."; d) "Letra pequeña, pero honesta"; e) "Psst, oye, chico".
- Lugar: a) y b) en 21 encabezados de lecciones; d) lección de C# (capítulo 13).
- Pregunta: ¿alguno de los cinco te hace fruncir la nariz? Señala la letra.

### P36. D11. Categorías en las 10 familias congeladas

- Redacción elegida: la prosa usa las palabras en español. Donde el texto muestra la salida literal de una familia congelada, esa salida queda en inglés y el primer lugar de cada capítulo o guía dice: "Esta entrada imprime las categorías en inglés."
- Reemplazó: nombres de categoría en español puestos en el código y en la salida de familias que imprimen inglés (un error que la lectura en frío encontró en las guías). Las tablas pueden mostrar pares como "Meetings (Reuniones)".
- Lugar: libro, la primera aparición en cada capítulo o lección de una familia congelada; guías, la primera aparición en cada guía de lenguaje.
- Pregunta: ¿la nota alcanza para que el lector entienda por qué cambia el idioma?

### P37. D12. Nombres de archivo y andamios

- Redacción elegida: `lessons/ejercicios.md`, `ENTORNO-AISLADO.md`, `docs/ejecutar-con-gradle.md`. Los archivos de traducción pasan a `translation/`.
- Reemplazó: `lessons/exercises.md`, `SANDBOX-SETUP.md` y `docs/running-with-gradle.md`, y los archivos de trabajo que estaban en la raíz.
- Pregunta: ¿"entorno aislado" es la forma en que dirías *sandbox*?

### P38. Regla: "callout"

- Redacción elegida: se queda la palabra, en cursiva. La primera vez en cada capítulo, lección o guía lleva glosa: "*callout* (llamada de salida)". En un encabezado va en cursiva y sin glosa. En un diagrama, sin marcas.
- Reemplazó: "llamadas a código" y "llamada de salida" sin regla fija. *Callout* es el nombre de una característica de PCRE2.
- Lugar: libro, la lección de expresiones regulares (capítulo 23) y los capítulos de conceptos que la citan; guías, la guía de expresiones regulares y las guías que la citan; los diagramas de tar y de sed.
- Pregunta: ¿conviene una traducción como "llamada de salida", o es mejor dejar "callout" sin glosa?

### P39. Regla: "thunk"

- Redacción elegida: se queda la palabra, en cursiva. La primera vez en cada capítulo, lección o guía lleva glosa: "*thunk* (cómputo diferido)". En un diagrama dice "Crear thunks (diferidos)".
- Reemplazó: versiones que traducían la palabra de varias maneras.
- Lugar: libro, capítulo 4; guías, la guía de evaluación, demanda y pereza.
- Pregunta: ¿"cómputo diferido" explica bien un *thunk*? ¿Prefieres otra glosa?

## F. Dos rasgos de estilo

### P40. El marco "Úsalo cuando / Evítalo cuando"

- Frase: "Úsalo cuando: siempre." / "Evítalo cuando: lo trates como un documento que se escribe una sola vez."
- Lugar: libro, capítulos de conceptos (Parte I, capítulos 1 a 10). La lectura en frío vio que, cuando la segunda línea es una advertencia y no un caso de no uso, el marco dice lo contrario de lo que se quiere.
- Opciones: A) dejar el marco con los dos rótulos, y corregir solo los casos dudosos; B) cambiar los rótulos para esos casos ("Error común:", "Cuidado:"), como se hizo en dos conceptos (modelo de amenazas y seguridad por capacidades); C) otro rótulo de uso general.
- Pregunta: lee cuatro o cinco capítulos. ¿Hay otros casos donde "Evítalo cuando" dice lo contrario de lo que debería? Indica los capítulos.

### P41. Series de frases muy cortas

- Frase: "Para cada idea hay una explicación breve y sencilla. Verás por qué existe, por qué se usa y cuándo conviene usarla. También verás cuándo no conviene. Luego verás qué entradas de este repositorio usan esa idea."
- Lugar: libro, apertura de los capítulos de conceptos, y en los tres PDF. Aparece sobre todo en las aperturas de capítulo y en "Para qué sirve esta guía". Se corrigió la apertura de los conceptos y tres líneas de la introducción. El mismo patrón sigue en otras aperturas.
- Opciones: A) dejarlo (el original también usa frases cortas); B) unir las frases de las aperturas en una o dos frases con dos puntos y comas, por ejemplo: "Para cada idea hay una explicación breve: por qué existe, para qué se usa, cuándo conviene y cuándo no, y qué entradas del repositorio la usan."
- Pregunta: ¿se lee como prosa en español o como un texto simplificado? Indica dos o tres aperturas que te suenen peor.

## Defectos de maquetación que ya conocemos

No son preguntas para ti. Los anotamos para que no los repitas. Si te estorban, dilo.

- Guías, página 55: en el diagrama de la lista perezosa de Haskell, la etiqueta del bucle deja "menos]" solo en una línea, y la nota es alta y angosta.
- Libro, páginas 337 y 347: en una caja de un diagrama, "hace" queda solo al final de la línea; en otra nota, ".NET)" queda solo en su línea.
- Libro, página 328: la última palabra de un mensaje del diagrama de tar toca el borde punteado del marco del bucle.
- Libro, página 140: una línea gris pasa por "valor de retorno" y "efecto secundario" y parece un tachado. Es su propia flecha.
- Libro, página 53: la etiqueta "no: bucle" queda a 3 píxeles de la flecha que baja.
- Libro, páginas 53, 72 y 188, y guías, página 119: el texto ancho de los mensajes pasa sobre líneas grises de vida de los diagramas de secuencia.
- Unos 20 diagramas de flujo muestran, tenue, la línea de la flecha detrás de su etiqueta. La herramienta de diagramas lo hace también en el libro en inglés.
- Libro, páginas 25, 200, 203, 339 y 370: páginas casi vacías (las portadas de las partes y el final de un capítulo). Páginas 166 y 167: un trazo de un diagrama pasa 5 pt del margen derecho.
- Libro, página 11: la página termina un cuarto antes, antes de que siga "Qué hace el reto".
