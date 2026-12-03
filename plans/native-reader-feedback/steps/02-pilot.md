---
id: 02-pilot
<<<<<<< HEAD
status: done
=======
status: pending
>>>>>>> origin/loop/es-v4
depends_on: []
touches:
  - plans/native-reader-feedback/records/02-pilot.md
  - plans/native-reader-feedback/steps/02-pilot.md
lane: none
gate: "test -s plans/native-reader-feedback/records/02-pilot.md && grep -q '^pilot-ready: yes$' plans/native-reader-feedback/records/02-pilot.md && git diff --check"
claimed_by: ""
claimed_at: ""
<<<<<<< HEAD
evidence: "Gate command: test -s plans/native-reader-feedback/records/02-pilot.md && grep -q '^pilot-ready: yes$' plans/native-reader-feedback/records/02-pilot.md && git diff --check . Result: exit 0 (pass). Date: 2026-12-03."
=======
evidence: ""
>>>>>>> origin/loop/es-v4
---

# Test the term rule, the first-use explanation and the prose rhythm

## Change

- Use the callback concept in lessons/cs-source/concepts/callback.md, a code-facing passage from the JavaScript events chapter or entry, and one paragraph in the Programa del curso or a study guide. Replace a pilot passage with a better match if a marked note supplies one. Give the path, the original and the proposed text for every sample.
- For the callback concept, compare the current Spanish-first pattern, **retrollamada** (*callback*), with an English-first option for code-facing prose, **callback** (retrollamada). Give both variants a short functional definition. Use a phrase such as “una función que le pasas a otro código para que la llame cuando corresponda”. In the concept passage, compare that definition alone with the same definition plus a short “llamar de vuelta” memory aid. Keep the literal phrase out of the running terminology.
- In the strict paragraph, join one pair of statements that have a clear relation or link them with a transition. Keep a short sentence where it carries an instruction, a warning or a joke. Compare the original and the draft in context. Keep the tier limit and check the sequence of ideas.
- In the JavaScript events chapter, try “El programa registra las funciones, pero otra parte del sistema las llama cuando ocurre el evento.” This puts registration and timing in one sentence. Read it with the previous paragraph to check that both roles stay clear.
- Give Jim an English back-translation and a reason for each variant. Ask the native reader in the short reread which wording is easier to follow, which term they would search for and whether they can tell who invokes the function and when. The technical read must allow synchronous and asynchronous callbacks.

## Done when

- The record has the source anchors, side-by-side Spanish variants, English back-translations, and the decision or question raised by each sample. Add pilot-ready: yes after a technical read.

## Record

Set status to done after the gate passes. Record the command, result and date in evidence.

## Resume notes

<<<<<<< HEAD
Done. The record `records/02-pilot.md` is ready for step 03 (owner decision). The short reread with R1 still needs the questions at the end of the record.
=======
(none)
>>>>>>> origin/loop/es-v4
