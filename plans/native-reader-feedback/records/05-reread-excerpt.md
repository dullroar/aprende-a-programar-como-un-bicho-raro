# Relectura corta: antes y después

Lector: R1. Estado: borrador para que el responsable lo envíe. Fecha: 2026-12-03.

Hola. Gracias otra vez por tu primera revisión. Te pedimos unos diez minutos más. Aquí hay tres pasajes, cada uno con el texto de antes y el de ahora. Dos ya están aplicados en el libro. El tercero es solo una propuesta. Léelos con calma y contesta las preguntas del final. No hace falta que corrijas nada: dinos qué se entiende mejor y por qué.

## 1. Un pasaje junto al código (ya aplicado)

Este texto está en la página de tar del libro, en la sección "Por qué importa este mecanismo". Ahora, en las páginas que hablan de código, usamos el término en inglés primero, con la palabra en español entre paréntesis la primera vez.

**Antes**

> Los pulsos son llamadas a una retrollamada (*callback*), una función que tar ejecuta para el programa. El programa no espera esos eventos.

**Ahora**

> Los pulsos son llamadas a un *callback* (retrollamada): una función que le pasas a otro código para que la llame cuando corresponda. Aquí ese otro código es tar. El programa no espera esos eventos.

## 2. La definición en el capítulo de conceptos (ya aplicada)

Este texto está al inicio de la sección "Retrollamadas" del capítulo sobre eventos. Aquí el término sigue siendo "retrollamada", con *callback* entre paréntesis. Hemos añadido tu idea de separar la palabra en *call* y *back*.

**Antes**

> Una **retrollamada** (*callback*) es código que entregas a otro componente para que lo llame después. Quien llama decide cuándo y tú decides qué hacer.

**Ahora**

> Una **retrollamada** (*callback*) es una función que le pasas a otro código para que la llame cuando corresponda. Quien la llama decide cuándo y cuántas veces; tú decides qué hacer. El nombre inglés junta *call* (llamar) y *back* (de vuelta). Tú entregas la función y el otro código te la llama de vuelta, enseguida o más tarde, una vez o muchas.

## 3. Un párrafo del programa del curso (propuesta, aún no aplicada)

Este texto está en la sección "El semestre como algoritmo". Probamos unir dos oraciones cortas con dos puntos, porque pensamos que así se lee como una sola idea. **Propuesta, aún no aplicada:** el libro todavía tiene el texto de la izquierda.

**Texto actual**

> El curso sigue las reglas que enseña. No usa una variable como contador. La fase es el estado, como en los programas que leerás. Una revisión al final decide si el curso se detiene. Si la revisión falla, la segunda pasada vuelve a empezar en B.

**Propuesta**

> El curso sigue las reglas que enseña. No usa una variable como contador: la fase es el estado, como en los programas que leerás. Una revisión al final decide si el curso se detiene. Si la revisión falla, la segunda pasada vuelve a empezar en B.

## Preguntas

1. En el pasaje 1, ¿entiendes mejor el *callback* con el término en inglés primero, o con "retrollamada" primero como antes? Si buscaras la palabra en la documentación o en un mensaje de error, ¿cuál escribirías?
2. En los pasajes 1 y 2, ¿puedes decir quién llama a la función y cuándo? ¿Te queda claro que la llamada puede ser inmediata o posterior, una vez o muchas?
3. En el pasaje 2, ¿te ayuda la explicación de *call* y *back* a recordar el término, o te hace pensar que la llamada siempre ocurre más tarde?
4. En el pasaje 3, ¿la propuesta se lee como una sola idea? ¿Te suenan naturales los dos puntos, o te parecen rígidos?
