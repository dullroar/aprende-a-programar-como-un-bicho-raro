---
id: 12-resolve-feedback
status: pending
depends_on: [11-instructor]
touches:
  - "translation/po/src/javascript-events/README.md.po"
  - "translation/po/lessons/cs-source/chapters/10-events-callbacks-and-reactive-control-flow.md.po"
  - "translation/po/lessons/study-guides/concepts/events-callbacks-and-reactive-control.md.po"
  - "src/javascript-events/README.md"
  - "lessons/cs-source/chapters/10-events-callbacks-and-reactive-control-flow.md"
  - "lessons/informatica/*.md"
  - "lessons/lenguajes/javascript.md"
  - "lessons/guias-de-estudio/conceptos/eventos-retrollamadas-y-control-reactivo.md"
  - "translation/edition-blocks.yaml"
  - "plans/edition-review-followup/records/dispositions.md"
  - "plans/edition-review-followup/steps/12-resolve-feedback.md"
lane: none
gate: test -s plans/edition-review-followup/records/dispositions.md && grep -Fq 'P28' plans/edition-review-followup/records/dispositions.md && python3 plans/edition-review-followup/check_transcript.py && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast --since f780ee9b && git diff --check
claimed_by: ""
claimed_at: ""
evidence: ""
---

# Apply and account for instructor feedback

Read the response and compare its revision with today's files. For every finding give its ID, source quotation, disposition (applied, retained with reason, or needs owner decision), changed source or proposed next step, and evidence. Use the PO and regeneration rules for approved local wording and gloss fixes. Audit first use in both the chapter and the guide. Explain the semantic difference between a callback and an event listener when relevant.

If the instructor wants to replace D3 across the edition, document the recommended term, back-translation, contrary evidence, and impact on glossary, lints, titles, paths, anchors, language lessons, guides and artifacts. Submit that explicit decision to the owner through the record. Keep D3 until superseded. An accepted global migration needs its own bounded rollout. Record deferred work explicitly. A local factual error affecting the sample must be fixed or recorded as a blocker. Credit must describe only the sample actually reviewed.

## Resume notes

(none)
