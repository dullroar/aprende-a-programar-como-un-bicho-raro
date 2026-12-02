---
id: 07-event-prose
status: done
depends_on: [02-js-code, 06-fences-d]
touches:
  - "src/javascript-events/README.md"
  - "translation/po/src/javascript-events/README.md.po"
  - "translation/edition-blocks.yaml"
  - "lessons/lenguajes/javascript.md"
  - "translation/po/lessons/languages/javascript.md.po"
  - "lessons/informatica/*.md"
  - "lessons/guias-de-estudio/lenguajes/javascript.md"
  - "translation/po/lessons/study-guides/languages/javascript.md.po"
  - "plans/edition-review-followup/records/events.md"
  - "plans/edition-review-followup/records/events.stdout"
  - "plans/edition-review-followup/steps/07-event-prose.md"
lane: none
gate: python3 plans/edition-review-followup/check_transcript.py && python3 -I tools/edition_blocks.py --check && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast --since f780ee9b && git diff --check
claimed_by: claude sonnet
claimed_at: "2026-12-02T20:26:41Z"
evidence: gate passed 2026-12-02 (driver-verified)
---

# Make the Events explanation read naturally and check the transcript

Edit the Events entry README through its PO. Start with the paragraph after `program(realWorld()).emit('start')`. Give the full term and English gloss at first use. Shorten repeated references in that paragraph and the “Qué muestra” explanation where the referent is clear. Preserve the synchronous call versus later event-loop turn distinction. Keep the approved callback term and first-use gloss. Propagate changed generated or copied material through its source. Read `memory/edition-only-blocks.md` for a short Spanish note beside the transcript explaining the localized categories and the English status lines.

Reproduce the example with the Spanish module in a fresh sandbox, using seed 42, a fixed date in ISO week 47 of 2026, an empty data directory and no terminal. Use the repository's locked-down Node runtime. Inspect the invocation: the standard `run-image.sh` does not forward host SEED or NOW. Set them inside the container process. Keep network, UID, read-only mount and resource limits. Save just the real demo stdout without the harness, inspection output or stderr to `records/events.stdout`. A sanitized demonstration transcript contains only the printed demo data. The gate compares it to the README fence, including tabs, blank lines and English status text. If they differ, identify the cause and correct the example through the edition mechanism. A variance in the compiler or date is not permission to translate stdout.

Write `records/events.md` with the exact reproduction command, input values, tool versions, and one before/after example with English back-translation. Explain which English names remain and why. Check the matching chapter and guide for glosses and record findings for the instructor packet.

## Resume notes

Done on 2026-12-02. Docker ran from an operator-launched session.

- Sandbox run: seed 42, `NOW=2026-11-18`, empty data directory, no terminal, lockdown flags of `run-image.sh`. The README transcript already matched the stdout byte for byte. Saved as `records/events.stdout`.
- Prose edited through the PO. A Spanish note beside the transcript is the edition block `events-transcript-note`.
- Record: `records/events.md`.
- Gate: `python3 plans/edition-review-followup/check_transcript.py && python3 -I tools/edition_blocks.py --check && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast --since f780ee9b && git diff --check`. Result: pass.
- Lesson sync: the "Qué muestra" copy in `lessons/lenguajes/javascript.md` (generated `program-flow` block) was regenerated with `BOOK_LANG=es python3 lessons/book/build.py --generate`. One line changed. The *listener* gloss was already at first use (line 3). The study guide holds no copy of the changed paragraphs, so it is unchanged. The chapter and concept guide are unchanged; findings are in `records/events.md`.
