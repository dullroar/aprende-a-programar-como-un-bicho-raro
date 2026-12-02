# Events entry: prose and transcript record (step 07)

Date: 2026-12-02. Docker ran from an operator-launched session.

## Reproduction command

Run from the repository root. The run uses no host `node`.

```bash
mkdir -p "$TMPDIR/stage" && cp -r src/javascript-events/. "$TMPDIR/stage/"
docker build --network none -t cc-entry-javascript-events:local "$TMPDIR/stage"
docker run --rm --network none --read-only --cap-drop ALL \
  --security-opt no-new-privileges --user 65534:65534 \
  --pids-limit 256 --memory 2g --memory-swap 2g --cpus 2 \
  --tmpfs /tmp:rw,exec,nosuid,size=256m \
  --tmpfs /work:rw,exec,nosuid,size=512m,uid=65534,gid=65534 \
  -e SEED=42 -e NOW=2026-11-18 \
  -e CC_RUN='node /app/timecards.mjs 2>/dev/null' \
  cc-entry-javascript-events:local < /dev/null
```

The flags are those of `sandbox/container/run-image.sh`. That script forwards no host variables, so `SEED` and `NOW` are set with `-e`. The harness prints `=== RUN` and `=== EXIT` lines and an INSPECT section. The file `events.stdout` keeps only the lines from `# DEMO ONLY run 1` to `Saved locally for the modernization exercise.` (stdout of the program, stderr dropped).

## Inputs

- `SEED=42`.
- `NOW=2026-11-18`, read by the program as 12:00 UTC. This is ISO week 47 of 2026 (`2026-W47` in the output).
- Empty data directory: the container `/work` is an empty tmpfs, so `XDG_DATA_HOME` starts empty.
- No terminal: no `-t`, and stdin is `/dev/null`.
- Module: the Spanish `src/javascript-events/timecards.mjs` of this worktree.

## Tool versions

- Docker 29.10.0.
- Node in the sandbox image (`cc-rt-node:local`): v24.22.3.
- Python of the gate: 3.12 (repository `.venv`); gate checks run on the host.

## Result of the comparison

The README transcript matched the real run byte for byte before any prose change. No correction of the example was needed. The tabs, blank line and English status lines (`DEMO ONLY`, `committed`, `Total simulated hours`, `Saved locally`) are as the program prints them. Category names are localized by the program (`Reuniones`, `Programación`, `Depuración`).

## Before and after

Paragraph after `program(realWorld()).emit('start')`.

Before:

> El oyente de eventos `start` abre la base de datos. El oyente de eventos `generate` crea una tarjeta. [...] El programa es el conjunto de oyentes de eventos y el bucle es la forma en que los eventos se encadenan.

After:

> El oyente `start` abre la base de datos. El oyente `generate` crea una tarjeta. [...] El programa es el conjunto de oyentes y el bucle es la forma en que los eventos se encadenan.

Back-translation of both: "The `start` listener opens the database. The `generate` listener makes a card. [...] The program is the set of listeners and the loop is the way the events chain." The English source says "listener" each time. The full term *oyente de eventos* with its gloss (*listener*) stays in the sentence before.

The same shortening applies to the "Qué muestra" paragraph: "el oyente se ejecuta *dentro* de ella", "solo regresa cuando el oyente termina", "cualquier oyente emite `failed`", "elimina todos los oyentes". The distinction stays: `emit` is a synchronous call, and `setImmediate` asks for a later event-loop turn.

An edition block (`events-transcript-note`, in `translation/edition-blocks.yaml`) puts a short Spanish note before the transcript. It says that categories are localized and that the English status lines are real program output.

## English names that remain

- `emit`, `setImmediate`, `EventEmitter`, `start`, `generate`, `card-created`, `card-saved`, `total-updated`, `finished`, `failed`, `error`: identifiers and event names in the program. A rename would change the locked code.
- Status lines of the program (`DEMO ONLY`, `committed`, `Total simulated hours`, `Saved locally`): program stdout, never translated.
- *listener* and *callback*: kept only as first-use glosses in parentheses.

## Findings for the instructor packet

- README: *retrollamada* with its *callback* gloss first appears in the section on exceptions ("Cuando un oyente de eventos lanza una excepción"), and again with the gloss in the "Cuándo usarlo" list. The word is used before that point only in front matter tags. No change was made.
- Chapter `lessons/informatica/10-eventos-retrollamadas-y-flujo-de-control-reactivo.md`: gloss of *callback* is present at first use in the body text and in the definition. Many sentences still repeat "oyente de eventos" in full (lines 32, 35, 79, 82, 89, 91, 93, 117, 204). Same repetition problem as in the README. Not changed in this step (the PO of the chapter is outside `touches`).
- Lesson `lessons/lenguajes/javascript.md`: line 209 is in a generated block (`program-flow`) that copies the README diagram section. It had the old long "Qué muestra" paragraph. It was synced with `BOOK_LANG=es python3 lessons/book/build.py --generate`, which changed only that one line. The lesson PO has no segment for the block. The term *oyente de eventos* has its *listener* gloss at first use (line 3, the entries list), so line 117 got no new gloss.
- Guide `lessons/guias-de-estudio/lenguajes/javascript.md`: has no copy of the changed README paragraphs (only the diagram, which did not change). Lines 229 and 240-241 repeat "oyente de eventos" in full and could use "oyente". *callback* gloss is present at line 227. No change made.
