---
id: c05-style-guide-file
status: done
depends_on: [r01-rules]
touches:
  - guia-de-estilo.md
  - translation/po/house-style.md.po
  - translation/house-style.es.md
  - translation/exception-register.jsonl
  - translation/decisions.md
  - plans/v4-es-2/steps/c05-style-guide-file.md
  - translation/**
lane: none
gate: ! grep -q 'ortografía estadounidense\|"cannot"\|"forever"' guia-de-estilo.md && grep -q 'tarjeta de horas\|Principio de la edición' guia-de-estilo.md && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
tier: light
claimed_by: claude sonnet
claimed_at: "2026-12-01T01:50:42Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Make guia-de-estilo.md the real style guide of the Spanish edition

Finding F18. `guia-de-estilo.md` is a literal translation of the English `house-style.md`. It tells a Spanish writer to use American spelling and English words. A contributor who reads it gets wrong rules.

## Change

- Replace the body of `guia-de-estilo.md` with a short Spanish guide for contributors (at most 80 lines), written from `translation/house-style.es.md`: the edition principle, voice (`tú`), one term for one thing with a link to the glossary, typography (quotes, numbers, headings in sentence case), the challenge wording (the 40 rule and the three assurance labels), the study guides, and where to edit (PO files, generated pages).
- Keep the headings that other files link to. Find them with `grep -rn "guia-de-estilo.md#" --include=*.md .`.
- This file no longer matches its English segments. Record that in the way `memory/po-edits-and-waivers.md` describes for a file that differs on purpose (an exception row), and add one line to `translation/decisions.md`.
- `translation/house-style.es.md` stays the full rule set. Its first paragraph links to `guia-de-estilo.md` already. Check that the link still works.

## Done when

- A Spanish-speaking contributor can follow the file and finds no rule about English spelling.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
