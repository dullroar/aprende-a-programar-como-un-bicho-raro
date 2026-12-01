---
id: b01-rebuild
status: done
depends_on: [c21-repo-front, h01-harvest, k01-ci-pdf-gate, k04-edition-code-patches]
touches:
  - "*.pdf"
  - "*.epub"
  - lessons/informatica/**
  - lessons/indice.md
  - lessons/lenguajes/**
  - lessons/*.md
  - lessons/book/metadata.yaml
  - lessons/guias-de-estudio/metadata.yaml
  - lessons/plan-de-estudios/metadata.yaml
  - lessons/programa-del-curso/**
  - lessons/book/VERSIONS.md
  - lessons/preliminares.md
  - plans/v4-es-2/records/b01-rebuild.md
  - plans/v4-es-2/steps/b01-rebuild.md
  - tools/**
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - plans/v4-es-2/records/**
  - memory/**
  - translation/**
lane: none
gate: test -s plans/v4-es-2/records/b01-rebuild.md && grep -q '^hashes-equal: yes$' plans/v4-es-2/records/b01-rebuild.md && grep -q '^pdf-lint: pass$' plans/v4-es-2/records/b01-rebuild.md && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "2026-12-01: two Spanish builds gave the same six SHA-256 hashes; lint_pdf.py (BOOK_LANG=es) 0 errors; edition_checks, verify --fast pass. The pdf-release CI result is not known yet (no push). See records/b01-rebuild.md."
---
# Build the three PDFs and the three EPUBs twice, compare the hashes and commit them

Finding F07. The committed PDFs are older than the sources.

## Change

- Set the publication date (`date:`) of the three `metadata.yaml` files to today. If the book version text must change, change the title page and `lessons/book/VERSIONS.md` together (`build.py` checks that they agree).
- Build with the Spanish locale (`BOOK_LANG=es`; see `memory/build-and-pdf-checks.md`): the book (`lessons/book/build.py`), the study guides (`lessons/guias-de-estudio/build.py`) and the course document (its `build.py`).
- Build a second time into a scratch folder outside the repository. Compare the SHA-256 of each of the six files with the first build.
- Run the PDF lint with the Spanish locale: `lessons/book/lint_pdf.py`.
- Commit the six artifacts in the root.
- `plans/v4-es-2/records/b01-rebuild.md`: the commands, the six hashes, `hashes-equal: yes|no`, `pdf-lint: pass|fail`, and the page count of each PDF.

- After the commit is pushed, the CI check `pdf-release` must be green on the pull request. Step `k01` made it able to run. Write its result in the record.

## If a build fails

- A build can refuse the Spanish edition for a reason that an earlier step caused (a missing catalog key, a heading that a test expects). Read the message, find the step that owns the file, fix the cause, and say so in the evidence. Do not turn a check off.

## Done when

- Two builds give the same six hashes and the lint passes.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
