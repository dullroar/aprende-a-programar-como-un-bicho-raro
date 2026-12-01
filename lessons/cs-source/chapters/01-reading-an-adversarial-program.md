---
title: "Cómo leer un programa adversarial"
---
Para una lectura avanzada con trazas y experimentos, consulta la [guía de estudio sobre la lectura de programas adversariales](../guias-de-estudio/conceptos/lectura-de-programas-adversariales.md).

Los programas de este libro son *adversariales* a propósito: se comportan como lo haría un atacante. Hacen cosas que el código no debería hacer: ejecutar código durante una coincidencia de una expresión regular, llamar a métodos durante el análisis sintáctico de un archivo de marcado y reescribir sus propios destinos de salto. Puedes estudiarlos con seguridad por la forma en que este repositorio los maneja. Cada entrada escribe datos ficticios marcados con **DEMO ONLY** y se ejecuta en un [entorno aislado](../../SANDBOX-SETUP.md) (*sandbox*) que limita el acceso al sistema anfitrión. Durante la revisión, el código se trata como no confiable hasta que alguien lo lee y lo entiende.

Este capítulo presenta el modelo de seguridad del lector. Propone dos hábitos. Primero, **lee el programa raro al lado de su versión ordinaria**: [`cobol`](../../src/cobol/README.md) junto a [`cobol-weird`](../../src/cobol-weird/README.md) y [`haskell`](../../src/haskell/README.md) junto a [`haskell-weird`](../../src/haskell-weird/README.md). La diferencia te muestra el costo exacto de la pirueta. Segundo, **pregunta qué clase de promesa respalda cada truco**: comportamiento garantizado, permitido por la implementación o aprovechado por accidente (consulta la [introducción](../introduccion.md#tres-tipos-de-conocimiento)). Los temas que siguen son las ideas de seguridad y revisión que sustentan esos hábitos. Entre ellas está la que ilustran las entradas de tar: la autoridad proviene del comando que ejecuta un programa y no de los datos que lee ([[capability-security]]).

**Al terminar este capítulo, podrás:**

- Explicar por qué un programa no confiable solo se puede estudiar con seguridad dentro del entorno aislado, y nombrar el hábito de revisión que aplicas antes de ejecutarlo.
- Comparar una entrada rara con su versión ordinaria y decir cuál es el costo de la pirueta.
- Clasificar un truco como garantizado, permitido por la implementación o aprovechado por accidente, y explicar por qué la autoridad viene del comando que ejecuta un programa y no de los datos que lee.
