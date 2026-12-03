---
id: 03a-term-rule
status: done
depends_on: [02-pilot]
touches:
  - plans/native-reader-feedback/records/03a-term-rule.md
  - plans/native-reader-feedback/steps/03a-term-rule.md
lane: none
gate: "test -s plans/native-reader-feedback/records/03a-term-rule.md && grep -Eq '^approved-on: [0-9]{4}-[0-9]{2}-[0-9]{2}$' plans/native-reader-feedback/records/03a-term-rule.md && git diff --check"
agent: operator
claimed_by: "operator"
claimed_at: "2026-12-03"
evidence: "Owner chose English first in code on 2026-12-03. Gate passed on 2026-12-03."
---

# Decide the callback rule for code-facing text

## Actions

1. The owner decides the term rule from the pilot (records/02-pilot.md). This decision does not wait for the marked PDFs.
2. The record states the scope, the lead term, the first-use form, the form after first use, the short definition, a Spanish example and its English back-translation.

## Done when

- The record has approved-on.

## Record

The operator writes the approval record.

## Resume notes

(none)
