---
title: "Flujo de control y continuaciones"
---
Para una lectura avanzada con trazas y experimentos, consulta la [guía de estudio sobre el estado y el control más allá de las variables](../guias-de-estudio/conceptos/estado-y-control-mas-alla-de-las-variables.md).

"¿Qué se ejecuta después?" es una de las dos preguntas básicas sobre cualquier programa. (La otra es "¿qué recuerda?", en el capítulo "Estado más allá de las variables".) La mayoría de los lenguajes la responden con un contador de programa y una pila de llamadas. La mayoría de los programadores no vuelve a pensar en ella. Las entradas de este libro guardan el control en otro lugar, de modo que puedes verlo con claridad.

En COBOL, el control reside en el destino de un `GO TO` que `ALTER` puede cambiar. En Forth, reside en la posición de lectura del intérprete, `>in`, que el programa puede mover hacia atrás. En GNU Make, reside en el conjunto de archivos que existen. La compilación se reinicia cuando se vuelve a generar un makefile. En XAML, reside en el orden de los elementos del documento. Cada mecanismo es una *continuación* disfrazada: el resto del cómputo se guarda en algo distinto de un marco de pila. Este capítulo te da el vocabulario: programación estructurada, recursión, puntos fijos, corrutinas, continuaciones y código automodificable. Termina con una idea sobre *cuándo* se ejecuta el código: los relojes lógicos, que miden el tiempo contando eventos. Las entradas de tar la usan. En otro capítulo de esta parte verás los eventos, las funciones de devolución de llamada (*callback*) y el bucle de eventos, donde otro componente invoca tu código.

**Al terminar este capítulo, podrás:**

- Nombrar dónde guarda una entrada su control (el destino de un `GO TO`, la posición de lectura, el conjunto de archivos que existen) y trazar un paso de ese control.
- Explicar una continuación como el resto del cómputo guardado en algo distinto de un marco de pila, y dar un ejemplo.
- Predecir qué cambia en el paso siguiente cuando el código reescribe su propio destino de salto o cuando una compilación se reinicia.
