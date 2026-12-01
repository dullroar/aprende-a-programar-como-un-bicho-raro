---
title: "Expresiones regulares"
chapter: 5
order: 20
---
Una expresión regular es un patrón compacto para un conjunto de cadenas de texto. Stephen Kleene describió la idea en la década de 1950. Ken Thompson la incorporó a los editores de texto. De allí llegó a `grep`, `sed`, `awk` y a todos los lenguajes modernos. Existe porque buscar texto es una de las tareas más comunes. Los motores modernos de expresiones regulares añaden funciones como las referencias hacia atrás, las comprobaciones de contexto y los *callouts* de código (llamadas de salida). La mayoría funciona por *retroceso*: prueba un camino y, si falla, retrocede y prueba otro. Ese diseño le da potencia al motor y hace que algunos patrones sean muy lentos. Este repositorio usa cinco motores como cinco computadoras distintas. Consulta [la lección sobre expresiones regulares](../lenguajes/regex.md).

- **Úsalas cuando:** separes texto en unidades, valides un formato simple o busques en registros.
- **Evítalas cuando:** los datos estén anidados o un atacante elija la entrada de datos y el motor use retroceso (consulta [[redos]]).

**Lee más:**

- [Expresión regular](https://es.wikipedia.org/wiki/Expresi%C3%B3n_regular) (Wikipedia)
- [Construcción de Thompson](https://es.wikipedia.org/wiki/Algoritmo_de_Thompson) (Wikipedia)
- [Estrella de Kleene](https://es.wikipedia.org/wiki/Clausura_de_Kleene) (Wikipedia)
- [Expresiones regulares](https://developer.mozilla.org/es/docs/Web/JavaScript/Guide/Regular_expressions) (MDN), una guía práctica de la notación
