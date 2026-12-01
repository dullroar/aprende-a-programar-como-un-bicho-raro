---
id: c14-wikipedia-links
status: pending
depends_on: [c13-labels-and-vocabulary]
touches:
  - lessons/cs-source/**
  - lessons/informatica/**
  - lessons/lenguajes/**
  - lessons/*.md
  - docs/**
  - lessons/book/link-hosts.txt
  - translation/wikipedia-es-map.yaml
  - tools/wikipedia_map.py
  - tools/test_wikipedia_map.py
  - translation/po/**
  - translation/anchors.json
  - translation/exception-register.jsonl
  - translation/decisions.md
  - plans/v4-es-2/steps/c14-wikipedia-links.md
  - translation/edition-blocks.yaml
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
  - lessons/**
  - src/*/README.md
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - plans/v4-es-2/records/**
  - memory/**
lane: none
gate: test -s translation/wikipedia-es-map.yaml && python3 -I tools/test_wikipedia_map.py && python3 -I tools/edition_checks.py --only E11 && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: ""
---
# Spanish link targets where a Spanish page exists; a mark where none exists

Finding F12. Decision D5. If `d05-es-wikipedia` is `no`, do only the last bullet (the mark) and skip the rest.

## Change

- `tools/wikipedia_map.py` (new): `--build` reads every `https://en.wikipedia.org/wiki/<Title>` link of the Spanish corpus and asks the public MediaWiki API for the Spanish language link (`action=query&prop=langlinks&lllang=es`). It writes `translation/wikipedia-es-map.yaml`: for each English URL, `es: <url>` or `es: none`, and `checked: <date>`. Send no personal data and use a generic user agent. `--apply` rewrites the links from the map. `--check` fails when a link of the corpus is not in the map.
- Network access can be denied in an agent session. If `--build` cannot reach the API, set the step `blocked` and ask the operator to run `python3 tools/wikipedia_map.py --build` once. The map is a tracked file, so the rest of the step is deterministic.
- Review the map before you apply it. A Spanish article can be a stub or about a different sense. For each `es:` URL, the title must be the same concept as the link text. Set `es: none` with a reason when it is not.
- Apply: a link with a Spanish article points to it and its label says "(Wikipedia)". A link without one keeps the English URL and its label says "(Wikipedia, en inglés)".
- MDN: the 14 links to `developer.mozilla.org/en-US/` point to `/es/` when that page exists (check each one), else they stay and get "(MDN, en inglés)". RFC, Node.js, OWASP and GNU pages have no Spanish version: add "en inglés" to their labels.
- `lessons/book/link-hosts.txt`: add `es.wikipedia.org`.
- A link in a concept source is inside a PO entry. Follow the workflow of `plans/v4-es-2/plan.md`. Then regenerate `lessons/informatica/`.

## Done when

- Check E11 passes: every link to an English page says so.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Notes from the plan manager (2026-11-30)

- The gate of this step was changed. A check of `tools/edition_checks.py` that covers the whole repository can pass only after the last step that owns it. The gate now names only the checks that can pass when this step ends.
- Still run `python3 -I tools/edition_checks.py --only <the checks in the step text>` while you work, and clear every failure that is in the files of this step. Failures in files of later steps stay.

## Notes from the plan manager (2026-12-01)

- A session with network access built the map (`translation/wikipedia-es-map.yaml`), wrote `tools/wikipedia_map.py` and applied it to every file that was in `touches` then. No network is needed any more. Do not build the map again.
- `touches` now has `lessons/**`, `src/*/README.md` and the records folder. Finish the step: follow "To finish" in the Resume notes (the two commands with their flags). Regenerate the 17 study-guide files. Reword segment `s-f942b38a6bcd-0111` of `translation/po/lessons/study-guides/languages/apl.md.po`: "qué efecto tiene eso en el" becomes "cómo afecta eso al" (check I12). Add "en inglés" to the links of `src/apl/README.md`, `src/apl-weird/README.md`, `src/javascript-events/README.md` and `lessons/book/editorial-audit.md` through their PO files, if they have one.
- Move the record from the Resume notes to `plans/v4-es-2/records/c14-wikipedia-links.md`.
- Run `python3 -I tools/verify.py --fast --files` on some study-guide files after the regeneration, for example `lessons/guias-de-estudio/lenguajes/tar.md`.
- If `verify.py --fast` needs the Mermaid CLI and it is missing in this worktree, write that in the notes and continue with the other checks.

## Resume notes

### 2026-12-01 (second attempt, with network)

Status of the work: the tool, the map, the Spanish links and the "en inglés" marks are done for every file in `touches`. One part is not done, because it needs files outside `touches`.

Done (commits on this branch):

- `tools/wikipedia_map.py` with `--build`, `--review`, `--apply`, `--check`. `tools/test_wikipedia_map.py` has 27 tests. None needs the network.
- `translation/wikipedia-es-map.yaml`: 193 English Wikipedia URLs and 14 English MDN URLs. Wikipedia: 141 have a Spanish page, 52 have none. MDN: 11 have a Spanish page, 3 have none (`Glossary/Idempotent`, `JavaScript/Event_loop`, `Reference/Global_Objects/Iterator`). Every URL has `es` and `checked`. Every `none` has a `reason`.
- `lessons/book/link-hosts.txt` lists `es.wikipedia.org` (and `translation/tooling-allowlist.txt` lists the file, check I13).
- Concepts, chapters, `docs/plan-de-estudios.md` and the language pages: Spanish URL where one exists. Label says "(Wikipedia, en inglés)", "(MDN, en inglés)", "(documentación de Node.js, en inglés)", "(OWASP, en inglés)" or "(en inglés)" where none exists. `lessons/informatica/` is regenerated.

Review of the map (quality rule):

- A Spanish article counts only if the language link exists. The tool never guesses a title.
- The first sentence (API extract) of all 146 mapped Spanish articles was read. No page was a disambiguation page or a redirect to a section.
- Kept English by decision of the review (`keep_none: true` in the map, `--build` never rebuilds them): `Hyrum's_law` (the language link goes to the general article "API"), `Pickle_(Python)` (goes to the general "Serialización"), `Tail_call` (goes to a section of "Recursión"), `Integrity_constraint` (goes to the wider "Integridad de datos"), `Thunk` (the Spanish article is about a call into code of another platform, not delayed computation).
- Rejected by the tool: `Tcl` (the Spanish page "TCL" is a disambiguation page).
- 25 sample pairs read in detail, all the same concept as the English page: ACID, Backtracking (Vuelta atrás), Callback (Retrollamada), Call stack (Pila de llamadas), Closure (Clausura), Coroutine (Corrutina), Database transaction (Transacción), Declarative programming, Event-driven programming, Exception handling (Manejo de excepciones), Formal language, Halting problem (Problema de la parada), Homoiconicity, Idempotence, Lazy evaluation (Evaluación perezosa), Monad (Mónada), Principle of least privilege, Race condition, Referential transparency, Return-oriented programming, Rice's theorem, Short-circuit evaluation, Stack machine (Máquina de pila), Turing machine, Undefined behavior. Notes: "Control flow" maps to "Estructuras de control" and "Stack buffer overflow" to "Desbordamiento de pila" (the Spanish text is weaker, the concept is the same); "Invariant (computer science)" maps to the general "Invariante".

Tool changes (rule 13) and why:

- `tools/apply.py`: `apply_text` runs `wikipedia_map.rewrite_urls` after the other passes, for a PO that is not an identity PO. Reason: the URL of a link is a masked `DEST` placeholder, so it cannot be written in a `msgstr` (check I2).
- `tools/invariants.py`: `check_files` applies the same pass to the English text before it compares link destinations (I4) and protected tokens (I2). Reason: the Spanish file now has a Spanish URL where the English has an English URL.
- `translation/tooling-allowlist.txt`: `lessons/book/link-hosts.txt` (check I13). The file changes by the owner decision D5.
- No check was relaxed or disabled.

NOT done, needs a change of `touches` (the manager decides):

- The study guides `lessons/guias-de-estudio/**` (17 files, 63 links) are not in `touches`. They hold the 63 links that make `edition_checks.py --only E11` fail now. Their PO files are in `translation/po/lessons/study-guides/` (in `touches`), but the working files are not. Because `apply.py` now rewrites the URLs, those 17 guide files are no longer equal to their PO applied (check I16, I4, I2) until they are regenerated.
- To finish: add `lessons/guias-de-estudio/**` to `touches` and run, from the worktree root with the project virtualenv first on PATH:
  `python3 tools/wikipedia_map.py --apply --write --exclude src/ --exclude lessons/book`
  `env BOOK_LANG=es python3 lessons/book/build.py --generate`
  Then reword one sentence: in `translation/po/lessons/study-guides/languages/apl.md.po`, segment `s-f942b38a6bcd-0111`, change "y qué efecto tiene eso en el costo del trabajo que no se usa." to "y cómo afecta eso al costo del trabajo que no se usa." (the added "en inglés" made the sentence 30 words, limit 29, check I12). Run `python3 tools/wikipedia_map.py --apply --write --exclude src/ --exclude lessons/book` again after the edit. Then `python3 -I tools/verify.py --fast` and the gate.
- Files outside `touches` that also hold a link to an English-only page without "en inglés" (not required by E11): the three READMEs `src/apl/README.md`, `src/apl-weird/README.md`, `src/javascript-events/README.md` (GNU and Node.js links) and `lessons/book/editorial-audit.md` (one Node.js link). Left unchanged.
- `verify.py --fast` needs the Mermaid CLI for pages with diagrams. In a linked worktree, link `lessons/book/diagrams/node_modules` to the one of the main checkout (add it to `.git/info/exclude`, never commit it).
