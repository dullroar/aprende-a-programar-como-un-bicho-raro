---
id: b01-rebuild
status: done
depends_on: [c01-polish]
touches:
  - lessons/**
  - docs/**
  - src/**
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - SANDBOX-SETUP.md
  - TRANSLATING.md
  - TRADUCTORIO.md
  - GUIA-DEL-REPO.md
  - guia-de-estilo.md
  - translation/**
  - tools/**
  - loop/CONFIG.yaml
  - memory/**
  - review/editors/**
  - plans/bow-es/records/**
  - "*.pdf"
  - "*.epub"
  - plans/bow-es/steps/b01-rebuild.md
  - .github/workflows/pdf-release-gate.yml
lane: none
gate: test -s plans/bow-es/records/b01-rebuild.md && grep -q '^hashes-equal: yes$' plans/bow-es/records/b01-rebuild.md && grep -q '^pdf-lint: pass$' plans/bow-es/records/b01-rebuild.md && grep -q '^workflow-commands-pass: yes$' plans/bow-es/records/b01-rebuild.md && test "$(pdftotext -layout aprende-a-programar-como-un-bicho-raro.pdf - | grep -c 'Prefer to read in English')" -ge 1 && test "$(pdftotext -layout aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf - | grep -c 'Prefer to read in English')" -ge 1 && test "$(pdftotext -layout programa-del-curso.pdf - | grep -c 'Prefer to read in English')" -ge 1 && test "$(pdftotext -layout aprende-a-programar-como-un-bicho-raro.pdf - | grep -c 'Parte I: Conceptos')" -ge 1 && test "$(pdftotext -layout programa-del-curso.pdf - | grep -c 'cuatro dimensiones')" -eq 0 && bash lessons/tools/verify-exercises.sh A1 && python3 -I tools/edition_checks.py && python3 -I tools/humor_register.py --check && python3 -I tools/lock_code.py --verify && python3 tools/pathmap.py --check && python3 scripts/build_indexes.py --check && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T20:06:20Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Build the three documents twice and run every check

Read `plans/v4-es-2/records/b01-rebuild.md` and `plans/v4-es-2/records/k06-ci-green.md`: they have the commands that worked, and the list of the workflow commands.

## Change

1. Install the Mermaid CLI if it is missing (`npm ci --prefix lessons/book/diagrams`).
2. Build the three documents with the Spanish locale, two times into two scratch folders, and compare the SHA-256 of the three PDF and the three EPUB files. Copy one build to the root.
3. Run the PDF lint as the workflow does. An error must be corrected. Write the warnings in the record.
4. Run every `tools/test_*.py` and every `lessons/book/test_*.py` (with `BOOK_LANG=es` where the workflow sets it). No test may fail that `plans/archive/adopt-ralph/tools-test-baseline.txt` does not list. Correct each new failure at its cause.
5. Run each command of the workflow files under `.github/workflows/` that can run here, one time normally and one time with the English clone hidden (the method of `plans/v4-es-2/records/k06-ci-green.md`). Correct each failure. A workflow file is outside `touches`: if a workflow command itself is wrong, stop and write it in "Resume notes".
6. Run the exercise verifier for the baseline rows (`bash lessons/tools/verify-exercises.sh A1`) and, if time allows, the full run. Write the counts.
7. `plans/bow-es/records/b01-rebuild.md`: the commands, the six hashes, `hashes-equal: yes|no`, `pdf-lint: pass|fail`, the page counts of the three PDFs, the test results, the table of workflow commands, `workflow-commands-pass: yes|no`, and the verifier counts.

## Notes from the plan manager (2026-12-01)

- The owner allows one change of `.github/workflows/pdf-release-gate.yml` in this step: add the two new tests `python lessons/book/test_outline.py` and `python lessons/book/test_chapter_references.py` to the place where the workflow runs the other `lessons/book/test_*.py` files, with the same environment. If the English workflow at the new pin (`translation/work/upstream/tree-new/.github/workflows/`, if the folder is there) runs them, follow its form. Change nothing else in the workflow. Item 5 of this step otherwise stays as written.

## Do not change

- Files outside `touches`. The `gate` command. A locked program. Any fact, number, condition or warning that the English book has at the new pin.

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
