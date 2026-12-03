# Record of step 02-pilot

Date: 2026-12-03. Editor draft for the owner (Jim). Reader: R1.

No book source, PO file or glossary changed in this step. Every variant below is a proposal only. The owner decides in step 03.

Source revision of the current Spanish text: the plan branch at `5d9bda9c` plus the plan commits. English source: the pin in `translation/source.json` (`29a2d0e5`). The English text below comes from the `msgid` of the PO entry.

## Summary of the results

| Sample | Question tested | Draft result |
| --- | --- | --- |
| 1. Concept `callback.md` | Spanish-first or English-first; definition alone or with a "llamar de vuelta" aid | The current definition says "después". It contradicts the next paragraph. Replace it. The aid helps only if it also says "enseguida o más tarde". |
| 2a. Events README (line 145) | Spanish-first or English-first in code-facing prose | Spanish-first keeps D3 and the glossary. English-first needs a glossary change and a gender change in the next sentence. |
| 2b. Events README (line 104) | The test sentence for registration and timing | The test sentence is too vague. It is also wrong for this program. A tighter sentence is proposed. |
| 3. Course document, "El semestre como algoritmo" | Join one pair of short sentences, 29-word limit | One join works. Counts are 7, 17, 10 and 12. |

Recommended term variant: Spanish-first **retrollamada** (*callback*) with the new short definition (variant 1B). Add the "llamar de vuelta" aid (variant 1C) only at the first use in the concept passage, and only in the form that says "enseguida o más tarde". Reasons are in the section "Recommendation". The owner decides.

## Sample 1: the callback concept

Path: `lessons/cs-source/concepts/callback.md`, first paragraph (the page title is "Retrollamadas"). PO: `translation/po/lessons/cs-source/concepts/callback.md.po`, msgctxt `s-2b1120b091c8-0001`. Second paragraph is msgctxt `s-f6b37ac39e46-0002`.

### Original (verbatim, paragraph 1)

> Una **retrollamada** (*callback*) es código que entregas a otro componente para que lo llame después. Quien llama decide cuándo y tú decides qué hacer. Existe porque una biblioteca o un motor suele saber *cuándo* pasa algo (se escribió un registro, una coincidencia llegó a un punto o venció un temporizador). Ese componente no puede saber *qué* quieres hacer al respecto. Las retrollamadas son la puerta que te abre la herramienta.

English `msgid`: "A **callback** is code that you give to someone else, to be called later. The caller decides when, and you decide what. It exists because a library or an engine often knows *when* something happens (a record was written, a match reached a point, a timer expired) and cannot know *what* you want to do about it. Callbacks are how a tool lets you in."

First sentence of paragraph 2 (verbatim): "La retrollamada se puede invocar enseguida, antes de que retorne la función que la recibió (una llamada *síncrona*). También se puede invocar después, desde el bucle de eventos (una llamada *asíncrona*)."

Back-translation of the original: "A **callback** is code that you hand to another component so that it calls it later. The one who calls decides when, and you decide what to do." (Same as the English source.)

Finding: sentence 1 says "después" (later). Paragraph 2 says the call can come at once. The two statements disagree. The English source has the same fault. The glossary entry says to never define a callback by a delay.

### Variant 1B: Spanish-first, definition alone

> Una **retrollamada** (*callback*) es una función que le pasas a otro código para que la llame cuando corresponda. Quien la llama decide cuándo y cuántas veces; tú decides qué hacer.

Back-translation: "A **retrollamada** (*callback*) is a function that you pass to other code so that it calls it when the time comes. The one who calls it decides when and how many times; you decide what to do."

Reason: it keeps D3 and the first-use gloss. "Cuando corresponda" allows a call at once or later. "Cuándo y cuántas veces" leaves timing and frequency to the caller. No event is named, so calls with no event are allowed. Word counts: 18 and 12.

### Variant 1C: Spanish-first, definition plus the memory aid

> Una **retrollamada** (*callback*) es una función que le pasas a otro código para que la llame cuando corresponda. El nombre inglés se lee así: *call back*, «llamar de vuelta». Tú entregas la función y el otro código te la llama de vuelta, enseguida o más tarde, una vez o muchas. Quien la llama decide cuándo y cuántas veces; tú decides qué hacer.

Back-translation: "A **retrollamada** (*callback*) is a function that you pass to other code so that it calls it when the time comes. The English name reads like this: *call back*, "to call back". You hand over the function and the other code calls it back to you, at once or later, once or many times. The one who calls it decides when and how many times; you decide what to do."

Reason: this is the breakdown that R1 gave (G3). The aid fixes the name in memory. Risk: "call me back" suggests a reply after a wait. That would push the reader toward asynchronous calls only. So the aid must say "enseguida o más tarde". The aid appears once, here. It does not become a term. The text keeps "retrollamada" everywhere else. Word counts: 18, 10, 21, 12.

### Variant 1D: English-first, definition alone

> Un **callback** (retrollamada) es una función que le pasas a otro código para que la llame cuando corresponda. Quien la llama decide cuándo y cuántas veces; tú decides qué hacer.

Back-translation: "A **callback** (retrollamada) is a function that you pass to other code so that it calls it when the time comes. The one who calls it decides when and how many times; you decide what to do."

Reason: the reader may search the documentation or an error message for "callback". This order puts the searchable word first. Costs: the glossary bans the bare word "callback" and the lint I7 enforces the ban. The title "Retrollamadas", the file names and about 49 uses would need review. Gender changes: "un callback" is masculine, "una retrollamada" is feminine. Each pronoun after the term must follow. The owner must approve this change in step 03 before any corpus edit.

### Technical read of sample 1

- Synchronous call: the PCRE2 callout runs inside the match (`src/regex-pcre2/timecards.c`, the callout function `dispatch`). It is called many times and returns a value. Variants 1B to 1D allow it.
- Asynchronous call: `setImmediate` in `src/javascript-events/timecards.mjs` calls its function once, in a later turn.
- Repeated calls: `setInterval` in the same file calls its function many times. `tar --checkpoint-action` runs its command at each checkpoint (`src/tar-gnu-weird/run-clock.sh`).
- With an event and without: the `EventEmitter` listeners are tied to named events. The PCRE2 callout and the tar checkpoint action have no event name.
- Frequency: the definition does not say once or many. "Cuántas veces" leaves it to the caller.
- Limit of the word "función": the tar action is a shell command, not a function. The concept paragraph 2 already says "un comando". The definition says "una función". It is a simplification. Decision for the owner: keep "función" and let paragraph 2 show the command, or write "código (una función o un comando)".

### Question for R1 (short reread, sample 1)

1. Which of 1B, 1C and 1D is easiest to follow?
2. Which word would you type into a search engine: "retrollamada" or "callback"?
3. After you read the definition, can you say who calls the function and when? Can it be called at once?
4. In 1C, does "llamar de vuelta" help you remember the term, or does it make you think the call always comes later?

## Sample 2a: term order in code-facing prose (Events README)

Path: `src/javascript-events/README.md`, line 147, section "Cuando un oyente de eventos lanza una excepción" (the paragraph that starts "Un oyente de eventos que lanza una excepción"). PO: `translation/po/src/javascript-events/README.md.po`, msgctxt `s-029593dd47a0-0061`.

### Original (verbatim)

> Un oyente de eventos que lanza una excepción la envía *hacia arriba*, a través de `emit()`, hasta quien lo llamó. Aquí sería una retrollamada (*callback*): una función que se entrega a otro código, que decide cuándo la llama. Nadie la espera, así que la excepción terminaría el proceso.

English `msgid`: "A listener that throws sends its exception *up* through `emit()` to whoever called it. Here that would be a callback that nobody waits for, so the exception would kill the process."

Back-translation: "An event listener that throws an exception sends it *up*, through `emit()`, to whoever called it. Here that would be a callback (*callback*): a function that is handed to other code, which decides when it calls it. Nobody expects it, so the exception would end the process."

### Variant 2A-B: Spanish-first with the new definition

> Aquí sería una retrollamada (*callback*): una función que le pasas a otro código para que la llame cuando corresponda. Nadie la espera, así que la excepción terminaría el proceso.

Back-translation: "Here that would be a retrollamada (*callback*): a function that you pass to other code so that it calls it when the time comes. Nobody expects it, so the exception would end the process."

Reason: same wording as 1B. One definition for the whole edition is easier to check.

### Variant 2A-C: English-first

> Aquí sería un *callback* (retrollamada): una función que le pasas a otro código para que la llame cuando corresponda. Nadie lo espera, así que la excepción terminaría el proceso.

Back-translation: "Here that would be a *callback* (retrollamada): a function that you pass to other code so that it calls it when the time comes. Nobody expects it, so the exception would end the process."

Reason: in a passage about `emit()`, a reader who looks for the Node.js documentation sees the same word at once. Cost: same as 1D. Here "Nadie la espera" becomes "Nadie lo espera", because the subject changes from "retrollamada" to "callback".

Question for R1: in this sentence, is the English word or the Spanish word easier to match with `emit()` and with the Node.js documentation? Which would you search for?

Note on D3: this step does not change D3. The glossary bans the bare word "callback" and the phrase "llamada de vuelta". Variant 1C uses the verb phrase "llamar de vuelta", which the ban does not match. The owner should still confirm this.

## Sample 2b: the test sentence (Events README)

Path: `src/javascript-events/README.md`, line 106, section "Cómo funciona el truco", subsection "Los eventos". PO: `translation/po/src/javascript-events/README.md.po`, msgctxt `s-5fe05e9f0234-0040`. The test sentence would follow this paragraph. The table follows it.

### Previous paragraph (verbatim)

> [`timecards.mjs`](timecards.mjs) registra diez oyentes de eventos en un solo `EventEmitter`. Nueve son los pasos de la máquina de estados. El décimo convierte un evento `error` suelto en `failed` (mira más abajo). Lee la tabla de arriba abajo y el programa de arriba abajo: coinciden.

English `msgid`: "`timecards.mjs` registers ten listeners on one `EventEmitter`. Nine are the steps of the state machine. The tenth turns a stray `error` event into `failed` (see below). Read the table from top to bottom, and the program from top to bottom: they agree."

Back-translation: "`timecards.mjs` registers ten event listeners on one `EventEmitter`. Nine are the steps of the state machine. The tenth turns a stray `error` event into `failed` (see below). Read the table from top to bottom and the program from top to bottom: they match."

### Test sentence from the step (verbatim)

> El programa registra las funciones, pero otra parte del sistema las llama cuando ocurre el evento.

Back-translation: "The program registers the functions, but another part of the system calls them when the event happens." (16 words)

Reading it after the paragraph: registration and timing are in one sentence, as the step wants. Three problems:

1. "Otra parte del sistema" is vague. The caller is `EventEmitter`, and the paragraph just named it.
2. "El programa" both registers the listeners and emits the events. In `timecards.mjs` the listeners call `events.emit(...)` and the first `emit('start')` is in the program's last line. So "otra parte" suggests an outside source that does not exist for most events. Only `frame` (a timer) comes from outside the listeners.
3. "Cuando ocurre el evento" suggests a later, outside event. The next subsection says `emit()` is a call and returns only after the listeners return. So most of these calls happen at once. The sentence would pull the reader the wrong way just before the lesson "Dos tipos de luego".

### Variant 2B: tighter sentences

> Registrar un oyente solo guarda la función. Quien la llama es el `EventEmitter`, cada vez que se emite ese evento con `emit`.

Back-translation: "Registering a listener only stores the function. The one that calls it is the `EventEmitter`, each time that event is emitted with `emit`." (7 and 15 words)

Reason: it names the caller and the trigger. It allows one call or many calls. It says nothing about delay, so it does not conflict with the next subsection. It keeps the roles apart: registering, emitting, calling.

Read in context (paragraph, then variant): the paragraph says what the program registers. The variant says what registration does and who calls. The table that follows ("El oyente de eventos hace") then reads as the content of the functions. Both roles stay clear.

Risk: "emit" in plain code font can look like an English word in the sentence. It is a literal API name, so it stays as printed (rule 13).

Question for R1: after you read the paragraph and the two sentences, who calls the listener, and when? Is it clear that registering the function does not run it?

## Sample 3: a strict paragraph (course document)

Path: `docs/programa-del-curso.md`, section "El semestre como algoritmo", the paragraph before the diagram. PO: `translation/po/docs/curriculum.md.po`, msgctxt `s-30913e972320-0012`. This text is tier T1 (strict). The limit is 29 words in a descriptive sentence (`translation/house-style.es.md`, rule 2). The source writes the letter B as the macro `{{phase.1.letter}}`. A later edit must keep the macro.

### Original (verbatim)

> El curso sigue las reglas que enseña. No usa una variable como contador. La fase es el estado, como en los programas que leerás. Una revisión al final decide si el curso se detiene. Si la revisión falla, la segunda pasada vuelve a empezar en B.

English `msgid`: "The course follows the rules it teaches. No counter variable drives it. The phase is the state, as in the programs you will read. A review at the end decides whether to stop. If it fails, the second pass starts at W again."

Back-translation: "The course follows the rules that it teaches. It does not use a variable as a counter. The phase is the state, as in the programs that you will read. A review at the end decides whether the course stops. If the review fails, the second pass starts again at B."

Word counts of the original: 7, 6, 11, 10, 12. The longest is 12. The run of short sentences breaks the thread between "no counter" and "the phase is the state". The second sentence says what the course does not do. The third gives the reason. The reader must connect them.

Previous context: the heading "El semestre como algoritmo" and nothing before it in that section. Next context: the diagram, then "La B es recursiva. En la primera pasada lees programas de otras personas." So the paragraph must keep the words "fase", "estado", "revisión" and "segunda pasada", because the diagram and the next paragraph use them.

### Variant 3B: join sentences 2 and 3 with a colon

> El curso sigue las reglas que enseña. No usa una variable como contador: la fase es el estado, como en los programas que leerás. Una revisión al final decide si el curso se detiene. Si la revisión falla, la segunda pasada vuelve a empezar en B.

Back-translation: "The course follows the rules that it teaches. It does not use a variable as a counter: the phase is the state, as in the programs that you will read. A review at the end decides whether the course stops. If the review fails, the second pass starts again at B."

Word counts: 7, 17, 10, 12. All are below 29. The longest is 17.

Reason: the colon shows that the state replaces the counter. It adds no new claim and no new word of cause. It keeps the sequence, the conditions and the facts. The last short sentence stays short. It carries the loop-back instruction. The tier limit holds.

Not chosen: joining sentences 4 and 5 as "Una revisión al final decide si el curso se detiene; si falla, la segunda pasada vuelve a empezar en B." (20 words). The relation is clear, but the last sentence is an instruction that the diagram repeats. Keep it short. The owner can ask for this join in step 03 instead.

Question for R1: read the five sentences and then the draft. Which version reads as one train of thought? Does the colon make the link between "contador" and "estado" clearer, or does it feel stiff?

## Technical read

This section is the technical read the step requires. I read the English source (the `msgid` of each PO entry), the code and the glossary.

1. **Definition allows synchronous and asynchronous calls.** Variants 1B, 1C, 1D and 2A use "cuando corresponda". The word "después" is absent. 1C adds "enseguida o más tarde". Evidence: the PCRE2 callout is a call on the same call stack (`timecards.c`, `dispatch`). `setImmediate` in `timecards.mjs` runs its function in a later turn.
2. **With or without an event.** The definition names no event. The PCRE2 callout and the tar checkpoint action have no event name. The `EventEmitter` listeners have one.
3. **Frequency is left to the caller.** "Cuántas veces" in 1B to 1D. Evidence: `setImmediate` calls once. `setInterval` (the pulse), the PCRE2 callouts and the tar checkpoints call many times.
4. **The current text has a defect.** Concept paragraph 1 and the glossary `def` field disagree. The glossary says "puede correr de inmediato o más tarde". The concept says "después". The English source says "later". This is a source issue in English too. Log it in `translation/source-issues.md` only if the owner wants (AGENTS.md: do not open an upstream issue). The Spanish edition may use a timing-neutral wording, as step 15 of the follow-up plan did for the README.
5. **Limit of "función".** The tar action is a shell command and the Tcl case is a command registered as a SQL function. "Función" is a simplification for them. See sample 1.
6. **Events README.** The test sentence of the step is imprecise (sample 2b). Variant 2B matches the code: the program registers with the emitter, and `emit` calls the listeners.
7. **Glossary and lint.** The glossary bans the bare word "callback" and "llamada de vuelta". English-first (1D, 2A-C) needs a glossary change and a lint change in the same commit (plan risk 2). The memory aid uses the verb phrase "llamar de vuelta". Confirm with the owner that this does not trip the ban.
8. **Nothing else changed.** No PO, glossary or book source was edited.

## Recommendation

Use Spanish-first **retrollamada** (*callback*) with the new short definition (1B) in all code-facing prose. Reasons:

- It keeps D3 and the approved glossary. The owner has not decided to change them.
- The new definition fixes a real defect (the word "después") with the smallest edit.
- The reader meets "callback" once at first use in each chapter. That is enough to search the documentation. The edition keeps one term for one thing.
- Add the aid (1C) only in the concept passage, at its first use, and only with "enseguida o más tarde".

If R1 says that English-first is easier to match with the code and the errors, the owner can apply it only in code-facing prose with a written rule (for example: the English word first where the sentence names an API such as `emit`). That needs the glossary, house style and lint change in one commit.

## Questions for the short reread with R1

1. Samples 1B, 1C and 1D: which is easiest to follow? Which term do you search for?
2. Can you tell who calls the function, and when, in 1B, 1C and 2B?
3. Does "llamar de vuelta" help, or does it suggest "always later"?
4. Sample 2B: are the roles of registering, emitting and calling clear?
5. Sample 3: does the draft read as one thought? Is the colon natural?

pilot-ready: yes
