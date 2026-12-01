# Expresiones regulares: cinco motores, cinco personalidades

Entradas: [`src/regex-perl`](../../src/regex-perl/README.md), [`src/regex-pcre2`](../../src/regex-pcre2/README.md), [`src/regex-pcre2grep`](../../src/regex-pcre2grep/README.md), [`src/regex-dotnet`](../../src/regex-dotnet/README.md), [`src/regex-sed`](../../src/regex-sed/README.md).

Para una ruta de lectura avanzada con trazas y experimentos, consulta la [guía de estudio de motores de expresiones regulares y sed](../guias-de-estudio/lenguajes/motores-de-regex-y-sed.md).

Una expresión regular parece un patrón. Estas entradas la tratan como un **programa**: la coincidencia es el cálculo, el retroceso es la búsqueda y los efectos secundarios son lo que *querías*. La maniobra recurrente consiste en hacer todo el trabajo y luego **devolver "sin coincidencia" a propósito**.

Este panorama compara cinco motores. El ejemplo de Perl examina el mecanismo en detalle y combina la explicación con el ejercicio.

**Al terminar esta lección, podrás:**

- Nombrar la característica que convierte cada uno de los cinco motores en una computadora (bloques de código, callouts, estados de salida, grupos de equilibrio, la reescritura de sed).
- Explicar por qué la coincidencia "miente": el retroceso deshace el estado de `local`, pero no deshace la entrada ni la salida.
- Explicar por qué un patrón que ejecuta código nunca debe venir de un desconocido, y por qué el retroceso catastrófico es el riesgo en producción (ReDoS).

## Qué hace especial a cada motor

| Motor | El programa es... | Lo especial | Dónde |
| --- | --- | --- | --- |
| **Perl** | una coincidencia de `=~` | Los bloques de código `(?{ })` se ejecutan durante la coincidencia; `(??{ })` devuelve un *patrón* y `local` se deshace con el retroceso | [`timecards.pl` L7](../../src/regex-perl/timecards.pl#L7) |
| **PCRE2** | una llamada a `pcre2_match` | Las cadenas de texto de callout `(?C"book")` son códigos de operación para un despachador sin cuerpo en C | [`timecards.c` L24-26](../../src/regex-pcre2/timecards.c#L24-L26) |
| **pcre2grep** | una línea de comando, sin código personalizado | Los scripts de callout nombran programas para ejecutar y sus **estados de salida dirigen la coincidencia** | [`timecards.sh` L14-20](../../src/regex-pcre2grep/timecards.sh#L14-L20) |
| **.NET** | solo un patrón de grupos de equilibrio | Las *pilas* de capturas crean un contador | [`Program.cs` L13](../../src/regex-dotnet/Program.cs#L13) |
| **GNU sed** | una línea de texto, reescrita | Un [algoritmo de Markov](../../src/regex-sed/README.md#algoritmos-de-markov-calcular-con-buscar-y-reemplazar): buscar y reemplazar como computadora | [`timecards.sed`](../../src/regex-sed/timecards.sed) |

## Perl: código dentro de la coincidencia

### Contempla el engendro

```bash
sandbox/container/run-image.sh src/regex-perl
```

La única sentencia del archivo es un solo `=~`. La inicialización de la semilla, los sorteos aleatorios, la transacción de SQLite, el pulso y toda la impresión ocurren *dentro de la coincidencia*. Luego la coincidencia devuelve falso.

### ¿Cómo demonios funciona eso?

| Pieza | Función |
| --- | --- |
| `^(?{ ... })` | inicializador: inicializa el estado, inicia `sqlite3` en una tubería y abre una transacción |
| `(?: ... )*` | el bucle: el cuantificador voraz es la iteración; la cadena de texto del armazón da algo que comer a cada pasada |
| `(??{ $::t<=40 ? $::c[$::n] // '(*FAIL)' : '(*FAIL)' })` | regla de parada **y** selector de categoría: devuelve la siguiente categoría *como patrón* o `(*FAIL)` |
| `(?{ local $::t = ...; print ... })` | una tarjeta |
| `(*COMMIT)` | cuando termina el bucle, impide que el retroceso reintente bucles más cortos |
| `(*COMMIT)(?{ settle })(*FAIL)` | la jugada característica: rendirse después de hacer todo el trabajo |

`local` es la parte interesante: Perl deshace las asignaciones `local` cuando el motor retrocede. Así, el total acumulado responde al retroceso, pero los `INSERT` y `print` *no* se deshacen. El motor abandona la rama y los efectos secundarios permanecen escritos. La transacción de SQLite es real y se confirma; **lo que miente es la coincidencia**.

### Aprende y rompe

- El retroceso es un procedimiento de búsqueda, y una rama que falla aporta información. El estado que se deshace (`local`) y el que no (entrada/salida) se comportan de forma distinta. Esa diferencia es todo el truco. Consulta [patrones](../patrones.md#retroceso-efectos-secundarios-y-manejo-de-errores).
- **Producción**: es difícil probar o depurar código en patrones. En Perl, los bloques de código regex se ejecutan con las reglas `strict` del archivo y solo pueden `local` variables de paquete.

Etiquetas: la documentación de regex de Perl establece como comportamiento **garantizado** `(?{ })`, `(??{ })` y el deshacimiento de `local`.

## PCRE2: los callouts como conjunto de instrucciones

El patrón completo ([`timecards.c` L24-26](../../src/regex-pcre2/timecards.c#L24-L26)):

```text
^(?C"init")(?:(?C"gate")(Meetings|Coding|Debugging|Learning)(?C"book"))*(*COMMIT)(?C"commit")(*FAIL)
```

(Más una cola de pulso.) El anfitrión en C lo compila, registra un despachador, llama a `pcre2_match` una vez e imprime el archivo. La cadena de texto del callout es un código de operación: `init`, `gate` (devuelve 1 cuando el total pasa de 40 para que falle la rama y termine el bucle), `book`, `commit`. **PCRE2 aporta la iteración, el recorrido de las categorías y el retroceso.**

Esta entrada imprime las categorías en inglés.

- **La salvedad sobre el optimizador es la lección.** Los callouts solo tienen sentido si el motor los visita. El programa se compila con `PCRE2_NO_AUTO_POSSESS | PCRE2_NO_START_OPTIMIZE | PCRE2_NO_DOTSTAR_ANCHOR` ([L84-86](../../src/regex-pcre2/timecards.c#L84-L86)) y evita el JIT, que no admite callouts. Esto es **permitido por la implementación**, y el README no probó qué omitiría el optimizador si se quitaran las banderas.
- **El estado en una estructura de C no se rebobina durante el retroceso**, a diferencia de `local` de Perl. Eso le conviene a este programa: nunca se deshace nada.
- **Un retorno negativo de un callout aborta la coincidencia** con el código del callout. A propósito no usa `-1`, que significa "sin coincidencia" y se confundiría con el resultado esperado.

## pcre2grep: códigos de salida como flujo de control

El "anfitrión" es un `pcre2grep` estándar y una línea de comandos. Las cadenas de texto de los callouts nombran programas; **sus códigos de salida dirigen la coincidencia**. La regla de parada es un `INSERT INTO stop_rule SELECT (...)<=40` en una tabla con `CHECK(ok=1)`, por lo que la violación de la restricción de SQLite termina el bucle.

- **Los callouts necesitan rutas absolutas.** `pcre2grep` usa `fork` y `execv`, que no buscan en `PATH`. Un `true` o `sleep` sin ruta falla en silencio como callout y no se distingue de una rama vetada.
- **Sin estado en el patrón.** El total acumulado reside en SQLite y cada callout lo vuelve a leer.
- **Cada escritura se confirma por separado.** Los programas auxiliares ejecutan comandos independientes de SQLite en modo de confirmación automática. El `(*COMMIT)` de la expresión regular poda rutas de retroceso. El fallo final de coincidencia deja intactas las escrituras anteriores en la base de datos.
- **El `pcre2grep` propio de Ubuntu se compila sin scripts de callout.** Se necesita una compilación del proyecto original (la imagen del entorno aislado fija la versión 10.49). Un caso de manual **permitido por la implementación**.
- **Seguridad**: los callouts que ejecutan programas son una función de ejecución de comandos. `check.sh` solo permite `/usr/bin/sqlite3`, `/usr/bin/test` y `/bin/sleep`.

## .NET: grupos de equilibrio

[`Program.cs` L13](../../src/regex-dotnet/Program.cs#L13) usa un presupuesto de 41 capturas vacías y **grupos de equilibrio** que extraen una por hora: `(?<-b>)`. El "contador" es una pila de capturas.

Esta entrada es el mejor **fallo honesto** del repositorio. También es la que muestra con más claridad dónde se detiene la expresión regular por sí sola. Consulta [problemas bloqueantes](../problemas-bloqueantes.md#regex-dotnet):

- Una expresión regular no puede sortear números aleatorios, así que el anfitrión proporciona cinco cadenas de texto unarias.
- El anfitrión lee las capturas de la coincidencia exitosa y añade un informe TSV.
- **El fallo produce cero filas de tarjetas.** Añade `(?!)` para que falle toda la coincidencia. En la cinta fija de solo 10, el patrón normal tiene éxito con cinco tarjetas y un total de 50. El fallo forzado expone cero capturas, deja un informe TSV vacío y sale con 1. Consulta la [comprobación de la entrada](../../src/regex-dotnet/check.sh).

## GNU sed

Todo el estado del programa es **una línea de texto**; cada paso es una sustitución. No hay variables ni números.

- **El bucle** consiste en saltos `b`/`t` detrás de direcciones de expresiones regulares: [`/ tot:#{41}/b done`](../../src/regex-sed/timecards.sed#L14) es la regla de parada, con el total como marcas de conteo `#`.
- **La aleatoriedad** usa un registro de desplazamiento de 16 bits de `0` y `1` ([L17-29](../../src/regex-sed/timecards.sed#L17-L29)); XOR se hace al borrar ceros y comprobar si la cantidad es impar. Las derivaciones (16, 14, 13, 11) dan un período máximo de 65 535. Es un generador de juguete y la misma semilla da las mismas tarjetas.
- **Se rechaza un sorteo** con `/ rng:1(01|1)/b draw` cuando el nibble está entre 10 y 15. Una tabla de bits a dígitos y la expansión a marcas de conteo convierten el nibble en horas.
- **Una regex de retroceso catastrófico mide el pulso**: el reloj es un patrón que tarda unos 50 ms por fotograma en fallar. (Depende de la máquina; por eso las tuberías y `check.sh` lo omiten.)
- **Salir con 1 a propósito.** sed no tiene un resultado de coincidencia que abarque todo un programa, así que "devuelve falso" es el estado de salida del proceso (el envoltorio convierte 1 en 0).
- **Solo GNU**: `T`, `Q`, `--debug`, `\x1b`, `\t` y los intervalos `-E` son extensiones de GNU.
- **sed tiene un goto** (`b`, `t`), que Perl y PCRE no tienen. Por eso, la estructura del bucle de esta entrada es "una máquina de reescritura con un contador de programa, no una sola coincidencia".

El README tiene una traza de once pasos de una iteración, y `TRACE=1 ./timecards.sh` muestra la línea de estado en cada paso. Este es el mejor lugar del repositorio para *observar* una computación en marcha.

## ¿Qué acabamos de aprender?

- **Un motor de regex es una máquina de búsqueda general** con estado (capturas), control (alternancia, cuantificadores, `(*COMMIT)`) y puntos opcionales de entrada y salida.
- **El fallo es información**, y cada motor la conserva o descarta de forma distinta. Perl deshace `local`, el estado en C de PCRE2 persiste, .NET descarta capturas y los efectos secundarios de pcre2grep son escrituras reales en la base de datos.
- **Los sistemas de reescritura de cadenas de texto son universales.** sed hace aritmética sin números, que es lo que hace un algoritmo de Markov.

## ¿En qué circunstancias esta idea terrible se volvería razonable?

Nunca como diseño de una aplicación. Pero los callouts y los bloques de código son legítimos en *herramientas*: tokenizadores, analizadores léxicos, motores de coincidencia instrumentados, depuradores de patrones y herramientas didácticas. Comprender los precipicios de rendimiento del retroceso es la habilidad práctica que protege los sistemas de producción contra ReDoS. El pulso de sed aprovecha esos precipicios como reloj.

## Peculiaridades

- Los bloques de código de regex en Perl necesitan variables de paquete; `strict` y `local` interactúan.
- Se necesita `no warnings 'regexp'` de Perl para silenciar la advertencia "null iteration" (iteración nula) en un cuerpo de bucle dinámico.
- PCRE2 JIT no admite callouts; las banderas pueden cambiar si se activan los callouts.
- Los callouts de pcre2grep fallan en silencio si la ruta del programa no es absoluta.
- En .NET, `Match` no expone capturas en caso de fallo.
- La expresión regular de CMake es la más débil de todas (sin repetición contada, anticipación ni referencias inversas); consulta [Make y CMake](make-cmake.md#cmake).
- sed: funciones exclusivas de GNU; el comando `w` y el modificador `e` pueden ejecutar o escribir cualquier cosa. `check.sh` los rechaza (un grep, no un entorno aislado).
- Todas las entradas construyen SQL al pegar texto en cadenas de texto. Aquí es seguro solo porque cada valor se calcula o es una de cuatro palabras fijas. **No copies esta costumbre.**

<!-- BEGIN GENERATED program-flow:languages/regex.md -->
## How each program runs

Each picture below is the `## Program Flow` section of an entry's README, copied here by the build. It shows how that program makes the work happen: what the language, runtime or tool really does. [The introduction](../introduccion.md#qué-hace-el-reto) shows what the challenge asks for and where entries differ.

### Program flow of `regex-dotnet`

From [`regex-dotnet`](../../src/regex-dotnet/README.md) ([source section](../../src/regex-dotnet/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: regex-dotnet: balancing groups as a budget stack
    accDescr: A flowchart. The host draws five hour counts and writes them as a tape of letters a, one per hour. It runs one regex match. The pattern first pushes 41 empty captures onto the stack of group b, which is the budget. Each pass of the star loop first checks whether the budget stack is non-empty. If it is, a chain of conditional flag groups picks the next category. Then 10 to 19 letters a are matched, and each one pops a budget token, if any is left, and pushes a token onto the running total stack. When the budget is empty, a failing lookahead fails the pass and the loop ends. The host then reads out the categories, the hours and the size of the total stack.
    A["Host: draw five hour counts, write them as a tape of a's"] --> B["One Regex match runs against the tape"]
    B --> C["Push 41 empty captures onto group b: the budget"]
    C --> D{{"Is the budget stack non-empty?"}}
    D -->|yes| E["Category picker: the first flag not yet set names the category"]
    E --> F["Match 10 to 19 a's: each pops a budget token if any is left, and pushes one onto the total stack s"]
    F --> D
    D -->|"no: a failing lookahead fails the pass"| G["The star loop ends and the match succeeds"]
    G --> H["Host reads the captures: categories, hours and the size of s"]
```

**What this shows:** the regex engine is a machine with stacks. Each `a` pushes one capture onto the total stack `s`. The balancing group also pops one budget token from `b` while any remain. The budget stack is the stop rule: when it is empty, the next pass cannot start.

**Why this mechanism matters:** the state is stack *depth*. Nothing counts and nothing adds. The match succeeds, and the program's answer is what the engine captured. An entry may push the total over 40 mid-way, because the budget runs dry partway through its hours and the extra `a`s pop nothing.

### Program flow of `regex-sed`

From [`regex-sed`](../../src/regex-sed/README.md) ([source section](../../src/regex-sed/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: regex-sed: one line of text, rewritten by substitutions with labels and jumps
    accDescr: A flowchart. sed reads one tape line and rewrites it into the program state. At the label entry, two address tests decide whether to go to done: forty-one or more tally marks in the total, or no categories left. Otherwise the next category is moved to the current slot. At draw, substitutions rewrite a 16-bit shift register in the line until a digit is available. The digit becomes tally marks that are added to the total. The label dec rewrites marks into decimal. The label row prints the row and writes an INSERT to file descriptor 3. Control jumps back to entry. At done, the summary is printed and COMMIT is written to file descriptor 3. On a terminal, a catastrophic backtracking match is the clock for the pulse. sed then exits with status 1 on purpose.
    A["Read the tape line and rewrite it into the program state"] --> B{{"entry: 41 or more # marks in the total, or no categories left?"}}
    B -->|no| C["Move the next category into the current slot"]
    C --> D["draw and step: rewrite the 16-bit shift register until a digit comes out"]
    D --> E["Turn the digit into tally marks and append them to the total"]
    E --> F["dec and row: marks to decimal, print the row, write the INSERT to fd 3"]
    F --> B
    B -->|yes| G["done: print the summary, write COMMIT to fd 3"]
    G --> H["On a terminal: pulse, timed by a regex that backtracks for a while"]
    H --> I["Q1: sed exits 1 on purpose; sqlite3 reads fd 3"]
```

**What this shows:** the only memory is one line of text, and every step is a substitution on it. The jumps (`b` and `t`) with address tests make a program counter. The loop is the jump from `row` back to `entry`, and the stop rule is a regex that matches 41 tally marks.

**Why this mechanism matters:** this is a rewriting system, the Markov-algorithm model: there are no variables and no numbers. The other regex entries make one match do the work. This one makes many substitutions do it, and uses a slow match only as a clock.

### Program flow of `regex-pcre2`

From [`regex-pcre2`](../../src/regex-pcre2/README.md) ([source section](../../src/regex-pcre2/README.md#flujo-del-programa)).

```mermaid
sequenceDiagram
    accTitle: regex-pcre2: the engine calls back into C at each callout
    accDescr: A sequence diagram. The C host compiles the pattern and calls pcre2_match once. The engine reaches an init callout, and the host opens the scratch file and writes the header. For each category, the engine reaches a gate callout, which returns 0 while the total is 40 or less. The engine matches the next category name from the subject, and then reaches a book callout, where the host draws hours and writes the record. When the gate returns 1, because the total is over 40, that pass fails and the star loop ends. The commit verb forbids retrying fewer passes, and a commit callout writes the summary and closes the file. A final fail verb makes the match return no match, and the host prints the file.
    participant H as C host
    participant E as PCRE2 engine
    participant K as Callout function
    H->>E: pcre2_match, once
    E->>K: init: opens the file, writes the header
    loop for each category in the subject
        E->>K: gate: returns 0 while the total is 40 or less
        E->>E: match the next category name
        E->>K: book: draws hours, writes the record
    end
    E->>K: gate: returns 1, the total is over 40
    Note over E: the pass fails, the star loop ends
    E->>K: commit, after COMMIT: writes the summary
    E-->>H: FAIL: no match, after all the work
    H->>H: print the file
```

**What this shows:** the C host has no loop. It calls `pcre2_match` once and the engine calls back into the host at every callout. The callout name is an opcode. The return value is the decision: `0` means continue and `1` means fail this branch.

**Why this mechanism matters:** the stop rule is a callout that returns `1`, so the `*` quantifier ends by backtracking. `(*COMMIT)` makes `commit` run exactly once, and `(*FAIL)` makes the whole match lose. The callouts are synchronous calls from the engine, not queued events.

### Program flow of `regex-pcre2grep`

From [`regex-pcre2grep`](../../src/regex-pcre2grep/README.md) ([source section](../../src/regex-pcre2grep/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: regex-pcre2grep: each callout runs sqlite3, and its exit code is the decision
    accDescr: A flowchart. pcre2grep matches one pattern against a one-line tape. An initializing callout runs sqlite3 to create the tables and start a run. A greedy quantifier repeats a pass. At each pass a gate callout inserts a total-is-at-most-40 value into a table with a constraint that requires it to be true. If it is, sqlite3 exits with 0 and the pass continues. If it is not, the constraint fails, sqlite3 exits nonzero, and the branch is vetoed, so the loop ends. The category alternation matches the next name on the tape, and a book callout runs sqlite3 to insert and print the row. After the loop, a commit verb, a summary callout and the optional pulse run, and a final fail verb makes the match return false.
    A["pcre2grep matches one pattern against a one-line tape"] --> B["Initializer callout: sqlite3 creates the tables, starts the run, prints the header"]
    B --> C["Greedy quantifier starts a pass"]
    C --> D["Gate callout: sqlite3 inserts total <= 40 into a column with CHECK ok = 1"]
    D --> E{{"sqlite3 exit code"}}
    E -->|"0: the row is accepted"| F["Alternation matches the next category name on the tape"]
    F --> G["Book callout: sqlite3 draws hours, inserts the row, prints it"]
    G --> C
    E -->|"nonzero: the constraint failed, the branch is vetoed"| H["The quantifier stops, COMMIT forbids retrying"]
    H --> I["Summary callout, then the pulse if test -t 1 succeeds"]
    I --> J["FAIL: the match returns false after all the work"]
```

**What this shows:** a callout string that starts with a path runs a program. Exit status 0 lets the match go on, and any other status fails that branch. So every decision in the program is an exit code from `sqlite3`. A constraint violation (the total is over 40) is the stop rule.

**Why this mechanism matters:** `pcre2grep` is not a language runtime, but it has a process boundary inside the matcher. The engine asks an external program a question and backtracks on the answer. Compare [`regex-pcre2`](../../src/regex-pcre2/README.md), where the question is a function call in the same process.

### Program flow of `regex-perl`

From [`regex-perl`](../../src/regex-perl/README.md) ([source section](../../src/regex-perl/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: regex-perl: one match, with Perl code blocks as the loop body
    accDescr: A flowchart. Perl starts one match of a scaffold string against one pattern. A code block at the start initializes state and starts sqlite3 on a pipe. A greedy quantifier repeats a pass. At each pass a postponed code block returns the next category as a pattern, or a failure when the total is over 40 or no category is left. If it returns a category, the engine matches it, and a code block draws hours, updates local state, inserts a row and prints it. When the pass fails, the quantifier stops, and a commit verb forbids retrying fewer passes. A finalizer commits the SQL transaction and prints the summary. A final failure makes the whole match return false, after all the work.
    A["Perl starts one match of the scaffold string against one pattern"] --> B["Initializer code block: seed, scratch folder, sqlite3 on a pipe, BEGIN"]
    B --> C["Greedy quantifier starts a pass"]
    C --> D{{"Postponed block: total <= 40 and a category left?"}}
    D -->|"yes: returns the category as a pattern"| E["The engine matches the category name in the scaffold"]
    E --> F["Code block: draw hours, local total and index, INSERT, print the row"]
    F --> C
    D -->|"no: returns FAIL"| G["The pass fails, the quantifier stops, COMMIT forbids retrying fewer passes"]
    G --> H["Finalizer: COMMIT the transaction, close the pipe, print the summary, pulse on a terminal"]
    H --> I["FAIL: the match returns false after all the work"]
```

**What this shows:** one regex match is the whole program. The quantifier is the loop, and a code block that returns a *pattern* is the stop rule: it returns the next category's name, or `(*FAIL)` to make the pass fail. Code blocks are the only places where work happens.

**Why this mechanism matters:** backtracking can undo `local` variables but not side effects. The engine abandons a branch, while the `INSERT` and the `print` stay done. That is why the match can end by failing and the data is still saved. The SQL transaction is real. Only the *match* lies.
<!-- END GENERATED program-flow:languages/regex.md -->

## La informática detrás de esta página

<!-- BEGIN GENERATED concepts:languages/regex.md -->
The computer-science ideas behind this page: [Threat model](../informatica/01-lectura-de-un-programa-adversarial.md#modelo-de-amenazas), [Arbitrary code execution](../informatica/01-lectura-de-un-programa-adversarial.md#ejecución-de-código-arbitrario), [Representing state](../informatica/02-que-cuenta-como-maquina.md#cómo-representar-el-estado), [Register machines and counter machines](../informatica/02-que-cuenta-como-maquina.md#máquinas-de-registros-y-máquinas-de-contadores), [Markov algorithms](../informatica/02-que-cuenta-como-maquina.md#algoritmos-de-markov), [Turing completeness](../informatica/02-que-cuenta-como-maquina.md#completitud-de-turing), [Computation versus orchestration](../informatica/02-que-cuenta-como-maquina.md#cálculo-frente-a-orquestación), [Fixed-point iteration](../informatica/03-flujo-de-control-y-continuaciones.md#iteración-de-punto-fijo), [The Chomsky hierarchy](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#la-jerarquía-de-chomsky), [Regular expressions](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#expresiones-regulares), [Parsing](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#análisis-sintáctico), [Term and string rewriting](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#reescritura-de-términos-y-de-cadenas-de-texto), [Domain-specific languages](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#lenguajes-específicos-de-dominio), [Interpreters and virtual machines](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#intérpretes-y-máquinas-virtuales), [State](../informatica/06-estado-mas-alla-de-las-variables.md#estado), [The stack as a data structure](../informatica/06-estado-mas-alla-de-las-variables.md#la-pila-como-estructura-de-datos), [Side effects](../informatica/07-efectos-errores-y-confirmacion.md#efectos-secundarios), [Exit status](../informatica/07-efectos-errores-y-confirmacion.md#estado-de-salida), [Integrity constraints](../informatica/07-efectos-errores-y-confirmacion.md#restricciones-de-integridad), [Backtracking](../informatica/07-efectos-errores-y-confirmacion.md#retroceso), [The cut: committing to a choice](../informatica/07-efectos-errores-y-confirmacion.md#el-corte-cómo-fijar-una-elección), [Transactions](../informatica/07-efectos-errores-y-confirmacion.md#transacciones), [Portability](../informatica/08-fugas-de-abstraccion-y-dependencia-de-la-implementacion.md#portabilidad), [Optimizers](../informatica/08-fugas-de-abstraccion-y-dependencia-de-la-implementacion.md#optimizadores), [Performance cliffs and time complexity](../informatica/08-fugas-de-abstraccion-y-dependencia-de-la-implementacion.md#precipicios-de-rendimiento-y-complejidad-temporal), [Regular-expression denial of service](../informatica/08-fugas-de-abstraccion-y-dependencia-de-la-implementacion.md#denegación-de-servicio-mediante-expresiones-regulares), [Callbacks](../informatica/10-eventos-retrollamadas-y-flujo-de-control-reactivo.md#retrollamadas).
<!-- END GENERATED concepts:languages/regex.md -->
