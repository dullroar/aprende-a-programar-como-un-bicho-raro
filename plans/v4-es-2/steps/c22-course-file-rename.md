---
id: c22-course-file-rename
status: done
depends_on: [b01-rebuild]
touches:
  - .github/workflows/pdf-release-gate.yml
  - "*.pdf"
  - "*.epub"
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - GUIA-DEL-REPO.md
  - translation/**
  - tools/**
  - memory/**
  - plans/v4-es-2/records/**
  - plans/v4-es-2/steps/c22-course-file-rename.md
lane: none
gate: test -f programa-del-curso.pdf && test -f programa-del-curso.epub && test -f docs/programa-del-curso.md && test -d lessons/programa-del-curso && ! test -e plan-de-estudios.pdf && ! test -e docs/plan-de-estudios.md && ! test -e lessons/plan-de-estudios && grep -q 'programa-del-curso' .github/workflows/pdf-release-gate.yml && ! grep -q 'plan-de-estudios' .github/workflows/pdf-release-gate.yml README.md && python3 tools/pathmap.py --check && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast && test -s plans/v4-es-2/records/c22-course-file-rename.md && grep -q '^hashes-equal: yes$' plans/v4-es-2/records/c22-course-file-rename.md && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T15:24:54Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Rename the files of the course document to "programa-del-curso"

Decision D4: the course document is "Programa del curso". Step `c15` changed the name in the text. It did not rename the files, because the workflow `.github/workflows/pdf-release-gate.yml` names `lessons/plan-de-estudios/build.py`, and that file was outside its scope. Read "Not done" in the Resume notes of `plans/v4-es-2/steps/c15-course-plan.md`: it lists the commands.

The owner authorizes one change of the workflow in this step: replace the old path names with the new ones. Nothing else in the workflow may change (`AGENTS.md` rule 7 stays in force for everything else).

## Change

- Rename with the path tools, not by hand: `docs/plan-de-estudios.md` to `docs/programa-del-curso.md`, the folder `lessons/plan-de-estudios/` to `lessons/programa-del-curso/`, `plan-de-estudios.pdf` and `plan-de-estudios.epub` to `programa-del-curso.pdf` and `programa-del-curso.epub`. Edit `translation/path-names.es.yaml`, then `python3 tools/pathmap.py --write` and `--check`, `python3 -I tools/test_pathmap.py`, `python3 -I tools/test_catalog.py`. Follow `memory/anchors-and-links.md` for the links and the anchors.
- The glossary `path_words`: remove `plan de estudios`, add what the new path needs. Remove the two I7 waivers that step `c15` added for "Programa del curso", if the glossary now accepts the name.
- Every text that names the old paths: the root `README.md` (the edition writes it directly), `GUIA-DEL-REPO.md`, `lessons/README.md`, `lessons/book/README.md`, the build scripts and their settings (output file names), `scripts/` only if a script names the path (then stop and report, because `scripts/` is not in `touches`).
- `.github/workflows/pdf-release-gate.yml`: only the path names.
- Rebuild the course document with the Spanish locale, two times into two scratch folders, and compare the hashes (the method of `plans/v4-es-2/records/b01-rebuild.md`). Copy the PDF and EPUB to the root under the new names. Remove the old files with `git rm`.
- `plans/v4-es-2/records/c22-course-file-rename.md`: the renamed paths, the files whose text changed, the workflow diff (the changed lines only), `hashes-equal: yes` or `no`, and the result of `python3 -I tools/edition_checks.py`.

## Done when

- No tracked file names `plan-de-estudios` as a path, except the archived plans and the records under `plans/`, the ledger, and the PO file of the README (a record only).

## Do not change

- The text of the course document. Any other part of the workflow. Any fact, number, condition or warning.

## Record

Fill the record file. The driver sets the status.
If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
