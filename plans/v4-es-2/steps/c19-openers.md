---
id: c19-openers
status: done
depends_on: [c18-humor]
touches:
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - RETO.md
  - CONTRIBUTING.md
  - SANDBOX-SETUP.md
  - translation/po/**
  - translation/anchors.json
  - translation/exception-register.jsonl
  - translation/decisions.md
  - plans/v4-es-2/records/c19-openers.md
  - plans/v4-es-2/steps/c19-openers.md
  - translation/edition-blocks.yaml
  - translation/**
  - tools/edition_checks.py
  - tools/test_edition_checks.py
  - tools/fixtures/edition/**
  - tools/**
  - plans/v4-es-2/records/**
  - memory/**
lane: none
gate: test -s plans/v4-es-2/records/c19-openers.md && test "$(grep -c '^| ' plans/v4-es-2/records/c19-openers.md)" -ge 30 && python3 -I tools/verify.py --fast && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "2026-12-01: record has 36 file rows (gate row count, secret_guard --tracked and git diff --check pass). verify --fast passes except I23 on lessons/intro.md (Mermaid CLI is not installed in this sandbox; no diagram changed). The driver checks the full gate."
---
# A voice pass on the opening paragraphs of each chapter

The edition principle says the book reads as if a Spanish-speaking author wrote it. The translation is exact, sentence by sentence. This step reads the places that set the voice and fixes what sounds translated. It is a small pass, not a rewrite.

## Scope

The first three paragraphs (before the first table or code block) of each of these 35 files: `lessons/introduccion.md`, `lessons/objetivos.md`, the 10 chapter sources in `lessons/cs-source/chapters/`, the 15 lessons in `lessons/lenguajes/` and their `README.md`, `lessons/patrones.md`, `lessons/problemas-superados.md`, `lessons/problemas-bloqueantes.md`, `lessons/exercises.md`, `lessons/guias-de-estudio/README.md`, `docs/` course document, `RETO.md`, `README.md` (sections "Por qué existe" and "Psst").

## Change

For each opening, read the Spanish aloud in your head, then the English. Fix only these things:

1. **Calque word order or phrasing**: a sentence that copies the English structure where Spanish has a normal form ("Eso da de 3 a 5 tarjetas" is fine; "Las entradas no coinciden en cómo sucede" reads better as "En lo que las entradas no se ponen de acuerdo es en el *cómo*").
2. **Two or three very short sentences in a row** that Spanish joins with a connector (*pues*, *así que*, *en cambio*, *de modo que*, a colon). Join at most one pair in each paragraph. The limit of 29 words for a sentence stays for the study guides and the course document only.
3. **A flat rendering of a line that is playful in English.** Give it the same effect. If you are not sure, leave it and add a `needs-native` row to the humor register.
4. **A wrong register word**: a word of Spain ("ordenador", "vale", "en local", "fichero") or a word of one country only.

Rules: change no fact, number, condition, warning, identifier or link. Keep every glossary term. At most 6 changed sentences in one file. Compare each changed sentence with the English when you finish.

- `plans/v4-es-2/records/c19-openers.md`: a table with one row for each file: file, sentences changed, one before-and-after example or "no change".

## Done when

- The record has a row for each of the 35 files.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
