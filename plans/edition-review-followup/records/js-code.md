# JavaScript Events: comments and identifier boundary

Step: 02-js-code. Module: `src/javascript-events/timecards.mjs`.

## Comment changes

Four explanatory spans were still English. They are now Spanish. The PO entries are `L19`, `L53`, `L78` and `L79` in `translation/po/code/src/javascript-events/timecards.mjs.po`. The change went through `tools/loc_apply.py`. No line was added or removed.

| Line | Span | Result |
| --- | --- | --- |
| 19 | "Any listener that throws" in the diagram | Translated. The ASCII arrow and the event name `failed` stay. |
| 53 | Park-Miller replay comment | Translated. The token `SEED=42` and the name Park-Miller stay. |
| 78 | Block comment in `attempt` | Translated. |
| 79 | Comment on `later` | Translated. |

## Identifier classes

| Class | Example | Disposition | Reason |
| --- | --- | --- | --- |
| Export | `program`, `realWorld`, `isoWeek`, `CATEGORIES` | Retained | Public API used by the lab (`check.mjs`) and the guides. P-03. |
| Node API and member | `EventEmitter`, `emit`, `setImmediate`, `removeAllListeners` | Retained | Standard names. P-02. |
| Protocol event string | `card-created`, `card-saved`, `failed` | Retained | Event values are data. They appear in tests, prose and diagrams. P-03. |
| SQL and schema | `demo_timecards`, `running_total` | Retained | The lab and the SQLite checks read these names. P-03. |
| Private helper | `later` | Retained, no rename | See below. |
| Other private names | `on`, `attempt`, `s` | Retained | Short names. A rename gives no teaching gain. |

## Trace of `later`

`later` is private. `program` does not export it. The search found these occurrences outside the module:

- `src/javascript-events/check-static.mjs` (comment, and regexes `later\('generate'\)` that count the calls).
- `src/javascript-events/check.sh` (a mutant that replaces `later('generate');` by text match).
- `lessons/exercises.md` (exercise B22, two lines).
- `lessons/guias-de-estudio/conceptos/eventos-retrollamadas-y-control-reactivo.md` and `lessons/guias-de-estudio/lenguajes/javascript.md` (code spans and answer keys).

The static scan and the mutant in `check.sh` match the name as text. A rename needs a migration of locked code, the scan, the mutant, the exercises and the guides. The step forbids this: a pilot must have no external occurrences to migrate. Decision: no pilot rename. The name stays `later`. No `identifier-map.jsonl` record was added.

## Run evidence

Commands run in this worktree. All of them ran in this session.

| Command | Result |
| --- | --- |
| `python3 -I tools/loc_apply.py src/javascript-events/timecards.mjs --write` | Wrote the file. |
| `python3 -I tools/lock_code.py --write-localized` | `translation/localized-code.sha256` refreshed (109 files). |
| `python3 -I tools/inventory.py` | OK. |
| `python3 -I tools/part2_inv.py --check` | 0 records, 0 findings. |
| `python3 -I tools/lock_code.py --verify` | OK, 229 frozen files match. |
| `bash sandbox/run.sh src/javascript-events` | PASS. Node v24.22.3 in the sandbox (host Node v24.15.0). Event lab: 14 tests pass. The seven behavior mutants and nine static mutants fail as expected. |
| `python3 -I tools/oracle.py --entry src/javascript-events --english <english clone>` | Verdict PASS, 0 findings. |

The code inventory and `line-anchors.jsonl` needed no change: the edit keeps the line count and the code part of each line.
