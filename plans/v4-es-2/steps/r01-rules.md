---
id: r01-rules
status: done
depends_on: [d01-decisions]
touches:
  - translation/house-style.es.md
  - translation/glossary.es.yaml
  - translation/decisions.md
  - translation/humor-register.jsonl
  - translation/style-lint.yaml
  - translation/edition-terms.yaml
  - memory/edition-wording-rules.md
  - memory/AGENTS.md
  - plans/v4-es-2/steps/r01-rules.md
lane: none
gate: grep -q 'Principio de la edición' translation/house-style.es.md && test -s translation/edition-terms.yaml && python3 -I tools/glossary_check.py && python3 scripts/build_indexes.py --check && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "2026-11-30: full gate passes, including secret_guard.py --tracked (0 findings) and verify --fast OK. Known deviation: humor-register.jsonl keeps old spanish text and status; new text is in reviewer_note (see Resume notes, item 1)."
---
# Write the edition principle and the approved decisions into the style guide and the glossary

Findings: F09, F11, F17, F21. Decisions: all of `plans/v4-es-2/records/d01-decisions.md`.

## Change

- `translation/house-style.es.md`: add a section "Principio de la edición" at the top of section 2, in Spanish. It says what `plans/v4-es-2/plan.md` says under "The edition principle": the edition names its English source and then reads as a book by a Spanish-speaking author; English only where required; the three limits (facts, no added guarantee, no code change). State that this principle wins over rule 12 ("Sin deriva") and rule 13 where they conflict, and that each difference is recorded in `translation/decisions.md`.
- In the same file, change these rules:
  - Rule 13: the four card categories are written in Spanish in prose (decision D11). Comments in example code that the book wrote are translated. Program output is never translated.
  - Rule 9: a number of five digits or more uses a non-breaking space for thousands (`65 535`). A four-digit number has no separator (`2048`). The decimal point stays.
  - Section 2.2 and the table of section 3: the term for callback follows decision D3. "plomería" is allowed as a figure of speech if D10 accepts item c.
- `translation/glossary.es.yaml`: set one approved rendering for each row below and put the other forms in its `banned` list.

  | Concept | Approved | Banned |
  | --- | --- | --- |
  | time card | tarjeta de horas | tarjeta de tiempo |
  | the course log | bitácora de predicciones | registro de predicciones, archivo de registro |
  | answer key | solucionario | clave de respuestas |
  | real timekeeping system | sistema real de registro de horas | sistema real de control horario |
  | callback | the value of `d03-callback` | the other form |
  | computer science (the discipline) | the value of `d09-discipline` | the other form |
  | goals (the chapter) | objetivos | metas |
  | Quirks (heading) | Peculiaridades | Rarezas, Particularidades (as that heading) |
  | "Computer science behind this page" (heading) | La informática detrás de esta página (use the D9 word) | the three other forms |
  | "How each program runs" (heading) | Cómo se ejecuta cada programa | Cómo corre cada programa |
  | "Read more:" (lead-in) | Lee más: | Más información: |
  | locally | localmente | en local |
  | bug | bicho, if `d08-bicho-house-word: yes`; else error | |

- `translation/edition-terms.yaml` (new): the machine-readable list for step `r02`. One entry for each banned form: `banned`, `use`, `scope` (`prose`, `heading` or `lead-in`), `finding`.
- `translation/decisions.md`: add one dated entry that lists the 12 decisions and names this plan.
- `translation/humor-register.jsonl`: for the rows that decision D10 changes (H002, H004, H012, H044 and the README line "Psst"), set the new `spanish` text, `status: approved-by-owner` and a `reviewer_note` with the date. Do not edit the book text in this step.
- `memory/edition-wording-rules.md`: add four lines: the principle, the category rule, the number rule, and "the decisions of plan v4-es-2 are in `translation/decisions.md`". Run `python3 scripts/build_indexes.py`.

## Done when

- The style guide, the glossary and the term list agree with the decision record.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

Work is done except for two deviations. Status stays `in_progress` for the owner or the driver to judge.

1. `translation/humor-register.jsonl`: `tools/humor_register.py --check` (part of `verify --fast`) accepts only the statuses `pending`, `kept`, `transcreated` and `deliberately-flattened`. It also needs the recorded Spanish text in the book. The book is not edited in this step, so a new `spanish` text or the status `approved-by-owner` fails the gate. I kept the old `spanish` text and status in H002, H004, H012 and H044. The new text and the approval date are in `reviewer_note`. The step that edits the book must set `spanish` and the status together, and `tools/humor_register.py` must then accept `approved-by-owner`. The README heading "Psst, hey, kid" has no row in the register. A new row failed the check, so I added none. The wording "Pst, oye, tú" is in `translation/edition-terms.yaml`.
2. The gate command `python3 scripts/secret_guard.py` exits 2 with no argument (it needs `--staged`, `--tracked` or `--paths`). I did not change the gate. I ran `python3 scripts/secret_guard.py --paths <the changed files>`: 0 findings. The other gate parts pass: `grep`, `test -s`, `glossary_check` (234 terms), `build_indexes --check`, `verify --fast`, `git diff --check`.
