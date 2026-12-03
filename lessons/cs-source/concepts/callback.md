---
title: "Retrollamadas"
chapter: 10
order: 20
---
Una **retrollamada** (*callback*) es una función que le pasas a otro código para que la llame cuando corresponda. Quien la llama decide cuándo y cuántas veces; tú decides qué hacer. El nombre inglés junta *call* (llamar) y *back* (de vuelta). Tú entregas la función y el otro código te la llama de vuelta, enseguida o más tarde, una vez o muchas. Existe porque una biblioteca o un motor suele saber *cuándo* pasa algo (se escribió un registro, una coincidencia llegó a un punto o venció un temporizador). Ese componente no puede saber *qué* quieres hacer al respecto. Las retrollamadas son la puerta que te abre la herramienta.

La retrollamada se puede invocar enseguida, antes de que retorne la función que la recibió (una llamada *síncrona*). También se puede invocar después, desde el bucle de eventos (una llamada *asíncrona*). La primera es una llamada indirecta y se ejecuta en la misma pila de llamadas. La segunda necesita una cola. [[entry:regex-pcre2]] usa el primer tipo: en cada *callout* (llamada de salida), el motor de coincidencias llama a una función de C y espera su respuesta. Luego decide si continúa (`0`) o da por fallida esa rama (`1`). [[entry:tar-gnu-weird]] le da a tar un comando que debe ejecutar en cada punto de control. [[entry:tcl-weird]] registra un comando de Tcl como función SQL, así que un disparador de la base de datos puede llamar al intérprete. En [[entry:javascript]] y [[entry:javascript-weird]], el pulso es una retrollamada de un temporizador. En [[entry:javascript-events]], los oyentes de eventos son retrollamadas que se llaman entre sí a través de un emisor.

- **Úsala cuando:** una herramienta sepa cuándo actuar y tú sepas qué hacer.
- **Evítala cuando:** las retrollamadas se aniden demasiado ("infierno de retrollamadas") o los errores deban volver a quien hizo la llamada. Una excepción lanzada dentro de una retrollamada llega al código que *la llamó*. Puede que ese código no la esté esperando.

**Lee más:**

- [Retrollamada (programación)](https://es.wikipedia.org/wiki/Retrollamada_(inform%C3%A1tica)) (Wikipedia)
- [Eventos: EventEmitter](https://nodejs.org/api/events.html) (documentación de Node.js, en inglés)
