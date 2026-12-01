# C#, LINQ y XAML (más las adaptaciones de una sola sentencia)

Entradas: [`src/ModernChallenge1`](../../src/ModernChallenge1/README.md), [`src/LinqChallenge1`](../../src/LinqChallenge1/README.md), [`src/LinqChallenge2`](../../src/LinqChallenge2/README.md), [`src/xaml`](../../src/xaml/README.md) y las adaptaciones [`src/JavaChallenge1`](../../src/JavaChallenge1/README.md), [`src/KotlinChallenge1`](../../src/KotlinChallenge1/README.md), [`src/PythonChallenge1`](../../src/PythonChallenge1/README.md), [`src/GoChallenge1`](../../src/GoChallenge1/README.md), [`src/RustChallenge1`](../../src/RustChallenge1/README.md).

Para una ruta de lectura avanzada con trazas y experimentos, consulta la [guía de estudio de C#, LINQ, XAML y adaptaciones](../guias-de-estudio/lenguajes/csharp-linq-xaml-y-adaptaciones.md).

C# es el lenguaje *canónico* del repositorio: el reto comenzó como un ejercicio de clase en 2008 para mostrar las características de C# 3.0 y .NET 3.x. También es la referencia para medir los [problemas bloqueantes](../problemas-bloqueantes.md).

Este recorrido cubre la entrada original de C#, las variantes de LINQ y XAML y las adaptaciones de una sola sentencia. Los ejemplos usan los pasos de las lecciones que corresponden a cada mecanismo.

**Al terminar esta lección, podrás:**

- Predecir cuándo se ejecuta una consulta LINQ diferida, y qué pasa con sus efectos secundarios cuando la enumeras dos veces.
- Explicar cómo un archivo de marcado y su analizador sintáctico pueden ejecutar métodos, de modo que el orden de los elementos sea el orden de los pasos.
- Nombrar el costo: un `DbContext` que no es seguro para hilos, un único hilo de interfaz de usuario y mutación oculta dentro de `Aggregate`.

## El original: ModernChallenge1

### Contempla el engendro

```powershell
cd src\ModernChallenge1
dotnet run          # Windows + .NET 10; or: sandbox\windows\run.ps1 src\ModernChallenge1
```

Una ventana de WPF aparece y desaparece gradualmente. `Main` contiene exactamente un `for` cuyo cuerpo está vacío ([`Program.cs` L132](../../src/ModernChallenge1/Program.cs#L132): `{ /* Intentionally empty. */ }`).

### ¿Cómo demonios funciona eso?

Lee el encabezado `for` como un pequeño lenguaje de tres espacios.

| Cláusula | Dónde | Qué contiene |
| --- | --- | --- |
| **Inicializador** | [L37-58](../../src/ModernChallenge1/Program.cs#L37-L58) | Un objeto anónimo `var i = new { ... }` contiene todo el estado: contexto de EF Core, `Random`, enumerador de categorías, `Application` de WPF, un `Mutex` y un `XElement` que se convierte en `DoubleAnimation`. El objeto anónimo es el contenedor que usa este programa para agrupar estado de distintos tipos en una sola declaración. |
| **Condición** | [L66-98](../../src/ModernChallenge1/Program.cs#L66-L98) | `(from hours in i.totalHours select hours).Sum() <= 40d && i.categories!.MoveNext() ? true : new Func<bool>(() => Double.IsNaN(i.app.Run(...))).Invoke()`. Mientras el total sea 40 o menos, el bucle continúa. Cuando deja de serlo, la condición construye y muestra la ventana en línea y devuelve false. |
| **Iterador** | [L106-130](../../src/ModernChallenge1/Program.cs#L106-L130) | Extrae horas, agrega una fila a EF Core e inicia en segundo plano un `Thread` que llama a `Mutex.WaitOne`, `SaveChanges` y `ReleaseMutex` *mediante `MethodInfo.Invoke`*. |

Cada evaluación de la condición `for` necesita un número de inmediato. La proyección LINQ puede aplazar la enumeración. La operación terminal `Sum()` la enumera de inmediato en la misma evaluación de la condición. La [adaptación de Node](javascript.md#el-for-sin-cuerpo-en-node) también calcula su total de inmediato, con `reduce` sobre el arreglo.

La ventana se construye a partir de una cadena de texto de XAML sin procesar mediante `XamlReader.Load` durante la ejecución ([L77](../../src/ModernChallenge1/Program.cs#L77)).

### ¿Qué acabamos de aprender?

- `for` consta de tres expresiones y un cuerpo, y el cuerpo es opcional.
- Un **tipo anónimo** permite reunir estados distintos en una sola expresión.
- Un efecto secundario de `void` puede convertirse en un valor con un `Func<T>` invocado in situ. Cada entrada posterior reutiliza esta maniobra.

### Haz esto en producción y te despiden

- **`DbContext` no es seguro para hilos.** El `Mutex` existe solo para que la estructura de hilo más reflexión funcione siquiera ([README](../../src/ModernChallenge1/README.md#trampas-que-conviene-conocer)); es un vestigio histórico.
- **La reflexión y un hilo no aportan nada.** Son una cápsula del tiempo deliberada al estilo de 2008; el código moderno usaría `await SaveChangesAsync()`.
- **WPF necesita `[STAThread]`** y un solo hilo de interfaz de usuario ([L30](../../src/ModernChallenge1/Program.cs#L30)).
- **Legibilidad, pruebas y depuración**: nada en ese encabezado `for` permite avanzar paso a paso, hacer pruebas unitarias ni reutilizarlo.

Usos legítimos: ninguno para el encabezado tal como está escrito. Las *ideas* (estado en un objeto, consultas puras sobre una lista, efectos en los extremos) son comunes.

## La ejecución diferida y el truco de convertir void en valor

Una nota antes del código: las dos entradas LINQ **no** son el reto compartido. No extraen horas aleatorias. Su semana laboral tiene cinco días fijos de 8 horas. El límite deja el total en exactamente 40.0 horas y ninguna tarjeta cruza el límite. Estas entradas enseñan la ejecución diferida, no la regla de parada.

### LinqChallenge1: una cadena fluida

Una sentencia de expresión terminada en `;` se construye con llamadas LINQ. Empieza en [`Program.cs` L45](../../src/LinqChallenge1/Program.cs#L45) y termina en `.Aggregate(...)`, que fuerza la cola diferida. Etapas:

| Etapa | Operador | Lección |
| --- | --- | --- |
| 1 | `Aggregate` sobre una semana laboral fija, `ctx.Add(...)` dentro de `new Func<...>(() => {...}).Invoke()` | `Aggregate` es de **evaluación inmediata**; se ejecuta primero. |
| tupla | `(..., ctx.SaveChanges())` ([L66-68](../../src/LinqChallenge1/Program.cs#L66-L68)) | Los elementos de la tupla se evalúan **de izquierda a derecha**. Esto sitúa el guardado después de que todas las entidades estén rastreadas. |
| 2 | `Enumerable.Repeat(x, 1).SelectMany(...)` y `.AsEnumerable()` ([L72-78](../../src/LinqChallenge1/Program.cs#L72-L78)) | El límite entre `IQueryable<T>` y `IEnumerable<T>`: EF traduce `Where/OrderBy/Select` a SQL y se detiene en `AsEnumerable()`. |
| 3-5 | `Aggregate`, `Select` construye la ventana WPF, `Select` emite pulsos y llama a `Application.Run()` | Las etapas diferidas de `Select` no hacen nada hasta que se enumeran. |
| final | `.Aggregate(0, (count, _) => count + 1)` | Un operador de evaluación inmediata al final arrastra toda la canalización diferida. |

¿Por qué hay dos `Enumerable.Repeat(..., 1)` anidados? C# permite pocas formas de expresión como sentencia (invocación, asignación, `await`...), pero no `x is var r && ...`. Por eso cada etapa se anida directamente como argumento del siguiente `Repeat`. Este convierte un valor de nuevo en una secuencia de un elemento para que el siguiente paso siga siendo un operador LINQ.

### LinqChallenge2: sintaxis de consulta hasta el fondo

Desde [`LinqChallenge2/Program.cs` L53](../../src/LinqChallenge2/Program.cs#L53) aparece la misma demostración, escrita casi por completo con `from`/`where`/`let`/`select`. Cuando un `let` debe colar una llamada a `void` ([L71-72](../../src/LinqChallenge2/Program.cs#L71-L72)), la envuelve en una consulta desechable de una fila: `from _track in Enumerable.Repeat(0, 1) ...`. Tortugas hasta el fondo, a propósito. El [README](../../src/LinqChallenge2/README.md) enumera lo que no puede usar sintaxis de consulta (`Aggregate`, `Repeat`, `ToList`, `Sum`, `Single`, `AsEnumerable`).

### ¿Qué acabamos de aprender?

- **LINQ es una canalización de ejecución, no solo un lenguaje de consulta.** Las etapas de evaluación inmediata o diferida y el proveedor (SQL u objetos) que ejecuta cada una determinan *cuándo ocurren tus efectos secundarios*. Mira la misma pregunta en [Haskell](haskell.md#la-es-perezosa-como-flujo-de-control).
- **Los límites entre proveedores son reales.** Todo lo anterior a `AsEnumerable()` se convierte en SQL; todo lo posterior es C# que se ejecuta en tu proceso.
- **Los efectos secundarios en una canalización diferida son un imán para los bichos**, y las entradas lo hacen visible.

Etiquetas: el comportamiento de ejecución diferida o inmediata de cada operador está **garantizado** (documentado). El orden de evaluación de izquierda a derecha de las tuplas está **garantizado** por la especificación de C#. El comportamiento por el cual EF traduce una expresión dada está **permitido por la implementación** y depende del proveedor.

### Haz esto en producción y te despiden

- **Mutación oculta.** Ambos acumuladores `Aggregate` se modifican in situ (`list.Add`). Es un atajo pragmático, no la pureza de LINQ.
- **La enumeración repetida ejecuta de nuevo los efectos.** Una consulta con un efecto secundario en un `Select` que se enumera dos veces ejecuta el efecto secundario dos veces.
- **Afinidad con el hilo de la interfaz.** Crear y procesar una ventana WPF dentro de una lambda `Select` solo funciona por el hilo STA y `Application.Run()`. `ShutdownMode` es `OnExplicitShutdown`, así que el controlador `Completed` de la animación termina la aplicación, no "se cerró la última ventana".
- **Datos fijos.** Ambas entradas LINQ generan una semana laboral *fija* de cinco días de 8 horas, no tarjetas aleatorias de 10 a 19 horas. Consulta [problemas bloqueantes](../problemas-bloqueantes.md#c-y-linq).

### Ahora rómpelo tú

Consulta los [ejercicios](../exercises.md#b7-linq-enumera-dos-veces-verificado).

## XAML

[`xaml/Loader.cs` L10-15](../../src/xaml/Loader.cs#L10-L15) es una sola expresión: `new Application().Run((Window)XamlReader.Load(File.OpenRead(args[0])))`. Todo lo demás está en el archivo `.xaml` y se ejecuta **mientras se analiza el archivo**.

### ¿Cómo es posible siquiera?

| Mecanismo | Papel |
| --- | --- |
| `XamlReader.Load` | el intérprete: el análisis sintáctico *es* la ejecución |
| `ObjectDataProvider` | la instrucción: construye cualquier objeto, llama a cualquier método y se activa al analizarse. El orden del documento es el contador de programa. |
| Arreglos "portadores" | las variables: un proveedor llena un `char[]` o `byte[]` in situ; el siguiente lo lee ([`efcore.xaml` L15-30](../../src/xaml/efcore.xaml#L15-L30) muestra la cadena `Next` -> `ToString` -> `CopyTo`) |
| Motores de expresiones (`DataTable.Compute("Sum(h)")`, `DataView.RowFilter`, SQL) | la ALU y los condicionales |
| `Delegate.CreateDelegate` en marcado | un `Thread` construido, iniciado y unido desde XAML |

### Letra chica, pero honesta

- **El bucle está desenrollado**: cuatro pasadas copiadas y pegadas. "Cuatro categorías" está incorporado al marcado, así que esta entrada puede repartir como máximo cuatro tarjetas. Con la semilla incluida (`Random(42)`: 16, 11, 11, 15 horas), siempre reparte cuatro y termina en 53. Por eso nunca ocurre el caso en que cuatro tarjetas suman un total de exactamente 40 (que debería continuar hasta una quinta). Es la única entrada con ese límite.
- **La ramificación la hace SQL o `DataTable`**, no los disparadores de WPF.
- **`Random(42)` tiene una semilla fija** en los archivos `.xaml`, así que las horas son las mismas en cada ejecución.
- **`XamlChallenge1.csproj` tiene `<Page Remove="**/*.xaml" />`**, así que los archivos se cargan en tiempo de ejecución y nunca se compilan. Ese *es* el propósito.
- **Tres variantes**: `strict.xaml` (solo tipos .NET, guarda XML), `sqlite.xaml`, `efcore.xaml`. La regla de parada es una cláusula SQL `WHERE` o un disparador de SQLite.

### ¿Qué acabamos de aprender?

Se supone que XAML *describe* un árbol de objetos. El analizador sintáctico no lo impone: con `ObjectDataProvider` y algunos tipos integrados, el análisis sintáctico y la ejecución se vuelven el mismo acto. Una [entrada de blog](../../docs/graficos-de-barras-apiladas.md) sobre Web Forms de 2013 impulsó la misma idea (un gráfico sin código subyacente), así que el linaje es real.

Etiquetas: la documentación de WPF indica que está **garantizado** que `ObjectDataProvider` llame a métodos al construir; depender de la evaluación en el orden del documento y de arreglos portadores en el mismo lugar es **aprovechado por accidente**.

**Activado en producción**: la invocación arbitraria de métodos desde un archivo de marcado es una superficie de ejecución de código. Cargar XAML no confiable con `XamlReader.Load` es un riesgo conocido. Las herramientas (diseñadores y linters) suponen que el archivo es dato.

## Las adaptaciones de una sola sentencia: mismo truco, distinta maquinaria

Las adaptaciones de Ken conservan la regla del bucle sin cuerpo y usan las piezas propias de cada lenguaje. Un buen ejercicio es encontrar las tres cláusulas de cada lenguaje.

| Adaptación | Mecanismo de la cabecera | Peculiaridad que vale la pena robar |
| --- | --- | --- |
| [Java](../../src/JavaChallenge1/README.md) | Cabecera `for`; una clase anónima guarda el estado; ventana Swing ensamblada desde XML de Spring con SpEL | Un bloque de texto XML como interfaz; el README compara las cuatro adaptaciones |
| [Kotlin](../../src/KotlinChallenge1/README.md) | `for (pass in generateSequence(...) {...})`; un valor nulo de `takeIf` termina la secuencia | El cuerpo se ejecuta una vez antes de la primera comprobación, una diferencia documentada |
| [Python](../../src/PythonChallenge1/README.md) | `for _ in iter(<lambda>, False): ...` | No hay bucles `;`, así que una tupla y `[-1]` sustituyen al operador coma; widgets Tk creados desde una cadena de texto XML con `getattr(tk, e.tag)` |
| [Go](../../src/GoChallenge1/README.md) | Un `for` real de tres cláusulas; auxiliares como `Seq` y `After` en `helpers.go` | Las operaciones que solo admiten sentencias tuvieron que ocultarse en un archivo auxiliar, el costo declarado de la versión Go |
| [Rust](../../src/RustChallenge1/README.md) | `for _ in std::iter::successors(...) {}` ([`main.rs` L19](../../src/RustChallenge1/src/main.rs#L19)) | Sin `;`, `let` ni `return` en `main`; `match x { name => ... }` reemplaza a `let`; una prueba examina el código fuente para imponerlo |

## ¿En qué circunstancias esta idea terrible se volvería razonable?

Poner todo en una cabecera de `for`: nunca. Pero conviene saber que LINQ es diferido y que `IQueryable` y `IEnumerable` son mundos distintos. También conviene saber que `DbContext` no es seguro para hilos y que el analizador sintáctico de XAML puede llamar métodos. Aprende todo eso *antes* de que te lo enseñe un bicho en producción.

<!-- BEGIN GENERATED program-flow:languages/csharp-linq-xaml.md -->
## How each program runs

Each picture below is the `## Program Flow` section of an entry's README, copied here by the build. It shows how that program makes the work happen: what the language, runtime or tool really does. [The introduction](../introduccion.md#qué-hace-el-reto) shows what the challenge asks for and where entries differ.

### Program flow of `ModernChallenge1`

From [`ModernChallenge1`](../../src/ModernChallenge1/README.md) ([source section](../../src/ModernChallenge1/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: ModernChallenge1: a for statement whose false branch runs the WPF message loop
    accDescr: A flowchart. The initializer builds one anonymous object with the EF Core context, a category enumerator, a WPF Application, a Mutex and an XElement. The condition is true while the LINQ sum is 40 or less and MoveNext succeeds. Then the empty body runs and the iterator draws hours, adds a row to the context and starts a thread that waits on the Mutex and saves through MethodInfo.Invoke. When the condition is false, XamlReader.Load builds the window from a string and the XElement becomes its DoubleAnimation. Application.Run then runs the WPF message loop until the window closes, and IsNaN of its result is false, so the for ends.
    A["Initializer: anonymous object holds EF context, enumerator, WPF Application, Mutex, XElement"] --> B{{"Condition: LINQ Sum <= 40 and MoveNext()?"}}
    B -->|true| C["Empty body"]
    C --> D["Iterator: draw hours, add a row, start a Thread"]
    D --> B
    D -.-> T["Thread: Mutex.WaitOne, SaveChanges via MethodInfo.Invoke, ReleaseMutex"]
    B -->|false| E["XamlReader.Load builds the window from a string; the XElement is its DoubleAnimation"]
    E --> F["Application.Run: the WPF message loop runs until the window closes"]
    F --> G["Double.IsNaN of the result is false: the for ends"]
```

**What this shows:** the original stunt. One `for` statement with an empty body, in which the condition and the iterator do all the work. While the total is 40 or less the condition is true. When it is not, the condition builds and shows the window, and the window's blocking call returns. Then `Double.IsNaN(i.app.Run(...))` is `false`, which ends the loop.

**Why this mechanism matters:** `Application.Run` is a UI framework's own loop, started from inside a loop condition. The animation fades the window by itself: nothing in `Program.cs` subscribes to an event to do it. See [`xaml`](../../src/xaml/README.md) for a stricter view of what that runtime parsing does.

### Program flow of `GoChallenge1`

From [`GoChallenge1`](../../src/GoChallenge1/README.md) ([source section](../../src/GoChallenge1/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: GoChallenge1: one for statement, a goroutine and a dialog served over HTTP
    accDescr: A flowchart. The initializer builds a state struct and opens the repository. The condition is true while the total is 40 or less and categories remain. Then the empty body runs, and the post statement runs Seq, which locks, adds hours, stages a card, unlocks, and starts a goroutine that saves the staged cards. When the condition is false, After runs ShowDialog, which serves a page and waits for the browser to post that it closed, then WaitForSaves waits for the goroutines, and the condition returns false so the for ends.
    A["Initializer: build the state struct, open SQLite"] --> B{{"Condition: total <= 40 and categories left?"}}
    B -->|true| C["Empty body"]
    C --> D["Post: Seq runs its arguments in order: lock, hours, card, unlock, spawn"]
    D --> B
    D -.->|go| G["Goroutine: lock, SaveAll by reflection, unlock"]
    B -->|false| E["After: ShowDialog serves a page on loopback and waits for /closed"]
    E --> W["WaitForSaves waits for the goroutines"]
    G -.-> W
    W --> X["After returns false: the for ends"]
```

**What this shows:** Go's `for` has the same three clauses as the C# original, but Go allows only simple statements there. So the work moves into helper functions, and `Seq(...)` runs its arguments in order in place of the comma list. The dashed edges are the concurrent part: each pass starts a goroutine, and the program must wait for all of them before it exits.

**Why this mechanism matters:** the loop ends through its condition, not through a `break`. The `||` makes the false branch do the final work (show the page, wait for the saves) and then yield `false`. The window is a browser page, because Go has no standard-library GUI.

### Program flow of `JavaChallenge1`

From [`JavaChallenge1`](../../src/JavaChallenge1/README.md) ([source section](../../src/JavaChallenge1/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: JavaChallenge1: a for statement whose false branch opens a modal dialog
    accDescr: A flowchart. The initializer builds an anonymous object with the Spring context, repository, hours, a category iterator and a lock. The condition is true while the total is 40 or less and a category remains. Then the empty body runs and the update locks, adds hours, stages a card, unlocks and starts a thread that saves through reflection. When the condition is false, the else branch builds a Swing dialog from Spring XML at run time and shows it. The modal dialog blocks while a Timer bean fades the label colors. When it closes, Double.isNaN turns the result into false and the for ends.
    A["Initializer: anonymous class holds Spring context, repository, hours, categories, lock"] --> B{{"Condition: total <= 40 and categories.hasNext()?"}}
    B -->|true| C["Empty body"]
    C --> D["Update: lock, add hours, stage a card, unlock, start a Thread"]
    D --> B
    D -.-> T["Thread: saveAll through ReflectionUtils"]
    B -->|false| E["Else branch: build a Swing dialog from Spring XML at run time"]
    E --> F["setVisible blocks while a Timer bean fades the colors"]
    F --> G["Dialog closes: Double.isNaN turns the result into false"]
```

**What this shows:** the literal three-clause `for (init; condition; update) { }`. The condition decides between "go round again" and "show the window, then say false". The window is built from Spring XML bean definitions when it is needed, and the modal dialog does not return until the user closes it.

**Why this mechanism matters:** this entry keeps control flow in the `for` and puts a framework's blocking call (a modal dialog with its own event handling) inside the condition. The dashed thread is the original's deliberately awkward background save.

### Program flow of `KotlinChallenge1`

From [`KotlinChallenge1`](../../src/KotlinChallenge1/README.md) ([source section](../../src/KotlinChallenge1/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: KotlinChallenge1: a generated sequence ends when takeIf returns null
    accDescr: A flowchart. The seed object is the first value of generateSequence. The empty for body runs. The sequence then asks its next function for the next value. takeIf tests whether the total is 40 or less and a category remains. If so, a chain of also calls locks, adds hours, stages a card, unlocks and starts a thread, and the same object is the next value, so the body runs again. If not, the else branch shows a Swing dialog built from Spring XML and ends with let false, so takeIf returns null and the sequence, and the for, end.
    A["Seed: an object expression holds the state"] --> B["Empty for body"]
    B --> C["generateSequence asks for the next value"]
    C --> D{{"takeIf: total <= 40 and categories left?"}}
    D -->|yes| E["also chain: lock, add hours, stage a card, unlock, start a Thread"]
    E --> B
    D -->|no| F["Else branch: show the Swing dialog, then let false"]
    F --> G["takeIf returns null: the sequence is over"]
```

**What this shows:** Kotlin has no three-clause `for`, so the loop iterates a sequence. The condition is `takeIf`, and "stop" is a `null`. The update is the chain of `?.also { ... }` calls that runs only when the condition passed. The body runs once before the first test, which makes no difference here because the body is empty.

**Why this mechanism matters:** it is the same three jobs as the Java port (initialize, test, update), carried by a lazy sequence that is pulled one value at a time. Ending the sequence is a value (`null`), not a statement.

### Program flow of `LinqChallenge1`

From [`LinqChallenge1`](../../src/LinqChallenge1/README.md) ([source section](../../src/LinqChallenge1/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: LinqChallenge1: an eager fold first, then a lazy tail that the last Aggregate forces
    accDescr: A flowchart with two groups. The eager group runs first because it is the innermost argument. An Aggregate folds the five fixed days into tracked entities and refuses a day that would pass 40 hours, and then the tuple calls SaveChanges. The deferred group is a chain of LINQ stages that does nothing until asked. The final Aggregate asks. That pulls the EF Core query and the return to objects, then a second Aggregate that folds the saved rows into a report, then the stage that builds and shows the window, then the stage that starts the pulse and calls Application.Run, which pumps the dispatcher until the window closes.
    subgraph E["Eager: runs first, as the innermost argument"]
        A["Aggregate: fold the five fixed days into tracked entities, refuse a day that passes 40 h"] --> B["Tuple element: SaveChanges runs after every entity is tracked"]
    end
    subgraph D["Deferred: nothing runs until the final Aggregate asks"]
        C["Repeat 1 then SelectMany: EF Core query, then AsEnumerable"] --> F["Aggregate: fold the saved rows into a report"]
        F --> G["Select: build and show the WPF window"]
        G --> H["Select: start the pulse, Application.Run pumps the dispatcher until the window closes"]
    end
    B --> C
    Z["Final Aggregate: the demand that forces the whole tail"] -.->|pulls| C
```

**What this shows:** the whole program is one expression, so the order of work is the order of *evaluation*. The inner `Aggregate` is eager and runs first. Everything after it is a lazy chain of `LINQ` stages, and the last `Aggregate` is what makes them run. The dotted edge is demand, not data.

**Why this mechanism matters:** this is the difference between a query as a description and a query as an execution. `Enumerable.Repeat(…, 1)` turns one value into a one-element sequence so that each stage can stay a real `LINQ` operator. Every `void` call is wrapped to return a value, as the `void`-to-value trick (a section of this README) explains.

### Program flow of `LinqChallenge2`

From [`LinqChallenge2`](../../src/LinqChallenge2/README.md) ([source section](../../src/LinqChallenge2/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: LinqChallenge2: query syntax over the five fixed days, forced by one Single
    accDescr: A flowchart. The first query ranges over the five fixed days. Its where clause recomputes the running total as a prefix sum, with no accumulator, and keeps a day only while the total is 40 or less. A let clause wraps the EF Core Add in a one-row query to get a value from a void call. SaveChanges follows. The second query ranges over the EF Core query for this run, crossing to objects with AsEnumerable. An Aggregate folds the saved rows into a report. Further let clauses, each a one-row query, build the window and the pulse. A final Single forces the lazy pipeline to run and returns its one value.
    A["from day in WorkWeek: the five fixed days"] --> B["where: prefix sum of hours up to this day is 40 or less"]
    B --> C["let tracked: a one-row query wraps ctx.Timecards.Add"]
    C --> D["SaveChanges, after all days are tracked"]
    D --> E["from persisted in the EF query, AsEnumerable: crossing to objects"]
    E --> F["Aggregate: fold the saved rows into a report"]
    F --> G["let window, let pulse: each a one-row query around a void WPF call"]
    G --> H["Single: forces the lazy pipeline and returns its one value"]
```

**What this shows:** the same data path as [`LinqChallenge1`](../../src/LinqChallenge1/README.md), written with query syntax. The `where` clause applies the cap: it recomputes a prefix sum for each day instead of keeping a running total in a variable. Nothing runs until the closing `Single()`.

**Why this mechanism matters:** query syntax is only a way to write method calls. The compiler lowers `where` to `Where`, `let` to a `Select` projection and a further `from` to `SelectMany`. An identity `select` may be dropped. So the execution engine does not change. The one-row query around each `void` call is a joke that proves how far the syntax reaches.

### Program flow of `PythonChallenge1`

From [`PythonChallenge1`](../../src/PythonChallenge1/README.md) ([source section](../../src/PythonChallenge1/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: PythonChallenge1: iter with a sentinel calls one function until it returns False
    accDescr: A flowchart. A lambda builds the function step from the state object. The for statement iterates iter(step, False), so it calls step again and again. Each call tests whether the total is 40 or less and a category remains. If so, a tuple of calls runs left to right: lock, add hours, stage a card, unlock, start a thread that saves. The last item of the tuple is True, which is not the sentinel, so the empty body runs and the loop calls step again. If not, the else branch builds a Tk window from an XML string and calls mainloop, which blocks until the window closes, and step returns False. That equals the sentinel, so iter stops and the for ends.
    A["Initializer: a lambda takes the state and returns step"] --> B["for _ in iter(step, False) calls step()"]
    B --> C{{"step: total <= 40 and categories left?"}}
    C -->|yes| D["Tuple, left to right: lock, hours, card, unlock, Thread; value True"]
    D -->|"True: the body is ..., call step again"| B
    D -.-> T["Thread: save_all"]
    C -->|no| F["Else: build a Tk window from XML, mainloop blocks"]
    F --> G["step returns False, the sentinel: iter stops"]
```

**What this shows:** Python has no three-clause `for`, so the loop is `iter(step, False)`: call `step` until it returns the sentinel. One conditional expression is the test, and a tuple stands in for the comma list. Python evaluates the tuple's items in order, and the last item (`True`) is the value of the update.

**Why this mechanism matters:** the stop is a return value compared by `iter` with the sentinel, not a condition that the `for` itself checks. The window shows the same idea as the other ports: the final branch does the last work, then returns the value that ends the loop.

### Program flow of `RustChallenge1`

From [`RustChallenge1`](../../src/RustChallenge1/README.md) ([source section](../../src/RustChallenge1/README.md#flujo-del-programa)).

```mermaid
flowchart TD
    accTitle: RustChallenge1: std::iter::successors ends when next returns None
    accDescr: A flowchart. successors starts from an immutable DemoBatch. The empty for body runs, then successors calls next with the batch. If the total is 40 or less and a category remains, next returns Some of a new batch with one more card, and the body runs again. If not, a scoped worker thread saves the batch in one SQLite transaction and is joined. Then a GTK window is built from Builder XML, and a glib MainLoop runs until the window closes while a timeout redraws the background. Then next returns None and the for ends.
    A["first: Some(DemoBatch) is the first value"] --> B["Empty for body"]
    B --> C["successors calls next(batch)"]
    C --> D{{"total <= 40 and categories left?"}}
    D -->|yes| E["Some(batch.extended(hours)): a new immutable batch with one more card"]
    E --> B
    D -->|no| F["thread::scope: a worker saves the batch in one transaction; join waits"]
    F --> G["GTK Builder XML makes the window; glib MainLoop.run blocks, a timeout redraws"]
    G --> H["Window closed: next returns None, the for ends"]
```

**What this shows:** `std::iter::successors(first, next)` carries the three jobs of a `for`: `first` is the initializer, `next` is both the condition and the update, and returning `None` is the stop. The state is never mutated. Each step builds a new `DemoBatch`.

**Why this mechanism matters:** saving is a joined, scoped thread, so the program never says "saved" before the transaction finished. The GTK window runs its own event loop (`MainLoop.run`) inside the `next` call, which is the last step before the loop ends.

### Program flow of `xaml`

From [`xaml`](../../src/xaml/README.md) ([source section](../../src/xaml/README.md#flujo-del-programa)).

```mermaid
sequenceDiagram
    accTitle: xaml: parsing the file is running the program
    accDescr: A sequence diagram of efcore.xaml. Loader.Main creates the data folder and calls XamlReader.Load. The XAML parser builds the nodes in document order, and each ObjectDataProvider fires as soon as it is built. Four unrolled passes each draw a random number into a carrier array, build a card from it, and insert it with EF Core. A SQL trigger deletes a row if the earlier rows already total more than 40. The parser returns the finished window. Application.Run then shows the window, a Loaded event trigger starts the fade storyboard, and the run ends when the window closes.
    participant L as Loader.Main
    participant P as XAML parser
    participant O as ObjectDataProvider nodes
    participant D as SQLite and its trigger
    participant W as Window and dispatcher
    L->>P: XamlReader.Load(file)
    loop four copies, in document order
        P->>O: build the next provider node: it fires at once
        O->>D: random hours, via a carrier array, then Add and SaveChanges
        D-->>D: trigger deletes the row if earlier rows total over 40
    end
    P-->>L: the finished Window object
    L->>W: Application.Run(window)
    W-->>W: Loaded event trigger starts the fade storyboard
    W-->>L: the window closes and Run returns
```

**What this shows:** there is no loop and no stop rule in the markup's control flow. The parser walks the document once, from top to bottom, and each provider does its work at the moment it is built. The four passes are four copies, and the 40-hour limit is a trigger inside SQLite, which removes a row that comes too late.

**Why this mechanism matters:** the program counter is document order. The only event in the picture is the `Loaded` trigger, and it only starts an animation. The program's logic does not subscribe to anything. This is a parser used as an interpreter, not event-driven code. Shown here is `efcore.xaml`; `strict.xaml` and `sqlite.xaml` share the shape.
<!-- END GENERATED program-flow:languages/csharp-linq-xaml.md -->

## La informática detrás de esta página

<!-- BEGIN GENERATED concepts:languages/csharp-linq-xaml.md -->
The computer-science ideas behind this page: [Threat model](../informatica/01-lectura-de-un-programa-adversarial.md#modelo-de-amenazas), [Arbitrary code execution](../informatica/01-lectura-de-un-programa-adversarial.md#ejecución-de-código-arbitrario), [Computation versus orchestration](../informatica/02-que-cuenta-como-maquina.md#cálculo-frente-a-orquestación), [Control flow](../informatica/03-flujo-de-control-y-continuaciones.md#flujo-de-control), [Evaluation strategies](../informatica/04-evaluacion-y-demanda.md#estrategias-de-evaluación), [Eager evaluation](../informatica/04-evaluacion-y-demanda.md#evaluación-inmediata), [Lazy evaluation](../informatica/04-evaluacion-y-demanda.md#evaluación-perezosa), [Deferred execution](../informatica/04-evaluacion-y-demanda.md#ejecución-diferida), [Iterators and generators](../informatica/04-evaluacion-y-demanda.md#iteradores-y-generadores), [First-class and higher-order functions](../informatica/04-evaluacion-y-demanda.md#funciones-de-primera-clase-y-de-orden-superior), [Monoids and folds](../informatica/04-evaluacion-y-demanda.md#monoides-y-plegados), [Dataflow programming](../informatica/04-evaluacion-y-demanda.md#programación-por-flujo-de-datos), [Parsing](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#análisis-sintáctico), [Declarative programming](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#programación-declarativa), [Domain-specific languages](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#lenguajes-específicos-de-dominio), [Markup languages](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#lenguajes-de-marcado), [Language-theoretic security](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#seguridad-basada-en-teoría-de-lenguajes), [Weird machines](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#máquinas-raras), [Interpreters and virtual machines](../informatica/05-lenguajes-formales-como-sustratos-de-computacion.md#intérpretes-y-máquinas-virtuales), [State](../informatica/06-estado-mas-alla-de-las-variables.md#estado), [Closures and lexical environments](../informatica/06-estado-mas-alla-de-las-variables.md#clausuras-y-entornos-léxicos), [Reflection and metaprogramming](../informatica/06-estado-mas-alla-de-las-variables.md#reflexión-y-metaprogramación), [Serialization, deserialization and object pickling](../informatica/06-estado-mas-alla-de-las-variables.md#serialización-deserialización-y-pickling-de-objetos), [Side effects](../informatica/07-efectos-errores-y-confirmacion.md#efectos-secundarios), [Thread safety and thread affinity](../informatica/07-efectos-errores-y-confirmacion.md#seguridad-entre-hilos-y-afinidad-de-hilo), [The event loop and scheduling turns](../informatica/10-eventos-retrollamadas-y-flujo-de-control-reactivo.md#el-bucle-de-eventos-y-la-planificación-de-turnos).
<!-- END GENERATED concepts:languages/csharp-linq-xaml.md -->
