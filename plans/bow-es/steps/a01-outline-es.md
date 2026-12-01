---
id: a01-outline-es
status: done
depends_on: [u01-repin]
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
  - plans/bow-es/steps/a01-outline-es.md
lane: none
gate: test -s plans/bow-es/records/a01-outline-es.md && BOOK_LANG=es PYTHONDONTWRITEBYTECODE=1 python3 -B lessons/book/build.py --outline | grep -q 'Parte I: Conceptos' && BOOK_LANG=es PYTHONDONTWRITEBYTECODE=1 python3 -B lessons/book/build.py --outline | grep -q 'Parte IV: Práctica' && grep -q '^chapter-references-wrong: 0$' plans/bow-es/records/a01-outline-es.md && python3 -I tools/edition_checks.py && python3 -I tools/humor_register.py --check && python3 -I tools/lock_code.py --verify && python3 tools/pathmap.py --check && python3 scripts/build_indexes.py --check && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T19:29:50Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# The outline in Spanish: part titles, chapter numbers and every chapter reference

Step `u01` imported the English outline. This step makes it right in Spanish, in the three documents.

Use `env BOOK_LANG=es PYTHONDONTWRITEBYTECODE=1 python3 -B lessons/book/build.py --outline` to print the outline. If your shell refuses a variable before a command, use the wrapper that `memory/build-and-pdf-checks.md` describes.

## Change

1. **The outline of the Spanish book** must be: the introduction and the four maps ("Por objetivo", "Por concepto de informática", "Por lenguaje", "Por patrón de solución", in the forms that the edition prints) with no number; "Parte I: Conceptos" with concept chapters 1 to 10; "Parte II: Lenguajes" with lessons 11 to 25; "Parte III: Patrones y problemas" with chapters 26 and 27; "Parte IV: Práctica" with chapters 28 and 29. Decision D2 of `plans/bow-es/records/d01-decisions.md` has the part names. The same numbers as the English outline (print the English one from the English tree in `translation/work/upstream/` if the plan manager left it, or read `lessons/book/VERSIONS.md` and `TRANSLATING.md`).
2. **Every reference to a chapter by number** in the Spanish text: "Cap. N", "capítulo N", "capítulos N y M", section numbers such as "27.3", the column "Capítulos del libro" of the study guides, the reading column of the course document. Each must be the printed number of its target. The link target tells you which chapter is meant. Most arrive right from the English through the PO files; a `msgstr` that an earlier plan changed by hand can keep an old number. Search all PO files and the Spanish Markdown.
3. **The test of chapter references** that the English added (its name contains `chapter_references`): make it run on the Spanish tree with the Spanish forms ("Cap.", "capítulo"), under `BOOK_LANG=es`, and add an edition check E18 in `tools/edition_checks.py` with fixtures (one pass, one fail) that does the same: a numbered chapter reference with a link must name the printed number of the linked chapter.
4. **Words for the outline** in running text: the introduction, `lessons/README.md`, the root `README.md` and `GUIA-DEL-REPO.md` describe how the book is arranged. Make each agree, in natural Spanish.
5. `plans/bow-es/records/a01-outline-es.md`: the Spanish outline as printed by `--outline`, the count of references checked and corrected for each document, the new check, and the line `chapter-references-wrong: 0`.

## Do not change

- Files outside `touches`. The `gate` command. A locked program. Any fact, number, condition or warning that the English book has at the new pin.

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
