---
id: 05-verify
status: pending
depends_on: [04-apply]
touches:
  - plans/native-reader-feedback/records/05-verified.md
  - plans/native-reader-feedback/steps/05-verify.md
lane: none
gate: "test -s plans/native-reader-feedback/records/05-verified.md && grep -q '^local-build-and-page-check: pass$' plans/native-reader-feedback/records/05-verified.md && grep -Eq '^native-reread: (complete|pending|declined)$' plans/native-reader-feedback/records/05-verified.md && python3 scripts/build_indexes.py --check && git diff --check"
claimed_by: ""
claimed_at: ""
evidence: ""
---

# Rebuild the edition and verify the changed pages

## Change

- Use the Spanish build commands from v4-es-2 and their current paths. Build the book, study guides and Programa del curso with BOOK_LANG=es into scratch directories. Compare two builds of the three PDFs and three EPUBs. Run the existing PDF lint and record the commands, hashes and results.
- Find each changed passage in the rebuilt PDFs by quote and heading. Record the new page. Inspect the changed pages for first-use placement, paragraph flow, links, headings, code or output quoted in the prose and line breaks. Check the three copyright pages if the credit changed.
- Prepare a short side-by-side excerpt for the owner to share with the native reader. Select one code-facing term, one explanation and one paragraph with revised rhythm. Record any response against the finding ID. If a substantive issue reopens, return to the decision and apply steps and repeat the affected checks.
- Record the review scope, disposition totals, any deferred note, and the reread result. Set native-reread to complete, pending or declined. For pending or declined, give the reason. Keep any unresolved issue that can change a technical claim open.

## Done when

- The local build and page checks pass. The closeout states which changes the reader saw and records any open item. The local verification record uses the same finding IDs as intake.

## Record

Set status to done after the gate passes. Record the command, result and date in evidence.

## Resume notes

(none)
