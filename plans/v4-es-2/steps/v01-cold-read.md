---
id: v01-cold-read
status: done
depends_on: [c23-pdf-findings]
touches:
  - review/cold-read-*.md
  - plans/v4-es-2/records/v01-cold-read.md
  - plans/v4-es-2/steps/v01-cold-read.md
lane: none
gate: ls review/cold-read-*.md > /dev/null && test -s plans/v4-es-2/records/v01-cold-read.md && grep -q '^reader-model: ' plans/v4-es-2/records/v01-cold-read.md && grep -q '^pages-read: ' plans/v4-es-2/records/v01-cold-read.md
agent: operator
claimed_by: operator
claimed_at: "2026-12-01T16:01:20Z"
evidence: gate passed 2026-12-01 (operator step, driver-verified)
---
# A model that did not work on the text reads the three PDFs cold

The fixes of this plan were written and checked by the same family of models. A cold reader is a different model with no knowledge of the plan.

## Who runs this step

- Use a model that is not Claude Sonnet 5.5 (the translator) and not the model that ran the `c*` steps. Good choices: an OpenAI model in Codex, or Claude Opus. Write the model name in the record. If only one model is available, set the step `blocked` and tell the operator.

## Change

- Give the reader only the three Spanish PDFs (as text from `pdftotext -layout`, in parts) and this brief, in Spanish: "Eres lector de un libro de informática de nivel universitario avanzado. Lee como hablante nativo de español de América Latina. Marca: (1) frases que suenan traducidas del inglés, (2) términos distintos para una misma cosa, (3) errores técnicos o pasos que no se pueden seguir, (4) chistes que no funcionan, (5) inglés que no debería estar, (6) lugares donde el texto y la salida de un programa no coinciden. Cita la frase exacta y la página. No propongas reescrituras largas."
- Read all of the course document, all front matter and contents, chapters 1 to 5 and two lessons of the book in full, and four study guides in full (two language guides and two concept guides). Then read every third page of the rest. Write the pages read in the record.
- Then give the reader the English for the pages where it marked a technical error, and ask it to say if the Spanish or the English is at fault.
- `review/cold-read-<date>.md`: one row for each finding: id, PDF, page, the exact quote, the kind (1 to 6), severity (high, medium, low), and a short note in English. Do not fix anything in this step.
- `plans/v4-es-2/records/v01-cold-read.md`: `reader-model:`, `pages-read:` for each PDF, and the count of findings by kind and severity.

## Do not change

- Files outside `touches`. The `gate` command. Any fact, number, condition or warning of the book.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
