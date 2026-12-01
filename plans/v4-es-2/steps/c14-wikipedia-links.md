---
id: c14-wikipedia-links
status: done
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
evidence: "Gate (map non-empty, test_wikipedia_map 27 tests, edition_checks --only E11, verify --fast 26 checks, secret_guard --tracked, git diff --check) passed 2026-12-01."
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

None. The record is in `plans/v4-es-2/records/c14-wikipedia-links.md`.
