---
id: c17-example-comments
status: done
depends_on: [c16-calques-and-numbers]
touches:
  - lessons/*.md
  - lessons/lenguajes/**
  - lessons/cs-source/**
  - lessons/informatica/**
  - translation/exception-register.jsonl
  - tools/edition_checks.py
  - translation/po/**
  - translation/anchors.json
  - translation/decisions.md
  - plans/v4-es-2/steps/c17-example-comments.md
  - translation/edition-blocks.yaml
  - translation/**
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - plans/v4-es-2/records/**
  - memory/**
lane: none
gate: python3 -I tools/edition_checks.py --only E13 && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
tier: light
claimed_by: ""
claimed_at: ""
evidence: "gate passed 2026-12-01: E13 ok, verify --fast OK, secret_guard 0 findings, diff --check clean. E13 found 1 line (2 comments in 2 files translated). New translation/fence-comments.json + tools/fence_comments.py let apply.py and check I13 accept them. 13 failures in the full tools test run exist at the base commit too."
---
# Spanish comments in example code that the book itself wrote

Finding F13 (f). About 18 comment lines inside fenced example code are English. Examples from the book PDF: `-- Haskell: composition is a function, and the laws are things you can test.`, `# Python: the same idea. compose(g, f)(x) is g(f(x)).`, `# a scratch folder`, `# then edit $WORK/cobol-weird/... and run the commands on that folder`, `# the die, and the running total`.

## Change

- List the lines: `python3 -I tools/edition_checks.py --only E13`.
- Sort each line into one of three kinds:
  1. **A comment that the book wrote** in an example or a shell snippet. Translate the comment. Keep the code, the spacing and the comment marker.
  2. **A line copied from a locked source file** in `src/`. Do not change it here. If the family is localized, its comment is already Spanish in `src/` and the copy in the lesson is stale: copy the Spanish line from the source file. If the family is frozen, add the line to the allow list of check E13 with the reason "frozen family".
  3. **Program output** (for example `PASS xaml (still running ...)`, `# PUNCH had 5 OR methods and 3 ran`). Never translate it. Add it to the allow list with the reason "output".
- The rule "never translate inside code" (lints I2 and I13) protects these blocks. Step r01 changed the rule for kind 1. Record each changed block with an exception row as `memory/po-edits-and-waivers.md` says.
- Keep the alignment of a trailing comment where the line has one. Check the rendered width: a Spanish comment that is longer than the English one can wrap in the PDF. Keep each comment at most as long as the longest line of its block.

## Done when

- Check E13 passes, and each allowed English line has a reason.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none) The list of translated book comments is `translation/fence-comments.json`. Add a row there for a new one.
