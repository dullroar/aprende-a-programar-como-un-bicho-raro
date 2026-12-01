---
title: "Los lenguajes formales como sustratos de cómputo"
---
Para una lectura avanzada con trazas y experimentos, consulta la [guía de estudio sobre lenguajes formales y máquinas raras](../guias-de-estudio/conceptos/lenguajes-formales-y-maquinas-raras.md) (*weird machines*, cómputos que surgen cuando una notación permite más de lo previsto).

Un lenguaje formal es una notación con reglas estrictas que una máquina puede procesar. En este repositorio se repite la misma sorpresa: una notación diseñada para *una* tarea resulta ser una computadora. Las expresiones regulares se diseñaron para buscar coincidencias en texto. Los motores de Perl, PCRE2 y .NET las convierten en máquinas de búsqueda, una pila y un contador. `sed` es un sistema de reescritura. Make y CMake se diseñaron para ordenar compilaciones y se convirtieron en un bucle que se reinicia y en una máquina de registros. XAML se diseñó para describir una interfaz de usuario y su analizador sintáctico ejecuta métodos.

Este capítulo explica la teoría: la jerarquía de Chomsky (¿qué potencia necesita una máquina para procesar una notación?), el análisis sintáctico, la reescritura, las macros y los lenguajes declarativos. También explica los intérpretes y las máquinas virtuales (una representación más algo que le da comportamiento). Incluye la teoría de categorías, de la cual una pequeña parte sirve para decir con exactitud qué conserva una canalización. Termina con dos ideas de seguridad que explican por qué esto importa fuera del libro. Si un lenguaje de entrada de datos tiene más poder del que sus autores creían, leer los datos de entrada equivale a ejecutar un programa. Consulta [seguridad basada en teoría de lenguajes](#seguridad-basada-en-teoría-de-lenguajes) y [máquinas raras](#máquinas-raras).

**Al terminar este capítulo, podrás:**

- Ubicar una notación en la jerarquía de Chomsky según cuánta máquina necesita.
- Explicar por qué un lenguaje de entrada más potente de lo que sus autores imaginaron convierte la lectura de la entrada en la ejecución de un programa.
- Identificar la máquina rara de una entrada: nombrar la entrada de datos que la impulsa y el cómputo que nadie pretendió, como lo haría la revisión de seguridad de un analizador sintáctico.
