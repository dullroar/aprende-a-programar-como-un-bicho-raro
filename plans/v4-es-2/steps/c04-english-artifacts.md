---
id: c04-english-artifacts
status: done
depends_on: [c03-readme]
touches:
  - learn-programming-the-weird-way.pdf
  - learn-programming-the-weird-way.epub
  - learn-programming-the-weird-way-study-guides.pdf
  - learn-programming-the-weird-way-study-guides.epub
  - curriculum.pdf
  - curriculum.epub
  - translation/path-map.yaml
  - translation/path-names.es.yaml
  - translation/manifest.json
  - translation/locked-code.sha256
  - tools/inventory.py
  - tools/pathmap.py
  - translation/decisions.md
  - plans/v4-es-2/steps/c04-english-artifacts.md
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
lane: none
gate: python3 -I tools/edition_checks.py --only E03 && python3 tools/pathmap.py --check && python3 tools/inventory.py --check && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
tier: light
claimed_by: ""
claimed_at: ""
evidence: "2026-12-01: the gate command passes (E03 ok, pathmap --check ok, inventory --check OK, verify --fast OK). Six English artifacts git rm'd. inventory.py: three files owned, OMITTED_ENGLISH added, .git file in a worktree handled."
---
# Remove the English PDFs and EPUBs from the root

Finding F02. Six English artifacts are tracked in the root. A reader of the Spanish repository does not need them, and the README linked to two of them by mistake.

## Change

- First make `python3 tools/inventory.py --check` pass on the tree as it is: it reports `.github/workflows/context.yml`, `TRADUCTORIO.md` and `TRANSLATING.md` as not owned. Add the three to `OWNED_FILES` in `tools/inventory.py` and run `python3 -I tools/test_inventory.py`.
- `git rm` the six files in `touches`.
- They are rows of `translation/path-map.yaml` and of the inventory. Read `memory/inventory-and-verify-gates.md` and `memory/anchors-and-links.md` (the part on `pathmap.py`) first. Remove or mark the rows in the way that the tools expect, then run `python3 tools/pathmap.py --write` and `python3 tools/inventory.py`.
- Search for other uses: `grep -rn "learn-programming-the-weird-way.*\.\(pdf\|epub\)\|curriculum\.\(pdf\|epub\)" --include=*.py --include=*.md --include=*.yaml --include=*.yml .` (leave `plans/archive/`, `review/` and `loop/` as they are). If a test or a workflow needs a file, do not delete that file: stop and report which one.
- `translation/decisions.md`: one line that says the English artifacts were removed and why.

## Done when

- Check E03 passes and the path map and the inventory agree with the tree.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
