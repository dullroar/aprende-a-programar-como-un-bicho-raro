---
id: 04a-term-rule
status: done
depends_on: [03a-term-rule]
touches:
  - src/*/README.md
  - lessons/**
  - docs/**
  - guia-de-estilo.md
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/invariants.py
  - tools/glossary_check.py
  - tools/test_invariants.py
  - tools/test_glossary_check.py
  - tools/fixtures/**
  - plans/native-reader-feedback/records/04a-term-rule.md
  - plans/native-reader-feedback/steps/04a-term-rule.md
lane: none
gate: test -s plans/native-reader-feedback/records/04a-term-rule.md && python3 -I tools/edition_checks.py && python3 -I tools/test_edition_checks.py && python3 -I tools/test_invariants.py && python3 -I tools/test_glossary_check.py && python3 -I tools/verify.py --fast --since 9e29d9ee && python3 -I tools/lock_code.py --verify && python3 scripts/secret_guard.py --tracked && git diff --check
claimed_by: ""
claimed_at: ""
evidence: "2026-12-03: the exact gate command of this file (PATH with the repository .venv/bin; node_modules of the main checkout linked at lessons/book/diagrams/node_modules) exited 0: edition checks E01-E21, test_edition_checks, test_invariants, test_glossary_check, verify --fast --since 9e29d9ee including I23, lock_code --verify, secret_guard --tracked, git diff --check."
---

# Apply the callback rule D3b and fix the callback definition

Read records/03a-term-rule.md first. It is the approved rule. Read the v4-es-2 section "How to change Spanish text" (plans/v4-es-2/plan.md) before you change any Spanish text.

## Change

1. **Rule files, in one commit with the tool change.** Add a dated entry for D3b to `translation/decisions.md`. Update the `callback` entry in `translation/glossary.es.yaml`: the ban on the bare word "callback" applies only outside the code-facing scope. Update `translation/house-style.es.md` and `guia-de-estilo.md`. Update `translation/edition-terms.yaml` if needed.
2. **Tools.** Make I7 (and `tools/glossary_check.py` if it applies the same ban) accept "callback" in code-facing files and keep the ban elsewhere. Add an edition check (next free ID, E21) for code-facing files: the first use is "***callback*** (retrollamada)" or "*callback* (retrollamada)"; no other "retrollamada" in prose after it, except in link text and file names. Add pass and fail fixtures and tests in the same style as the existing checks. Do not weaken any other check.
3. **Definition.** Change the definition in `lessons/cs-source/concepts/callback.md` to the approved short definition, with the memory aid in the approved form. Change the other places that define the term (for example `translation/edition-blocks.yaml`) so they agree. Keep the second paragraph about synchronous and asynchronous calls.
4. **Code-facing files.** Change each use of "retrollamada" in prose in the code-facing files to the D3b form. Fix gender and pronoun agreement in each changed sentence. Edit the PO `msgstr` or the declared authored input, then regenerate the derived Markdown. Do not change code, output, API names, file names or path names. Use the events sentence from the record ("Registrar un oyente con `on` solo guarda *el callback*…") only if it matches the program; check `src/javascript-events/` first.
5. **Record.** In records/04a-term-rule.md, list each changed file with the count of changes, the tool and fixture changes, the commands you ran and their results. List any use you did not change and why.

## Do not change

- Files outside the code-facing scope, except the definition sites in item 3 and the rule and tool files in items 1 and 2.
- File names, path names, the English pin, frozen code.

## Done when

- The gate passes. A grep of the code-facing files shows "retrollamada" only in the first-use gloss, link text or file names.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date. If you cannot finish, write Resume notes and keep `status: in_progress`.

## Resume notes

(none: step done)
