# Review decisions: OpenAI batch run of 2026-11-24

Source: the output file of one OpenAI batch (56 requests, all status 200, model `gpt-6.1-terra`).
The replies are in `review/inbox/openai-<packet>-<lens>-2026-11-24.md`. The ingest report is `review/report-2026-11-24.md` (local only, not tracked: it quotes code that the secret guard flags).

## Quality of the run

- 17 of 56 replies were empty. Hidden reasoning used the whole 6000-token output limit. They were sent again by hand with 32000 output tokens and low reasoning effort. The batch tool of plan `v4-es-1b` should do the same: set `max_completion_tokens` high, set `reasoning_effort` low, and count an empty or cut reply as a failed request.
- The replies name the wrong model in the header (`OpenAI o3`, `ChatGPT`). The API reports `gpt-6.1-terra`. The request should tell the model the exact name to write.
- About 300 findings were dropped because the quoted text was not an exact piece of one unit. The request should say how to quote (one contiguous piece of one line, copied exactly).
- Canary recall is 0 % for most replies. The ingest tool rates this juror as unreliable (weight 0.25). Treat every finding as a lead, not as a fact.
- Not triaged here: 37 minor findings and 1 suggestion. They stay in `review/findings-2026-11-24.jsonl`.

## Dispositions of the 6 critical and 22 major findings

Each one was checked against the Spanish file and the English source (pin in `translation/source.json`).

| Finding | Disposition | Reason |
| --- | --- | --- |
| F001 | accepted, fixed | The Spanish dropped "first" from "a sandbox run first". Now "ejecución previa en el entorno aislado". |
| F006 | accepted, fixed | The Spanish added "que limita el acceso al sistema anfitrión". The English has no such claim (rule B3). Removed. |
| F010 | accepted, fixed | The English says the program "may recurse without stopping". Now "puede recurrir sin detenerse". |
| F012 | accepted, fixed | "después de que se rastrea cada entidad" could mean one save for each entity. Now "después de que todas las entidades estén rastreadas". |
| F014 | accepted, fixed | The Spanish made four alternatives into kinds of list. Now "un sujeto, un andamio, una cinta o una lista `cats:`". |
| F019 | accepted, fixed | "línea actual de entrada de datos" narrowed the line to data. Now "línea de entrada actual". |
| F023, F024 | accepted, fixed | The Spanish added a definition of "weird machine" and tied the example to one concept only. Now both concepts take the example, as in the English. |
| F007, F011 | rejected | False positive. The Spanish has the full sentence (the juror matched the wrong line). |
| F008 | rejected, logged SI-039 | The Spanish is faithful. The English wording is ambiguous. |
| F002, F003, F004, F005 | source issue SI-038, SI-037 | The Spanish is faithful. The English labels need limits. |
| F009, F016, F017 | source issue SI-028 | The Spanish is faithful. `RT` is a variable, not a regex. |
| F013 | source issue SI-029 | The Spanish is faithful. |
| F015 | source issue SI-030 | The comment is the same in the English. |
| F018 | source issue SI-031 | The Spanish is faithful. |
| F020 | source issue SI-032 | The Spanish is faithful. |
| F021 | duplicate of SI-021 | Already logged. |
| F022 | source issue SI-033 | "card 19" means a 19-hour card. |
| F025 | rejected | The Spanish is faithful to the English definition. |
| F026 | source issue SI-035 | The English claim needs the word "unbounded". |
| F027 | source issue SI-034 | The count is 16, the list has 15 names. Check if APL stands for two entries. |
| F028 | source issue SI-036 | The test does not prove the claim. |

Rule used: the Spanish translates what the English says. An English defect is logged in `translation/source-issues.md` and is not fixed in the Spanish.
The source-issue rows SI-028 to SI-039 come from a weak juror and are not verified by a second reader. Their status is `open`.

## Changes

The fixes are in the PO files and in the generated Spanish Markdown. Two of the files (`lessons/lenguajes/csharp-linq-xaml.md` and `lessons/lenguajes/forth.md`) hold generated diagram blocks that `apply.py` would reset to English. Their Markdown has the same one-line change, made by hand.

## Resubmission of the 17 empty requests

The 17 requests were sent again by hand (32000 output tokens, low reasoning effort). All 17 replies have text.
The ingest tool dropped none of the new findings, and canary recall is 70 % to 100 %. The first run had 0 % for most replies.
The same model with these settings is a reliable juror. The new total is 79 findings: 9 critical, 24 major, 45 minor, 1 suggestion.

Findings that are new from the resubmission (critical and major):

| Finding | Disposition | Reason |
| --- | --- | --- |
| F001 (regex.md, "un grep, un entorno aislado") | stale | The packet holds an older Spanish text. The current file says "un grep, no un entorno aislado". |
| F002 (apl study guide, `Alive` condition) | stale | The packet P-critical-05 holds an older text. The current file says "mientras el total no pase de 40". |
| F003 (effects-errors study guide, scratch files) | stale | The current file has the sentence about half-written scratch files and the data folder. |
| F015 (comparative-machine-design) | duplicate of F014 | Already fixed. |
| F017 (tar-gnu README, "SQLite se encarga de cómo viaja el dato") | rejected | Approved humor wording, entry H044 of `translation/humor-register.jsonl`. |

The packets in `review/packets/` are older than the current text. Check every finding against the current file before you fix anything.
