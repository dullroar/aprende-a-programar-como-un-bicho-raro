# JavaScript

Entradas: [`src/javascript`](../../src/javascript/README.md) (el `for` sin cuerpo del original, en Node.js), [`src/javascript-weird`](../../src/javascript-weird/README.md) (clausuras (*closures*), funciones que conservan su entorno, y un iterador perezoso, sin sentencia de bucle) y [`src/javascript-events`](../../src/javascript-events/README.md) (diez escuchadores de eventos en un `EventEmitter`, sin sentencia de bucle ni canalización). JavaScript es el lenguaje del navegador y con Node.js también es un lenguaje de scripting de propósito general en el servidor. Su sentencia `for` es el `for` de C: tres cláusulas y un cuerpo. Aquí el cuerpo está vacío y las tres cláusulas son todo el programa.

Para una ruta de lectura avanzada con trazas y experimentos, consulta la [guía de estudio de JavaScript](../guias-de-estudio/lenguajes/javascript.md).

**Al terminar esta lección, podrás:**

- Encontrar el cuerpo del bucle de un `for` con cuerpo vacío, y el estado en una clausura o en un escuchador de eventos.
- Explicar cómo las clausuras guardan estado oculto y cómo los escuchadores de eventos deciden qué se ejecuta a continuación.
- Nombrar el costo: un iterador agotado que no devuelve nada y no da ningún error, efectos dentro de `map` y un emisor sin contrapresión.

## Qué hace especial a JavaScript

| Característica | Qué enseña |
| --- | --- |
| `for (init; test; update) body` | Un bucle consta de tres expresiones y una sentencia. El orden es fijo: inicialización una vez; luego prueba, cuerpo, actualización, prueba, cuerpo, actualización, hasta que la prueba sea falsa. |
| El operador coma `(a, b)` | Evalúa ambos y devuelve el segundo. Permite que una expresión haga varias cosas en orden. Así la cláusula del iterador añade una tarjeta *y* la guarda. |
| Valores verdaderos o falsos y `&&`, `?:` | Una prueba puede ser cualquier valor, y `a ? b : c` es una expresión, no una sentencia. Por eso la regla de parada puede ser un valor y un efecto secundario puede estar en la rama falsa. |
| `let` en un encabezado `for` | La variable del bucle se copia en cada iteración. Una clausura creada en el cuerpo ve su propia copia. Una copia de una *referencia a un objeto* apunta al mismo objeto, así que el estado se comparte. |
| Funciones flecha y clausuras | Una función lleva consigo las variables que la rodean. El generador aleatorio con semilla es una clausura sobre un número. |
| Iteradores y el protocolo de iteración | Un objeto con `[Symbol.iterator]()` y un método `next()` puede consumirse con `for...of`, con propagación o con `Iterator.from(...).map(...)`. El *consumidor* decide cuántos valores pedir. |
| Node.js: el bucle de eventos | JavaScript se ejecuta en un solo hilo. Los temporizadores se activan solo cuando termina el código actual. El pulso funciona porque el bucle termina primero. |

## El for sin cuerpo en Node

### Contempla el engendro

```bash
sandbox/container/run-image.sh src/javascript
```

Una sentencia de unas 80 líneas. El cuerpo está vacío. No se declara ninguna función en el archivo.

### ¿Cómo demonios funciona eso?

- **El inicializador construye el estado.** Un `let i = ...` contiene una lista de horas, la base de datos, el reloj y un generador aleatorio con semilla. Un `for` permite una declaración, así que el estado es un objeto. El objeto global Web Crypto proporciona una semilla mediante `crypto.getRandomValues` cuando `SEED` no está definido. `randomInt` es una exportación independiente de `node:crypto`.
- **La condición es la regla de parada y el informe.** `total <= 40 ? true : (print, false)`. Mientras indica `true`, el bucle continúa. Cuando indica `false`, ya imprimió el resultado.
- **El iterador hace el trabajo.** Obtiene las horas y guarda la tarjeta. Después de la prueba inicial, cada actualización guarda su tarjeta antes de la siguiente prueba. Por eso se incluye la tarjeta que cruza el tope.
- **Un temporizador produce la animación.** En una terminal, `setInterval` hace pulsar la línea DEMO ONLY. Solo comienza después del bucle, así que no puede retrasar las tarjetas.

El [README](../../src/javascript/README.md#cómo-funciona-el-truco) contiene la tabla de lo que hacía el programa de C# y lo que hace este, además de una comparación medida con el original.

### ¿Qué acabamos de aprender?

- **El orden de evaluación es el programa.** Inicialización, prueba, cuerpo, actualización: el orden es el flujo de control y puedes poner efectos secundarios en cualquier cláusula.
- **Una expresión condicional es un valor.** `?:` y `&&` eligen entre expresiones, así que pueden elegir entre *efectos*.
- **El estado tiene que vivir en un lugar que sobreviva a una iteración.** Un número `let` se copiaría. Un objeto se comparte.
- **El bucle de eventos es un segundo bucle.** Primero se ejecuta `for` hasta el final. Después se ejecuta el temporizador. No se intercalan.
- **La coma tiene dos significados.** En una declaración separa declaradores. En una expresión es un operador. C# permite mezclar los dos en un inicializador. JavaScript no.

Etiquetas: el comportamiento de la semántica de `for`, `?:`, `&&`, el operador coma y las clausuras es **garantizado** por la especificación ECMAScript. `node:sqlite` es una API de Node.js, fuera del estándar del lenguaje (**permitido por la implementación**).

### Haz esto en producción y te despiden

- **Un `for` con cuerpo vacío esconde el programa en su encabezado.** Nadie puede encontrar el cuerpo del bucle porque no existe.
- **Los efectos secundarios en una condición son un bicho a punto de aparecer.** Si la prueba se ejecuta dos veces, el resultado se imprime dos veces.
- **El objeto de estado es una variable global disfrazada.** Cualquier cosa puede acceder a él.

Usos legítimos: `for (;;)` con un `break` y una coma en una cláusula de actualización para dos contadores.

### Ahora rómpelo tú

Mira el [ejercicio B20](../exercises.md#b20-javascript-lee-las-cláusulas-mueve-el-límite-y-haz-fallar-la-comprobación-de-estructura-verificado).

## Clausuras hasta el fondo

### Contempla el engendro

```bash
sandbox/container/run-image.sh src/javascript-weird
```

Sin `for`, sin `while`, sin `this`. El algoritmo consta de tres clausuras de una línea cada una. El programa es una canalización: `Iterator.from(...).map(...).map(...).toArray()`.

### ¿Cómo demonios funciona eso?

- **Una clausura es una máquina de estados.** `machine(nextHours)` devuelve una función. Recuerda un conteo, un total y una bandera de parada en variables que solo ella puede alcanzar. Cada llamada crea la siguiente tarjeta.
- **El protocolo de iteración es el bucle.** Un objeto con un método `next()` que dice `{ done: true }` cuando termina. `toArray()` sigue preguntando hasta que escucha eso.
- **La regla de parada es una variable.** `over = total > 40`, fijada en la misma llamada que crea la tarjeta que cruza el tope. Después, la máquina responde `undefined` y termina el flujo.
- **La demanda decide.** No se sortea nada hasta que algo lo pide. `take(1)` sortea una tarjeta. `toArray()` las sortea todas.
- **`reduce` es el plegado que no puede detenerse.** Se ejecuta para cada elemento. Así suma la lista terminada y la parada se hace en otro lugar.

El [README](../../src/javascript-weird/README.md#cómo-funciona-el-truco) tiene el diagrama de la clausura, una tabla de cinco formas de detenerse y una comparación del C# original, el `for` sin cuerpo y este.

### ¿Qué acabamos de aprender?

- **Una clausura es una función más su entorno.** La sintaxis lambda por sí sola no es una clausura que importe. Sí lo es una función que cambia una variable que perdura después de la llamada.
- **Las clausuras capturan variables, no valores.** Dos clausuras sobre una variable la comparten. Cada llamada a una fábrica crea variables nuevas.
- **`this` no es una variable capturada.** Separa un método y perderá su `this`. Una clausura conserva lo que capturó.
- **Una clausura no es una continuación.** Se puede llamar de nuevo. No puede reanudar algo por la mitad ni volver atrás.
- **La evaluación diferida y la inmediata producen los efectos en distinto orden.** `Iterator.from(xs).map(a).map(b)` ejecuta `a1 b1 a2 b2`. `xs.map(a).map(b)` ejecuta `a1 a2 b1 b2`. Con funciones puras nadie puede distinguirlos. Con efectos sí se puede. Por eso la ley "map preserva la composición" necesita funciones puras.
- **Solo algunas operaciones pueden detenerse antes.** `some`, `find`, `take` y una fuente que dice `done` pueden hacerlo. `reduce` no puede. Un `throw` sí puede, pero es la herramienta equivocada.

Etiquetas: las clausuras, las funciones flecha y el protocolo de iteración están en la especificación ECMAScript. También lo están los auxiliares de iteradores desde ECMAScript 2025 (**garantizado**). `node:sqlite`, el momento de `WeakRef` y `--expose-gc` son detalles del motor y de Node, usados solo en la comprobación.

### Haz esto en producción y te despiden

- **Los efectos dentro de `map` sorprenden.** Un lector espera que `map` sea pura. Esta guarda filas.
- **Es difícil inspeccionar el estado oculto.** Un depurador muestra las variables capturadas, pero `console.log` de la función no las muestra.
- **Un iterador agotado es una trampa.** Una segunda pasada no devuelve nada, sin ningún error.

Usos legítimos: clausuras para estado privado, fábricas de funciones configuradas y canalizaciones diferidas para flujos demasiado grandes para almacenarlos. También `some`/`find` para "detenerse en el primero".

### Ahora rómpelo tú

Mira el [ejercicio B21](../exercises.md#b21-javascript-más-raro-mueve-la-regla-de-parada-a-una-clausura-closure-y-observa-la-demanda-verificado).

## Escuchadores de eventos hasta el fondo

### Contempla el engendro

```bash
sandbox/container/run-image.sh src/javascript-events
```

Sin `for`, sin `while`, sin canalización ni fábrica de clausuras. El inicio visible ocupa una línea, `program(realWorld()).emit('start')`. Todo lo demás es un escuchador de eventos: una función pequeña que Node llama cuando llega un evento.

### ¿Cómo demonios funciona eso?

- **Un escuchador de eventos hace una cosa y emite el siguiente evento.** `generate` sortea una tarjeta y emite `card-created`. `card-created` la guarda y emite `card-saved`. `card-saved` actualiza el total y emite `total-updated`. `total-updated` es la regla de parada.
- **`emit()` es una llamada.** Ejecuta cada escuchador de eventos del evento, en orden, antes de regresar. El escuchador está encima de quien lo llama en la pila de llamadas.
- **`setImmediate()` es una solicitud.** `total-updated` no vuelve a emitir `generate`. Se lo pide al bucle de eventos. Node lo ejecuta en un turno posterior, cuando la pila está vacía. Sin eso, cada tarjeta añadiría marcos a la pila y una ejecución larga terminaría con un `RangeError`.
- **El guardado va primero.** `node:sqlite` es síncrono, así que la fila se escribe cuando `run()` regresa. Solo después cambia el total acumulado.
- **Un fallo es un evento.** Cada escuchador de eventos captura su propia excepción emitida y emite `failed`. `failed` revierte la transacción, cierra la base de datos, imprime una línea y elimina todos los escuchadores de eventos.

El [README](../../src/javascript-events/README.md#cómo-funciona-el-truco) contiene la tabla de eventos, la traza y la comparación con las otras dos entradas de Node.

### ¿Qué acabamos de aprender?

- **El flujo de control puede ser un conjunto de registros.** El orden del programa está en los nombres de los eventos y en lo que emite cada escuchador de eventos.
- **`emit()` síncrono no es el bucle de eventos.** Un emisor es una tabla de escuchadores de eventos y una función que los llama. La cola y el bucle pertenecen a Node.
- **Un turno es la unidad de planificación.** Todo lo que hay en un turno se ejecuta hasta terminar antes de que empiece otra cosa. Una retrollamada (*callback*) que tarda mucho bloquea el resto.
- **Los errores suben por la pila de llamadas.** El `throw` de un escuchador de eventos llega a quien llamó a `emit`. Si es una retrollamada programada, nadie lo captura. Por eso cada escuchador de eventos necesita su propio `try`.
- **El nombre `error` es especial.** `emit('error', e)` sin un escuchador de eventos lanza `e`.
- **La limpieza forma parte del diseño.** Un escuchador de eventos, temporizador o inmediato que queda pendiente mantiene vivo un proceso o provoca una fuga.

Etiquetas: la llamada síncrona de `EventEmitter` y su orden, así como la ejecución de `setImmediate()` después de la operación actual, son comportamiento documentado de Node (**garantizado**). Consulta la [documentación de `events`](https://nodejs.org/api/events.html) de Node.js (en inglés). El orden de `setImmediate` frente a `setTimeout(fn, 0)` no está prometido en todas partes, así que el programa no depende de él.

### Haz esto en producción y te despiden

- **Un escuchador de eventos por evento es una llamada a función con pasos extra.** Si solo una parte puede tener interés, llámala.
- **El orden es difícil de ver.** Un lector debe encontrar cada `emit` para saber qué sigue a qué.
- **No hay contrapresión.** Un emisor sigue emitiendo. Este programa es seguro solo porque cada tarjeta espera a la anterior.
- **Los escuchadores de eventos que cambian los escuchadores durante un `emit`** hacen difícil predecir el orden. Este programa elimina sus escuchadores solo al final.

Usos legítimos: muchas partes pueden tener interés en una cosa (el `request` de un servidor, el `click` de una interfaz), el remitente no debe conocer a los destinatarios y el trabajo es de entrada y salida que no debería bloquear el hilo.

### Ahora rómpelo tú

Consulta el [ejercicio B22](../exercises.md#b22-javascript-dirigido-por-eventos-predice-la-traza-y-luego-elimina-el-límite-verificado) y el capítulo [Eventos, retrollamadas y flujo de control reactivo](../informatica/10-eventos-retrollamadas-y-flujo-de-control-reactivo.md).

<!-- BEGIN GENERATED program-flow:languages/javascript.md -->
## How each program runs

Each picture below is the `## Program Flow` section of an entry's README, copied here by the build. It shows how that program makes the work happen: what the language, runtime or tool really does. [The introduction](../introduccion.md#qué-hace-el-reto) shows what the challenge asks for and where entries differ.

### Program flow of `javascript`

From [`javascript`](../../src/javascript/README.md) ([source section](../../src/javascript/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: javascript: a for statement in Node whose condition prints the result and the event loop keeps the pulse alive
    accDescr: A flowchart. The initializer builds one object literal with the seed generator, the SQLite database and the categories. The condition sums the hours with reduce and is true while the total is 40 or less. Then the empty body runs and the iterator pushes random hours and inserts a card with the comma operator. When the condition is false, a comma expression prints the result, starts a setInterval timer if the output is a terminal, and yields false, so the for ends. Node does not exit yet, because the timer is still registered. The event loop runs the timer callback, which pulses the DEMO ONLY line and then clears the timer, so Node exits.
    A["Initializer: one object literal holds seed, SQLite, categories, state"] --> B{{"Condition: reduce sum <= 40?"}}
    B -->|true| C["Empty body"]
    C --> D["Iterator, comma operator: push hours, insert the card"]
    D --> B
    B -->|false| E["Comma expression: console.log the result, setInterval if a terminal, value false"]
    E --> F["The for ends; the call stack empties"]
    F --> G["Event loop runs the timer callback: pulse the DEMO ONLY line"]
    G --> H["clearInterval: nothing is left, Node exits"]
```

**What this shows:** the three clauses of a `for`, where the condition is a conditional expression that does the final work when it is false. The only asynchronous part is the pulse. Until the `for` is over, everything runs synchronously on one call stack.

**Why this mechanism matters:** the program has a loop, a stop and a second phase, and the second phase exists only because a timer keeps the event loop alive. Without a terminal there is no timer, and Node exits as soon as the `for` ends. The other two Node entries make this scheduling the point: [`javascript-weird`](../../src/javascript-weird/README.md) (closures) and [`javascript-events`](../../src/javascript-events/README.md) (listeners).

### Program flow of `javascript-events`

From [`javascript-events`](../../src/javascript-events/README.md) ([source section](../../src/javascript-events/README.md#flujo-del-programa)).

```mermaid
sequenceDiagram
    accTitle: javascript-events: emit is a call, setImmediate is a later turn
    accDescr: A sequence diagram. The main module emits start. The listener for start opens the database, begins a transaction and saves the run, then asks the event loop for the generate event on a later turn with setImmediate. Emit returns and the call stack is empty. On a later turn the event loop emits generate. The generate listener makes a card and emits card-created, whose listener runs at once inside the same call and saves the card to SQLite. That listener emits card-saved, whose listener updates the total and prints the row. That listener emits total-updated. If the total is 40 or less, its listener asks the event loop for the next generate on a later turn, and the stack unwinds. If the total is over 40, it emits finished, whose listener commits, prints and closes. A throw in any listener emits failed, which rolls back and reports once.
    participant M as Main module
    participant E as EventEmitter
    participant Q as Event loop queue
    participant D as SQLite
    M->>E: emit start
    E->>D: start listener: BEGIN, save the run
    E->>Q: setImmediate: generate, later
    E-->>M: emit returns: the stack is empty
    loop one turn of the event loop for each card
        Q->>E: emit generate
        E->>D: card-created, nested inside generate: INSERT the card
        E->>E: card-saved, nested: total changes
        E->>E: total-updated, nested: stop rule
        alt total is 40 or less
            E->>Q: setImmediate: generate, later
        else total is over 40
            E->>D: finished, nested: COMMIT, close
        end
    end
```

**What this shows:** two kinds of arrow. An `emit` is a call: the listener runs *inside* it, on top of the caller, and `emit` returns only when the listener has. The `setImmediate` arrows are requests: the next `generate` waits in the event loop's queue until the stack is empty. Each card is one turn of the loop, and four emits nest inside that turn. A throw in any listener emits `failed`, which rolls back, reports once and removes every listener.

**Why this mechanism matters:** the program has no loop statement and no recursion. The cycle is "total-updated asks the event loop for another generate". Without that boundary the same events would nest one level deeper for every card. The database write finishes inside `card-created`, before the total changes in `card-saved`.

### Program flow of `javascript-weird`

From [`javascript-weird`](../../src/javascript-weird/README.md) ([source section](../../src/javascript-weird/README.md#flujo-del-programa)).

```mermaid
sequenceDiagram
    accTitle: javascript-weird: demand pulls each card through three closures and two maps
    accDescr: A sequence diagram of pull. The call toArray demands a value from the second map, which demands one from the first map, which demands one from the cards iterator. The cards iterator calls the machine closure, which calls the hours closure for a number and moves the generator state. The machine adds the hours to its captured total and sets its stop flag if the total is over 40, and returns the card. The card travels back up: the first map stamps it with the user and week, the second map saves it to SQLite, and toArray collects it. Then toArray demands again. After the crossing card, the machine answers undefined, the iterator answers done, and toArray stops.
    participant T as toArray
    participant S as map save
    participant P as map stamp
    participant C as cards, machine and hoursFrom
    loop until the iterator says done
        T->>S: next
        S->>P: next
        P->>C: next: the machine calls hoursFrom
        C-->>C: hours drawn, total and over updated
        C-->>P: value: card
        P-->>S: record stamped with user and week
        S-->>T: record, saved to SQLite
    end
    Note over C,T: after the crossing card the machine answers undefined, cards answers done, and toArray stops
```

**What this shows:** demand flows *up* the pipeline and cards flow *down* it. Nothing is drawn until `toArray()` asks, and each ask pulls one card all the way through: drawn, stamped, saved. The loop is the consumer asking again. The three closures (`cards`, `machine`, `hoursFrom`) are one column here, because each is called by the one before it.

**Why this mechanism matters:** the state lives in closures: the generator's number, and the machine's count, total and stop flag. Nothing else can reach it. The stop rule is a captured variable, `over`, set in the same call that makes the crossing card. Compare [`javascript`](../../src/javascript/README.md), where a `for` statement drives the same work, and [`javascript-events`](../../src/javascript-events/README.md), where listeners do.
<!-- END GENERATED program-flow:languages/javascript.md -->

## La informática detrás de esta página

<!-- BEGIN GENERATED concepts:languages/javascript.md -->
The computer-science ideas behind this page: [Transition systems and state machines](../informatica/02-que-cuenta-como-maquina.md#sistemas-de-transición-y-máquinas-de-estados), [Invariants](../informatica/02-que-cuenta-como-maquina.md#invariantes), [Observability](../informatica/02-que-cuenta-como-maquina.md#observabilidad), [Operational semantics](../informatica/02-que-cuenta-como-maquina.md#semántica-operacional), [Computation versus orchestration](../informatica/02-que-cuenta-como-maquina.md#cálculo-frente-a-orquestación), [Control flow](../informatica/03-flujo-de-control-y-continuaciones.md#flujo-de-control), [Eager evaluation](../informatica/04-evaluacion-y-demanda.md#evaluación-inmediata), [Lazy evaluation](../informatica/04-evaluacion-y-demanda.md#evaluación-perezosa), [Short-circuit evaluation](../informatica/04-evaluacion-y-demanda.md#evaluación-de-cortocircuito), [Deferred execution](../informatica/04-evaluacion-y-demanda.md#ejecución-diferida), [Iterators and generators](../informatica/04-evaluacion-y-demanda.md#iteradores-y-generadores), [Referential transparency](../informatica/04-evaluacion-y-demanda.md#transparencia-referencial), [First-class and higher-order functions](../informatica/04-evaluacion-y-demanda.md#funciones-de-primera-clase-y-de-orden-superior), [Functors and mapping](../informatica/04-evaluacion-y-demanda.md#funtores-y-mapeo), [Monoids and folds](../informatica/04-evaluacion-y-demanda.md#monoides-y-plegados), [Dataflow programming](../informatica/04-evaluacion-y-demanda.md#programación-por-flujo-de-datos), [State](../informatica/06-estado-mas-alla-de-las-variables.md#estado), [The call stack](../informatica/06-estado-mas-alla-de-las-variables.md#la-pila-de-llamadas), [Scope and binding](../informatica/06-estado-mas-alla-de-las-variables.md#ámbito-y-enlace-de-nombres), [Closures and lexical environments](../informatica/06-estado-mas-alla-de-las-variables.md#clausuras-y-entornos-léxicos), [Side effects](../informatica/07-efectos-errores-y-confirmacion.md#efectos-secundarios), [Exception handling](../informatica/07-efectos-errores-y-confirmacion.md#manejo-de-excepciones), [Integrity constraints](../informatica/07-efectos-errores-y-confirmacion.md#restricciones-de-integridad), [Reproducibility and deterministic builds](../informatica/08-fugas-de-abstraccion-y-dependencia-de-la-implementacion.md#reproducibilidad-y-compilaciones-deterministas), [Event-driven programming](../informatica/10-eventos-retrollamadas-y-flujo-de-control-reactivo.md#programación-dirigida-por-eventos), [Callbacks](../informatica/10-eventos-retrollamadas-y-flujo-de-control-reactivo.md#retrollamadas), [Publish and subscribe](../informatica/10-eventos-retrollamadas-y-flujo-de-control-reactivo.md#publicación-y-suscripción), [The event loop and scheduling turns](../informatica/10-eventos-retrollamadas-y-flujo-de-control-reactivo.md#el-bucle-de-eventos-y-la-planificación-de-turnos).
<!-- END GENERATED concepts:languages/javascript.md -->
