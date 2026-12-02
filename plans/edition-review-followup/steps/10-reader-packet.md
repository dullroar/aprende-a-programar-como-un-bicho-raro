---
id: 10-reader-packet
status: done
depends_on: [07-event-prose]
touches:
  - "review/editors/eventos-v6.md"
  - "plans/edition-review-followup/steps/10-reader-packet.md"
lane: none
gate: test -s review/editors/eventos-v6.md && grep -Fq 'P28' review/editors/eventos-v6.md && grep -Fq 'P12' review/editors/eventos-v6.md && grep -Fq 'P25' review/editors/eventos-v6.md && git diff --check
tier: light
claimed_by: claude sonnet
claimed_at: "2026-12-02T20:27:18Z"
evidence: gate passed 2026-12-02 (driver-verified)
---

# Prepare one instructor assignment for the event chapter and guide

Read the existing editor README, `formato.md`, `pendientes.md` and the status and send record of the v4-es-2 z01 step, if present. Add a short Spanish assignment in the same folder. Name the exact commit to read and link to the current Markdown of the event chapter, its concept guide, and the Events README. Use the Markdown at that commit because the final PDFs come later. Start with an unguided read, then ask about P12, P25 and P28, first-use glosses, technical accuracy, natural idiom and whether the printed transcript helps the student. Ask for a location, quotation and proposed wording, or an explicit finding of no change for each text. Include a reply format with no personal details.

If the owner already has feedback, request only missing coverage or evidence for this revision. Record a small assignment that can ride with the existing package. The owner handles contact and receipt.

## Resume notes

Done on 2026-12-02. Added `review/editors/eventos-v6.md`. It pins the commit read (`59517caa`), links the chapter, the concept guide and the Events README, and asks about P12, P25, P28, glosses, accuracy, idiom and the transcript. The z01 send record does not exist yet, so the file says the owner records send and receipt.
