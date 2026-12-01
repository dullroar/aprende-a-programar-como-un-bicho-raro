---
title: "Grafos de dependencias"
chapter: 6
order: 70
---
Un grafo de dependencias tiene un nodo por elemento y una flecha para decir "esto necesita aquello". Si no tiene ciclos, es un grafo dirigido acíclico. Una *ordenación topológica* da un orden que siempre funciona: primero construye lo que los demás elementos necesitan. Así las herramientas hacen solo el trabajo necesario, en el orden correcto y en paralelo cuando pueden. Make, los gestores de paquetes, las hojas de cálculo y los planificadores son motores de dependencias. Lo inusual de [[entry:make-gnu]] es que el grafo puede *cambiar durante el recorrido*: Make vuelve a generar un makefile incluido y empieza de nuevo con el grafo nuevo. Ese reinicio es el bucle.

```mermaid
flowchart LR
    accTitle: Un grafo de dependencias indica qué se debe recalcular cuando cambia una entrada de datos
    accDescr: Cada flecha de este grafo va de una entrada de datos al elemento que se construye a partir de ella. Tanto las tarjetas sin procesar como las categorías alimentan las filas. Las filas alimentan el informe y la gráfica. El nodo de categorías cambió y tiene un borde grueso. Hay que recalcular todo lo que depende de categorías: filas, informe y gráfica. Las tarjetas sin procesar no dependen del cambio, así que se reutiliza su valor anterior.
    raw["tarjetas sin procesar: intactas, se reutilizan"] --> rows["filas: recalcular"]
    cat["categorías: cambiaron"] --> rows
    rows --> rep["informe: recalcular"]
    rows --> chart["gráfica: recalcular"]
    classDef changed stroke-width: 4px
    class cat changed
```

Aquí cada flecha va de una entrada de datos al elemento que se construye a partir de ella. Así los cambios viajan por las flechas. (Algunos libros dibujan la flecha al revés, de un elemento al que necesita. Los hechos son los mismos). Solo cambió `categories` (categorías), así que solo hay que rehacer lo que depende de ese nodo. `raw cards` (tarjetas sin procesar) conserva su resultado anterior. El grafo dice qué se *debe* recalcular, pero no cuándo llegan los valores. Para eso, consulta [[dataflow-programming]].

- **Úsalo cuando:** el problema tenga la forma "A debe ir antes de B".
- **Evítalo cuando:** las dependencias formen un ciclo o el grafo deje algunas implícitas. Una dependencia oculta da resultados incorrectos en las compilaciones incrementales.

**Lee más:**

- [Grafo de dependencias](https://en.wikipedia.org/wiki/Dependency_graph) (Wikipedia, en inglés)
- [Grafo dirigido acíclico](https://es.wikipedia.org/wiki/Grafo_ac%C3%ADclico_dirigido) (Wikipedia)
- [Ordenación topológica](https://es.wikipedia.org/wiki/Ordenamiento_topol%C3%B3gico) (Wikipedia)
