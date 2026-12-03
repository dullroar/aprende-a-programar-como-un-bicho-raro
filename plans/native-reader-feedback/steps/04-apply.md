---
id: 04-apply
status: pending
<<<<<<< HEAD
depends_on: [03-decide, 04a-term-rule]
=======
depends_on: [03-decide]
>>>>>>> origin/loop/es-v4
touches:
  - docs/**
  - lessons/**
  - src/*/README.md
  - README.md
  - guia-de-estilo.md
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - plans/native-reader-feedback/records/04-applied.md
  - plans/native-reader-feedback/steps/04-apply.md
lane: none
gate: test -s plans/native-reader-feedback/records/04-applied.md && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast && python3 -I tools/lock_code.py --verify && python3 scripts/secret_guard.py --tracked && git diff --check
claimed_by: ""
claimed_at: ""
evidence: ""
---

# Apply the approved edits in the source

## Change

- Follow the v4-es-2 section “How to change Spanish text”. Edit the PO msgstr or the declared authored input as applicable. Regenerate derived Markdown. If a heading changes, run the existing anchor and link workflow. Preserve literal tokens, output, quantities, warnings and the behavior the prose describes.
- For a policy change, record the approved rule in translation/decisions.md. Update the affected glossary or house-style rules and the matching public guide. If a term is listed in translation/edition-terms.yaml, update its rule and any check that enforces the former choice. Run the affected tool tests if a check changes. Keep the edits limited to the approved term and prose context.
- Apply the approved human-review credit wording under D6 and the named credit to Ivan Gennaro with the wording approved in step 03 (see plan.md, "Named credit"). Use the source that drives the three copyright pages. Apply confirmed edition defects and log English-source defects with the existing source-issues workflow.
- Record each applied ID, its path or segment and its commit. For a rule applied at several sites, list the files and count the changes. Record the result of the term checks and any scoped waiver.

## Done when

- The source diff matches the approved apply list. The edition, fast and lock checks pass. Every applied finding can be traced from the intake to the edit.

## Record

Set status to done after the gate passes. Record the command, result and date in evidence.

## Resume notes

(none)
