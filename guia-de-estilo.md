# Guía de estilo

Usa esta guía para los README de las entradas, *¡Aprende a programar como un bicho raro!* y sus guías de estudio. Es un resumen para quien colabora. El conjunto completo de reglas está en translation/house-style.es.md.

## Principio de la edición y voz

- Dirígete al lector de tú. Usa "nosotros" para los mantenedores cuando importe quién hizo el trabajo.
- Principio de la edición: la edición nombra su fuente en inglés y, después, se lee como si la hubiera escrito un autor de habla hispana. El inglés queda solo donde es obligatorio: los nombres de archivo como README.md, las palabras clave, los identificadores, la salida de los programas y los nombres de herramientas. Prefiere verbos activos, oraciones directas y ejemplos concretos. Define los términos y las siglas la primera vez que los uses.
- Usa un solo término para cada concepto: el del glosario, translation/glossary.es.yaml. Conserva los títulos juguetones de las lecciones y las bromas del libro. Transcrea el efecto del chiste, no las palabras. En los README de las entradas y en las páginas y guías de lenguajes, escribe *callback* en cursiva y en masculino, y glósalo una sola vez con "(retrollamada)". En el resto del libro, escribe *retrollamada*.
- Escribe "repositorio" en el libro y en las guías de estudio. No uses "repo".

## Ortografía y puntuación

- Sigue la ortografía de la RAE y la ASALE, en español neutro de América Latina. Usa una sola forma para cada palabra.
- Traduce los términos técnicos como indica el glosario. Un identificador de código, una ruta o una salida de programa nunca se traduce.
- Usa mayúscula solo al inicio en los encabezados. "Program Flow" es el nombre fijo de la sección de la entrada del README. No pongas numeración manual en los encabezados de lecciones y objetivos. Los ID de ejercicio, como B13, se mantienen porque los lectores y la clave de respuestas los usan.
- No pongas coma antes de "y" ni de "o" en una lista simple. Usa viñetas o una tabla cuando los elementos sean largos.
- Pon un punto o una coma fuera de un fragmento citado, salvo que el signo pertenezca a la cita. Una oración completa entre comillas lleva su propio signo de puntuación.
- Escribe comillas y apóstrofos rectos en Markdown. Empareja siempre los signos de apertura y de cierre de interrogación y de exclamación. Usa una oración nueva para dividir la prosa donde iría una raya. Conserva la puntuación en los nombres propios y en los ejemplos literales.
- Escribe los rangos en prosa con "de … a …", como en "de 10 a 19". Escribe las unidades en prosa con todas sus letras, como en "40 horas" y "jornada de 8 horas". Da formato de código a la notación literal y a la salida. En la prosa aritmética usa × para la multiplicación.
- Usa comillas invertidas para los identificadores literales y los ID de entrada. En la lista de entradas con que abre un capítulo usa rutas del repositorio como `src/forth`. Usa AWK, Make y Ex para los lenguajes y nombres de ejecutables en minúsculas como `awk`, `gawk`, `find`, `tar`, `ed`, `sed` y `busybox`.

## Redacción y evidencia de los retos

- Conserva la primera tarjeta que lleva el total a más de 40. El bucle se detiene cuando el total pasa de 40. Un total de exactamente 40 continúa. Indica cuándo una entrada concreta difiere de esa regla.
- Usa tres etiquetas en negrita en la prosa. **garantizado** se refiere a una especificación con nombre o a una API documentada. **permitido por la implementación** depende de una implementación, una plataforma o una versión concretas. **aprovechado por accidente** se apoya en un comportamiento que nadie promete. Da la evidencia y su ámbito en texto sencillo. Usa `accidentally-exploited` como valor del frontmatter.
- Empieza el texto de la entrada `teaches:` con una cláusula en minúsculas que comience con "que". Si el README tiene la línea **Te enseña:**, haz que coincida exactamente con el frontmatter.
- En una fuente de concepto, empieza la guía práctica con **Úsalo cuando:** y **Evítalo cuando:**. Usa una etiqueta más específica si aporta información.

## Guías de estudio

- Usa Español Técnico Simplificado para lectores avanzados. Prefiere verbos literales, una idea por oración y un máximo de 29 palabras en una oración descriptiva. Usa una lista o una tabla para una serie larga.
- Sigue la [plantilla de la guía](lessons/guias-de-estudio/README.md#cómo-funciona-cada-guía). Empieza "El reto compartido" con el párrafo estándar de especificación. Pon los detalles propios de la entrada y las excepciones en el párrafo siguiente.
- Empieza una pregunta de Evidencia con un hablante con nombre y una afirmación concreta. Usa este patrón: Una revisora dice: "El total se queda en 40". Diseña una prueba que pueda fallar.
- Guarda los comandos de compilación y las notas para colaboradores en [la guía de compilación](lessons/book/README.md#compilación-de-las-guías-de-estudio).

## Fuente y publicación

Edita prosa y metadatos del README de cada entrada en `src/`, las fuentes de conceptos en `lessons/cs-source/` y el Markdown de lecciones o guías escrito a mano. Regenera `lessons/informatica/` y los bloques generados marcados. La [guía de compilación](lessons/book/README.md) tiene los comandos para comprobar y recompilar ambos volúmenes a partir de esas fuentes.
