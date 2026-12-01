# Record: c19-openers

A voice pass on the first three paragraphs of 36 files. I read each Spanish opening, then the English. I fixed only calques, joinable short sentences, flat humor and register words. The text came from the PO files, applied with `tools/apply.py`. No heading changed, so no anchor changed.

Register check: a search for "ordenador", "vale" (as a Spain word), "fichero" and "en local" in the 36 files found no Spain word. "Vale" appears only as the verb "valer" (for example "vale de 10 a 19 horas").

| File | Sentences changed | Before and after |
| --- | --- | --- |
| `lessons/introduccion.md` | 2 | "Las entradas no coinciden en *cómo* sucede." becomes "En lo que las entradas no se ponen de acuerdo es en el *cómo*." Also "Has leído los tutoriales. Esto es lo que viene después." becomes "Has leído los tutoriales: esto es lo que viene después." |
| `lessons/objetivos.md` | 0 | no change |
| `lessons/cs-source/chapters/01-reading-an-adversarial-program.md` | 0 | no change |
| `lessons/cs-source/chapters/02-what-counts-as-a-machine.md` | 0 | no change |
| `lessons/cs-source/chapters/03-control-flow-and-continuations.md` | 0 | no change |
| `lessons/cs-source/chapters/04-evaluation-and-demand.md` | 0 | no change |
| `lessons/cs-source/chapters/05-formal-languages-as-computational-substrates.md` | 0 | no change |
| `lessons/cs-source/chapters/06-state-beyond-variables.md` | 0 | no change |
| `lessons/cs-source/chapters/07-effects-errors-and-commitment.md` | 0 | no change |
| `lessons/cs-source/chapters/08-abstraction-leaks-and-implementation-dependence.md` | 0 | no change |
| `lessons/cs-source/chapters/09-comparative-case-studies.md` | 1 | "Cada sección pregunta qué cumple un **papel** en particular, desde lo que se repite." becomes "Cada sección parte de lo que se repite y pregunta qué desempeña un **papel** en particular." (The old order made "desde lo que se repite" hang loose.) |
| `lessons/cs-source/chapters/10-events-callbacks-and-reactive-control-flow.md` | 0 | no change |
| `lessons/lenguajes/README.md` | 1 | "con enlaces al repositorio y luego sus rarezas" becomes "enlaza al repositorio y después recorre sus peculiaridades" (a list of three verbs in place of a loose "con ... y luego"; "peculiaridades" is the glossary word of the quirks heading, and check I7 bans "rarezas"). |
| `lessons/lenguajes/apl.md` | 0 | no change |
| `lessons/lenguajes/awk.md` | 0 | no change |
| `lessons/lenguajes/cobol.md` | 0 | no change |
| `lessons/lenguajes/csharp-linq-xaml.md` | 0 | no change |
| `lessons/lenguajes/editores.md` | 1 | "Todo lo que hace a un archivo, lo hace a un **búfer**" becomes "Todo lo que hace con un archivo lo hace sobre un **búfer**" (the prepositions follow Spanish use). |
| `lessons/lenguajes/find.md` | 1 | "Se detiene antes de terminar, como `&&` y `||`." becomes "Se evalúa ... de izquierda a derecha y en cortocircuito, como `&&` y `||`." The term "cortocircuito" is the one that chapter 4 uses. |
| `lessons/lenguajes/forth.md` | 0 | no change |
| `lessons/lenguajes/haskell.md` | 0 | no change |
| `lessons/lenguajes/javascript.md` | 0 | no change |
| `lessons/lenguajes/lisp.md` | 0 | no change |
| `lessons/lenguajes/m4.md` | 0 | no change |
| `lessons/lenguajes/make-cmake.md` | 0 | no change |
| `lessons/lenguajes/regex.md` | 0 | no change |
| `lessons/lenguajes/tar.md` | 0 | no change |
| `lessons/lenguajes/tcl.md` | 0 | no change |
| `lessons/patrones.md` | 0 | no change |
| `lessons/problemas-superados.md` | 0 | no change |
| `lessons/problemas-bloqueantes.md` | 0 | no change |
| `lessons/exercises.md` | 0 | no change |
| `lessons/guias-de-estudio/README.md` | 0 | no change |
| `docs/plan-de-estudios.md` | 0 | no change |
| `RETO.md` | 1 | "Con el sabor particular de mal juicio de tu lenguaje:" becomes "Con el toque de mal criterio propio de tu lenguaje:" (a calque of "flavor of poor judgment"). |
| `README.md` ("Por qué existe", "Psst") | 0 | no change |

## Totals

7 sentences changed in 6 files (`lessons/introduccion.md` has 2). No file has more than 6 changed sentences. 30 files have no change: the Spanish already reads as Spanish. I compared each changed sentence with its English msgid. No fact, number, condition, warning, identifier or link changed. No glossary term changed.

## Notes for the owner

- The title of `lessons/problemas-bloqueantes.md` is "Problemas de bloqueo". The text elsewhere calls the page "problemas bloqueantes". This is a heading, not an opening paragraph, so this step did not change it. A later step may decide the one form.
- No row was added to the humor register. No playful line needed a rewrite, and none was in doubt.

## Tool changes

None.
