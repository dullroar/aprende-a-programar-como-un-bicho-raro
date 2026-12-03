---
id: 01-intake
<<<<<<< HEAD
status: in_progress
=======
status: pending
>>>>>>> origin/loop/es-v4
depends_on: []
touches:
  - plans/native-reader-feedback/records/01-intake.md
  - plans/native-reader-feedback/steps/01-intake.md
lane: none
gate: "test -s plans/native-reader-feedback/records/01-intake.md && grep -q '^intake-reconciled: yes$' plans/native-reader-feedback/records/01-intake.md && git diff --check"
claimed_by: ""
claimed_at: ""
evidence: ""
---

# Recover the PDF notes and map them to source

## Change

1. Use review/editors/formato.md as sent. The reader highlights a phrase and starts the PDF comment with the existing type number from 1 to 6. Use P IDs for replies to pending questions. Keep unnumbered notes and mark the type as missing. An editor can suggest a type in a separate field.
2. Record the SHA-256 of each original PDF sent, its build commit if known, the filename and the received file hash. Keep both copies and any text notes in operator storage. Record pages and sections that the reader says they covered.
3. Give each note a stable ID. Record the PDF, printed page, viewer page if different, quote, reader's type, concern and proposal if present. Preserve the original comment privately. Keep only the excerpt and summary needed to understand the note in the tracked record. Use this row shape.

   | ID | PDF and page | Quote | Type or P ID | Concern / proposal | Source path and anchor or PO ID | Mapping state |
   | --- | --- | --- | --- | --- | --- | --- |

4. Locate the quote in the sent PDF and use the section and surrounding text to map it to the current source. Record the source commit and the current path with a heading anchor or PO segment ID where available. Keep both locations if the text moved. Mark uncertain matches so an editor can resolve them. If two notes describe one problem, link their IDs.
5. Keep three summary items in the intake record as general feedback. Leave page, quote and type blank until a marked note supplies them. A PDF that has not arrived stays pending.

## Done when

- Each incoming note is counted once, including duplicates and unresolved locations. Source-located plus unresolved note counts equal the received note count. Record intake-reconciled: yes after checking the counts and note IDs.

## Record

Set status to done after the gate passes. Record the command, result and date in evidence.

## Resume notes

<<<<<<< HEAD
The summary is recorded as G1, G2 and G3 in `records/01-intake.md`. The marked PDFs are pending. The count of received notes is 0.

Next action: import the marked PDFs from `<repo-work>/native-reader-feedback/inbox/`. Then do these things in order:

1. Hash each PDF and record the hash.
2. Confirm with the owner which build R1 received (see the record). The send record `z01-sent.md` is missing.
3. Replace the placeholder row in the note table. Give each note an ID.
4. Map each quote to the current source.
5. Fill the three summary items (page, quote, type) where a note supplies them.
6. Check that source-located plus unresolved equals received. Then write `intake-reconciled: yes` on its own line. Do not write it before that.
=======
The summary is available. The marked PDFs are pending.
>>>>>>> origin/loop/es-v4
