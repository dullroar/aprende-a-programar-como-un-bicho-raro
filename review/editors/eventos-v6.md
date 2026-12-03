# Tarea para la instructora o el instructor: eventos y retrollamadas

Esta tarea es corta. Cabe en el paquete que ya recibes (`README.md`, `formato.md` y `pendientes.md`). Si ya mandaste comentarios sobre esos textos, no repitas lo que ya dijiste. Responde solo lo que falte o lo que cambió en esta revisión.

## Qué texto leer

Lee el Markdown de esta revisión de Git: `59517caad2ef24a5527f45dd8a292e31776f380d`. Los PDF finales se hacen después. Si el paquete trae un PDF, la página puede ser distinta. Busca la cita.

Son tres textos. Los enlaces son relativos a la raíz del repositorio.

1. El capítulo: [`lessons/informatica/10-eventos-retrollamadas-y-flujo-de-control-reactivo.md`](../../lessons/informatica/10-eventos-retrollamadas-y-flujo-de-control-reactivo.md) (capítulo 10 del libro).
2. La guía de conceptos: [`lessons/guias-de-estudio/conceptos/eventos-retrollamadas-y-control-reactivo.md`](../../lessons/guias-de-estudio/conceptos/eventos-retrollamadas-y-control-reactivo.md).
3. El README de la entrada Events: [`src/javascript-events/README.md`](../../src/javascript-events/README.md).

## Paso 1: lectura sin guía

Lee primero el capítulo y la guía, sin mirar las preguntas de abajo. Anota lo que te frene. Luego lee el README de Events. Marca lo que suene traducido, lo que sea impreciso o lo que no se entienda. Usa los seis tipos de problema de `formato.md`.

## Paso 2: preguntas

Para cada punto, da un lugar, una cita y una propuesta de redacción. Si el texto está bien, escribe "sin cambio" y di por qué.

1. **P28, "retrollamada".** El libro usa "retrollamada" y pone "(*callback*)" la primera vez. ¿Suena natural en estos tres textos? ¿Preferirías "devolución de llamada" o "callback" sin traducir? Mira la pregunta P28 de `pendientes.md`.
2. **P12, "oyente".** Cuando el referente es claro, el texto dice "oyente" y no "oyente de eventos". ¿Se entiende? ¿Dónde sigue repetido "oyente de eventos" y pesa? El capítulo todavía lo repite en varias frases (por ejemplo en la tabla de comparación y en la lista de reglas de `emit`).
3. **P25, glosa en el primer uso.** ¿Aparece "(*listener*)" donde la necesitas, en el primer uso de cada texto? Dinos si te falta en el capítulo, en la guía o en el README.
4. **Glosas de primer uso.** Revisa "retrollamada (*callback*)", "oyente (*listener*)" y cualquier otro término con glosa. ¿La glosa está donde hace falta? ¿Sobra alguna?
5. **Exactitud técnica.** ¿Son correctas las afirmaciones sobre `emit` (llamada síncrona), `setImmediate` (turno posterior del bucle de eventos), la pila y las excepciones? ¿Algún paso de la traza no se puede seguir?
6. **Español natural.** Marca las frases que suenan calcadas del inglés. Propón una frase o una palabra mejor.
7. **La transcripción impresa.** En el README de Events, la salida del programa tiene líneas en inglés (por ejemplo `DEMO ONLY` y `committed`) y categorías en español. Una nota en español, antes de la transcripción, explica por qué. ¿La nota basta? ¿La transcripción ayuda al estudiante a seguir el programa, o lo confunde?

## Formato de la respuesta

Usa este bloque para cada punto. No pongas nombre, correo, institución ni otros datos personales.

```text
Punto: <número del 1 al 7, o P12, P25, P28>
Texto: <capítulo, guía o README>
Lugar: <sección o encabezado, y número de línea si lo tienes>
Cita: "<frase exacta>"
Problema: <tipo de 1 a 6, o "sin cambio">
Propuesta: "<tu redacción>" o "sin cambio, porque <motivo>"
```

Cada uno de los siete puntos y de los tres textos necesita una respuesta. Una respuesta "sin cambio" también cuenta. Escribe al final una línea con el rol de quien responde (por ejemplo "instructor de informática"), sin nombre.

## Para el dueño del libro

- Esta tarea no registra el envío ni la recepción. Son dos hechos distintos. Anota el envío en `plans/v4-es-2/records/z01-sent.md` cuando exista. Anota la respuesta cuando llegue.
- El README de Events ya usa "oyente" donde el referente es claro. El capítulo y la guía de JavaScript todavía repiten "oyente de eventos" en varias frases. Fueron hallazgos del paso 07 y no se corrigieron allí.
