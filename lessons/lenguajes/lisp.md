# Common Lisp

Entradas: [`src/lisp`](../../src/lisp/README.md) (una forma `LOOP`) y [`src/lisp-weird`](../../src/lisp-weird/README.md) (sin bucle ni `if`: una jerarquía de clases y una combinación de métodos hacen el trabajo).

Para una ruta de lectura avanzada con trazas y experimentos, consulta la [guía de estudio de Common Lisp](../guias-de-estudio/lenguajes/common-lisp.md).

**Al terminar esta lección, podrás:**

- Trazar qué métodos se ejecutan en una llamada, con la lista de precedencia de clases como bucle y `OR` como regla de parada.
- Explicar la combinación de métodos como un flujo de control que decide el orden de las definiciones de clases.
- Nombrar el costo: un flujo de control que nada cerca de la llamada muestra, y un límite que forma parte del diseño de la clase.

## Qué hace especial a Common Lisp

En Common Lisp, casi todos los mecanismos que el lenguaje *usa* son también mecanismos a los que puedes *acceder*: el lector que convierte texto en datos, el expansor de macros, el despacho del sistema de objetos y el sistema de condiciones. La entrada idiomática usa muy poco de eso. La rara usa el sistema de objetos como una construcción de flujo de control.

| Característica | Dónde | Qué enseña |
| --- | --- | --- |
| `LOOP` es un pequeño lenguaje propio | [`lisp/timecards.lisp` L42-46](../../src/lisp/timecards.lisp#L42-L46): `for number from 1`, `for hours = ...`, `sum hours into total`, `collect ...`, `until (> total +limit+)` | El orden de las cláusulas es el orden de ejecución. `until` viene *después* de `collect`, por eso se conserva la tarjeta que hace que el total pase de 40. |
| Las estructuras son registros con tipos y accesores generados | [L28](../../src/lisp/timecards.lisp#L28): `(defstruct (card (:constructor make-card ...)))` | `defstruct` escribe el constructor, los accesores y el predicado por ti. |
| Aritmética de calendario escrita a mano | [L64](../../src/lisp/timecards.lisp#L64) `iso-week` | SBCL no tiene una función de semana ISO, así que se calcula y luego se comprueba con `date(1)`. Una regla de numeración de semanas es un algoritmo, no una búsqueda. |
| Comunicación con otro proceso | [L133](../../src/lisp/timecards.lisp#L133): `sb-ext:run-program "sqlite3"` | Lisp construye todo el script SQL como texto y lo envía por una tubería. Aquí la base de datos no es una biblioteca, sino una herramienta al otro extremo de una tubería. |

## Combinación de métodos como flujo de control

### Contempla el engendro

```bash
sandbox/container/run-image.sh src/lisp-weird
```

La última línea de la salida te indica qué buscar:

```text
# PUNCH had 5 OR methods and 3 ran: the class precedence list is the loop, and OR is the stop rule
```

Existen cinco métodos. Se ejecutan tres o cuatro de ellos. Nada en el programa dice "stop". Debajo del marcador `RUN TIME` en [`timecards.lisp`](../../src/lisp-weird/timecards.lisp) no hay `loop`, ni `if`, ni `cond`, ni recursión.

### ¿Cómo demonios funciona eso?

**Combinación de métodos.** Cuando se llama a una función genérica y se aplican varios métodos, CLOS los ordena de más específico a menos específico y los *combina*. La combinación predeterminada llama al más específico, que puede llamar a `call-next-method`. Pero el estándar también incluye otras (`and`, `or`, `progn`, `append`, `list`, `max`, `min`, `+`, `nconc`) que llaman por ti a todos los métodos aplicables:

```lisp
(defgeneric punch (ledger)
  (:method-combination or))            ; L60-61
(defmethod punch or ((ledger card-3)) ...)   ; "or" is the method's qualifier
```

`punch` ahora es `(or (method-for-card-1 ...) (method-for-card-2 ...) ...)` en orden de especificidad. Tiene el mismo cortocircuito que el `or` ordinario: el primer resultado verdadero lo termina.

**La jerarquía de clases es el contador.** [`defcard`](../../src/lisp-weird/timecards.lisp#L34-L39) es una macro: `(defcard 3 card-4)` se expande a una clase `card-3` que hereda de `card-4` y a un método `punch or` especializado en ella. [Cinco de ellas](../../src/lisp-weird/timecards.lisp#L87-L91) encadenan `card-1 → card-2 → ... → card-5 → ledger`. Una instancia `card-1` tiene la lista de precedencia de clases `(card-1 card-2 card-3 card-4 card-5 ledger ...)`. Así, `punch` ejecuta el método de la tarjeta 1, luego el de la tarjeta 2 y así sucesivamente. Las clases no tienen ranuras: la *clase misma* es el mensaje "esta es la tarjeta número N".

**La regla de parada es un valor de retorno.** Cada método reparte una tarjeta y termina con [`(> (total ledger) 40)`](../../src/lisp-weird/timecards.lisp#L84). Cuando eso es verdadero, `or` retorna y los métodos restantes nunca son llamados. ¿Por qué cinco? Las tarjetas tienen al menos 10 horas, así que cuatro tarjetas suman un total de 40 como mínimo. Y 40 no es *más de* 40. Una quinta tarjeta siempre pasa el límite.

**Enlace dinámico como argumento implícito.** Un [método `:around`](../../src/lisp-weird/timecards.lisp#L93) enlaza la variable especial `*sql*` a un flujo de cadena de texto. Llama a `call-next-method` (toda la cadena `or`) y luego envía el script terminado por una tubería a `sqlite3`. Cada `format *sql*` más abajo en la pila de llamadas escribe en ese flujo, sin que se le pase el flujo.

**El lector construye un anillo.** [`*week*`](../../src/lisp-weird/timecards.lisp#L44-L46) es `'#1=("Meetings" "Coding" "Debugging" "Learning" . #1#)`: `#1=` etiqueta la lista y `#1#` vuelve a apuntar a ella. Las categorías se repiten sin `mod`.

**El programa se audita a sí mismo.** La nota final se calcula con el protocolo de metaobjetos: `sb-mop:compute-applicable-methods` pregunta al sistema qué métodos se aplican a este registro. El programa cuenta cuántos se ejecutaron.

### ¿Qué acabamos de aprender?

- **El flujo de control puede vivir en una jerarquía de tipos.** El despacho es la iteración, el orden de especificidad es la secuencia y un valor de retorno es el `break`. Compara el [salto mutable de COBOL](cobol.md#alter) y la [posición de análisis de Forth](forth.md). Los tres ponen el "¿dónde estoy?" en un lugar donde normalmente no está un contador de bucle.
- **Un lenguaje puede proporcionar *políticas* de flujo de control como datos.** `or`, `and` y `progn` no son especiales para `defgeneric`; `define-method-combination` te permite escribir las tuyas.
- **Las clases se calculan, no solo se declaran.** La lista de precedencia de clases es la salida de un algoritmo (`sb-mop:compute-class-precedence-list`) que puedes consultar.
- **El código de compilación se ejecuta *antes* del programa.** `defcard` construye nombres con `intern` y `format` durante la compilación, dentro de `eval-when`. Nada de eso es un bucle sobre tarjetas durante la ejecución.

Etiquetas: la combinación de métodos `or`, `:around`, la sintaxis `#n=`, `defmacro` y `eval-when` son comportamiento **garantizado** por ANSI Common Lisp. `sb-mop:compute-applicable-methods` es el MOP, **permitido por la implementación** (SBCL, CCL y otros lo ofrecen; no está en el estándar ANSI). `sb-ext:run-program` es específico de SBCL (**permitido por la implementación**).

### Haz esto en producción y te despiden

- **El flujo de control es invisible.** Nada cerca de `punch` dice "esto es un bucle". Un mantenedor debe saber que el orden de definición de las clases determina el orden de ejecución. Insertar una clase en la cadena cambia el comportamiento sin tocar un método.
- **El límite está incorporado en el diseño.** Cinco clases manejan "de 10 a 19 horas, detenerse con más de 40". Otras reglas necesitan una cadena más larga o más corta; la versión ordinaria no tiene ese límite. (Pruébalo en [B10](../exercises.md#b10-lisp-cambia-la-combinación-de-métodos-verificado).)
- **Los depuradores y trazadores muestran una pila de llamadas a funciones genéricas**, no un bucle. Un perfilador atribuye el tiempo a métodos que nadie escribió a mano.
- **Solo SBCL** en la versión distribuida: las funciones `sb-` son de SBCL, mientras que las partes de CLOS son estándar.

Usos legítimos: **las combinaciones de `or`/`and` son herramientas reales** para "gana el primer manejador que diga que sí" (cadenas de validación, puntos de extensión y manejo de eventos). La pirueta es usar la *propia jerarquía de clases* como secuencia.

### Ahora rómpelo tú

Consulta los [ejercicios](../exercises.md#b10-lisp-cambia-la-combinación-de-métodos-verificado).

## Peculiaridades

- **El orden de las cláusulas de `LOOP` importa.** Mueve `until` por encima de `collect` y se descarta la tarjeta que cruza el tope. Es la misma trampa que en `takeWhile` de Haskell ([por qué `span`](haskell.md)).
- **Las definiciones se ejecutan en orden.** Este programa define `defcard` empezando por el final, de modo que cada superclase ya esté definida. CLOS permite una referencia hacia adelante, pero las implementaciones difieren en si eso produce una advertencia.
- **`sql-quote` no escapa.** Cada valor es un número o una de cuatro palabras fijas; no lo reutilices para nada más.
- **No existe un formateador** para Common Lisp; la disposición sigue a mano la sangría de `lisp-mode` de Emacs.

## Lo raro junto a lo aburrido

[`lisp`](../../src/lisp/README.md) es una sola forma `LOOP` que suma, recopila y se detiene: lo que escribe un programador de Lisp. [`lisp-weird`](../../src/lisp-weird/README.md) saca el bucle de cualquier forma y lo lleva al *sistema de tipos*. El primero es idiomático; el segundo es lo que el sistema de objetos *permite*. Compara cómo [`haskell`](haskell.md) y [`apl`](apl.md) también emparejan una respuesta de una expresión con otra que reconstruye el flujo de control a partir de la propia metaprogramación del lenguaje.

## ¿En qué circunstancias esta idea terrible se volvería razonable?

Cuando el "bucle" es en realidad *un conjunto de participantes registrados de manera independiente* (complementos, validadores, escuchadores de eventos) y el lenguaje te da una regla para combinarlos. Usar cinco clases vacías para contar hasta cinco es una pirueta; usar `or` para encontrar el primer escuchador de eventos que acepta un evento es el diseño previsto.

<!-- BEGIN GENERATED program-flow:languages/lisp.md -->
## How each program runs

Each picture below is the `## Program Flow` section of an entry's README, copied here by the build. It shows how that program makes the work happen: what the language, runtime or tool really does. [The introduction](../introduccion.md#qué-hace-el-reto) shows what the challenge asks for and where entries differ.

### Program flow of `lisp`

From [`lisp`](../../src/lisp/README.md) ([source section](../../src/lisp/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: lisp: the clauses of one LOOP form, in the order they are written
    accDescr: A flowchart. The function main seeds a random state from the operating system and works out the ISO week. Then one LOOP form runs its clauses in order on each pass: number counts up from 1, hours is drawn again, hours is summed into total, a card is collected, and an until clause tests whether the total is over 40. If it is not, the next pass starts. Because until comes after collect, the crossing card is kept. When it ends, the program builds the SQL script as a string, runs the sqlite3 command-line tool with run-program, and prints the rows.
    A["main: make-random-state from the OS, ISO week with decode-universal-time"] --> B["LOOP clause: for number from 1"]
    B --> C["for hours = a fresh random 10 to 19"]
    C --> D["sum hours into total"]
    D --> E["collect a card: number, category, hours, total"]
    E --> F{{"until total ≥ 41?"}}
    F -->|no| B
    F -->|yes| G["Build the SQL script as a string, run sqlite3 with run-program, print the rows"]
```

**What this shows:** `LOOP` is a small language. Its clauses run in the order written, on every pass. `for hours =` is re-evaluated each time, `sum ... into total` keeps the total in a variable the loop owns, and `until` ends the loop.

**Why this mechanism matters:** the position of `until` is the stop rule's position. Written after `collect`, it keeps the crossing card. Written before it, the last card is dropped without any error. The weird sibling [`lisp-weird`](../../src/lisp-weird/README.md) has no `LOOP`.

### Program flow of `lisp-weird`

From [`lisp-weird`](../../src/lisp-weird/README.md) ([source section](../../src/lisp-weird/README.md#flujo-del-programa)).

```mermaid
sequenceDiagram
    accTitle: lisp-weird: method combination with or is the loop and the stop rule
    accDescr: A sequence diagram. Main calls the generic function punch on a card-1 instance. CLOS finds every applicable method and sorts them by class precedence: card-1, card-2, and so on up to the ledger. An around method on the ledger runs first. It binds the special variable for the SQL stream and calls the next method, which is the or combination. The or combination calls the card methods in order. Each one deals a card: it draws hours, adds to the total, prints the row and writes the INSERT to the SQL stream. The method returns whether the total is over 40. The first true result ends the or, so later methods never run. The around method then appends COMMIT and pipes the script into sqlite3.
    participant M as main
    participant A as around method on ledger
    participant P as punch with or combination
    participant K as card-N methods
    M->>P: punch on a card-1 instance
    P->>A: the around method runs first
    A->>A: bind *sql* to a new string stream
    A->>P: call-next-method: the or chain
    loop each applicable method, most specific first
        P->>K: card-N deals a card: hours, total, print, INSERT into *sql*
        K-->>P: is the total over 40?
    end
    Note over P,K: the first true result ends the or: later methods never run
    P-->>A: the chain returns
    A->>A: append COMMIT, pipe the script into sqlite3
```

**What this shows:** the loop is a class hierarchy. `card-1` inherits from `card-2`, and so on, and the generic function `punch` calls the method of each class in turn. The class is the whole message "this is card number N". The method combination `or` is what stops it: it calls methods until one returns true.

**Why this mechanism matters:** CLOS decides what runs and in what order. The program has no statement that says "stop", and the unused methods are simply never called. The `:around` method wraps the whole chain and uses dynamic binding to send every `format` to one stream.
<!-- END GENERATED program-flow:languages/lisp.md -->

## La informática detrás de esta página

<!-- BEGIN GENERATED concepts:languages/lisp.md -->
The computer-science ideas behind this page: [Control flow](../informatica/03-flujo-de-control-y-continuaciones.md#flujo-de-control), [Short-circuit evaluation](../informatica/04-evaluacion-y-demanda.md#evaluación-de-cortocircuito), [Macros and text expansion](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#macros-y-expansión-de-texto), [Domain-specific languages](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#lenguajes-específicos-de-dominio), [State](../informatica/06-estado-mas-alla-de-las-variables.md#estado), [Scope and binding](../informatica/06-estado-mas-alla-de-las-variables.md#ámbito-y-enlace-de-nombres), [Homoiconicity: code as data](../informatica/06-estado-mas-alla-de-las-variables.md#homoiconicidad-código-como-datos), [Reflection and metaprogramming](../informatica/06-estado-mas-alla-de-las-variables.md#reflexión-y-metaprogramación).
<!-- END GENERATED concepts:languages/lisp.md -->
