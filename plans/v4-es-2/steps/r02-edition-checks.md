---
id: r02-edition-checks
status: done
depends_on: [r01-rules]
touches:
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - translation/category-english-allow.txt
  - plans/v4-es-2/records/r02-baseline.md
  - memory/glossary-and-style-lints.md
  - memory/AGENTS.md
  - scripts/verify_fast.sh
  - plans/v4-es-2/steps/r02-edition-checks.md
lane: none
gate: python3 -I tools/test_edition_checks.py && python3 -I tools/edition_checks.py --list | grep -c '^E' | grep -qx 14 && test -s plans/v4-es-2/records/r02-baseline.md && python3 scripts/build_indexes.py --check && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "2026-11-30: gate passes (tools/test_edition_checks.py OK; --list gives 14 checks; baseline in plans/v4-es-2/records/r02-baseline.md; build_indexes --check, verify --fast, secret_guard --tracked and git diff --check pass)."
---
# Add tools/edition_checks.py: deterministic checks for the systemic findings

Finding F20: the gates did not catch F01, F02, F04 or F08. This step adds checks that fail today. The content steps make them pass.

## Change

- `tools/edition_checks.py` (new, standard library plus PyYAML, run as `python3 -I tools/edition_checks.py`). Options: `--list` (print one line for each check: id and title), `--only E01,E05` (run only those), no option (run all). Exit 0 only when every selected check passes. Each failure prints `ID path:line message`.
- The Spanish corpus for the checks: `README.md`, `RETO.md`, `CONTRIBUTING.md`, `SANDBOX-SETUP.md`, `docs/*.md`, `src/*/README.md`, and under `lessons/`: `*.md`, `informatica/`, `lenguajes/`, `guias-de-estudio/`, `cs-source/`, `plan-de-estudios/`. Find renamed paths through `translation/path-map.yaml`, never by a literal Spanish path. "Prose" means text outside fenced code and outside inline code spans.
- The 14 checks:

  | ID | Fails when |
  | --- | --- |
  | E01 | A Spanish file contains a string of the English locale `lessons/book/locale/en.yaml` blocks that generate headings and lead-ins (for example "How each program runs", "Each picture below", "Program flow of"). |
  | E02 | A local link in `README.md` or `lessons/README.md` has no target file, or its target is an English artifact name (`curriculum.pdf`, `curriculum.epub`, `learn-programming-the-weird-way*`). |
  | E03 | Git tracks a root file named `learn-programming-the-weird-way*.pdf`, `*.epub`, `curriculum.pdf` or `curriculum.epub`. |
  | E04 | A bold step name in the five-step table of the introduction is not the text of a `###` heading in at least 10 files of `lessons/lenguajes/`, or the introduction names a "Cómo ... cada programa" heading that differs from `program_flow_heading` of `es.yaml`. |
  | E05 | In `lessons/lenguajes/*.md`, a recurring `##` heading has more than one form. Families: the Quirks heading, the "behind this page" heading, the "each program" heading. |
  | E06 | A banned form of `translation/edition-terms.yaml` occurs in its scope. |
  | E07 | The subtitle of decision D7 is missing from `lessons/preliminares.md`, `lessons/book/metadata.yaml`, `README.md` or `lessons/README.md`, or any of them says "Funciones del lenguaje" or "Funciones de los lenguajes". |
  | E08 | One of the three `preliminares.md` files does not contain "Learn Programming the Weird Way!", or the book title page lacks `¡` and `!`. |
  | E09 | An English category word (`Meetings`, `Coding`, `Debugging`, `Learning`) occurs in prose, or in a fenced block of a lesson, a guide, the exercises or the answer key, on a line that `translation/category-english-allow.txt` does not allow. The allow file lists `path:line-text` for the literal output of the 10 frozen families. Start it empty. |
  | E10 | A Mermaid edge label is one of `yes`, `Yes`, `sí`, `no`, `true`, `false`. Allowed: `Sí`, `No`, and a label that is a literal value of the code and is listed in a small allow list in the tool with a reason. |
  | E11 | A link to `en.wikipedia.org` or to `developer.mozilla.org/en-US` is not followed on its line by "en inglés". (This fails everywhere until step c14.) |
  | E12 | Prose has a number with an English thousands comma (`[0-9]{1,3},[0-9]{3}`). |
  | E13 | A comment line inside a fenced code block of `lessons/*.md`, `lessons/lenguajes/*.md` or `lessons/cs-source/**` has 3 or more of the English words `the and of to is are that with from this`, and the block is not marked as program output (a block whose info string is `text` or empty) and the line is not in an allow list. |
  | E14 | A local Markdown link in the corpus has no target file. |

- `tools/test_edition_checks.py`: one passing fixture and one failing fixture for each check, under `tools/fixtures/edition/`.
- `plans/v4-es-2/records/r02-baseline.md`: the count of failures of each check today (`python3 -I tools/edition_checks.py` output, summarized). Expect many failures. That is correct.
- `scripts/verify_fast.sh`: do not change it in this step. Step `c21` adds the new tool to it when all checks pass.
- `memory/glossary-and-style-lints.md`: add the list of check ids and the command. Run `python3 scripts/build_indexes.py`.

## Done when

- The tool has 14 checks, each with two fixtures, and the baseline is recorded.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
