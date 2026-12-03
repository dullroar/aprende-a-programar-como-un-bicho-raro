---
gist: "Read me when: you need to apply the first native reader's feedback from the marked Spanish PDFs."
---

# Plan - Apply the first native reader's feedback

## Acknowledgment

Thank you, Ivan Gennaro, for giving the Spanish edition its first human review and for explaining what makes technical Spanish easier and more enjoyable to read. Your example of how a reader can unpack *callback* gives us a concrete way to test a first-use explanation.

**Named credit (Jim approved on 2026-12-03).** Ivan Gennaro gets named credit in the edition. Spell the name exactly as here. The credit goes on the copyright page of the three documents, next to the D6 text, after the feedback is applied (step 04). Proposed wording, for Jim to confirm in step 03:

> Gracias a Ivan Gennaro por la primera revisión de un lector nativo.
>
> (Thanks to Ivan Gennaro for the first review by a native reader.)

The credit must describe only what the reader actually read. If the reading covered only part of the edition, say so in the wording.

**Review records.** In the tracked records, use the reader ID **R1** for the notes. Keep the original PDFs, PDF annotation metadata and private messages in the operator's scratch area (`<repo-work>/native-reader-feedback/`). Do not copy contact details or private messages into the repository.

## The reader's summary

The reader sent a summary before the marked PDFs. It has three items. They are the three tasks in "Approach" below. Step 01 records them as general feedback G1, G2 and G3.

## Approach

This plan follows v4-es-2, steps **z00-reader-package** and **z01-native-reader**. Use the PDFs the reader received as the reference for pages and quotes. Use the current Spanish source as the reference for edits. Record both revisions. The pilot and the intake of the summary can start before the marked PDFs arrive.

When the plan enters the repo, use a separate worktree on a plan branch. Regenerate the plans index with `python3 scripts/build_indexes.py` and run it again with `--check`.

The summary gives three tasks (G1, G2, G3).

1. **Keep technical text recognizable.** Keep literal code, API names, commands, identifiers and program output, including error messages, as printed. In prose, test a narrow rule for where an English term helps a reader match the text to the code, the error or the documentation. Compare that rule with the current first-use gloss. The current D3 uses Spanish *retrollamada* with *callback* on first use per chapter. Keep D3 in force until the owner decides. Keep one approved term per concept.
2. **Connect prose where the ideas belong together.** Read the whole paragraph and mark where a run of short sentences breaks the thread. Join related clauses where the relation is clear, or carry the subject forward with a connector. Preserve the sequence, the facts, the conditions and the punch line. Keep the existing 29-word descriptive sentence limit in strict material. Use no punctuation-count rule or global replacement.
3. **Explain a hard term at first use.** Give a short Spanish explanation of what the term does. Add a literal breakdown or a plain Spanish phrase when it helps the reader remember or understand the term. Keep the approved term stable after that. For *callback*, *call* suggests “llamar” and *back* suggests “de vuelta.” The explanation must allow immediate or later invocation, with or without an event, and must leave the frequency to the caller.

## Steps

| Step | Who | Goal | Depends on |
| --- | --- | --- | --- |
| [01-intake](steps/01-intake.md) | Operator, then editor | Recover the six-type PDF notes and map them to the source. | Marked PDFs for final intake |
| [02-pilot](steps/02-pilot.md) | Editor | Draft side-by-side examples for term choice, first-use teaching and rhythm. | The reader's summary |
<<<<<<< HEAD
| [03a-term-rule](steps/03a-term-rule.md) | Owner | Decide the callback rule for code-facing text (done: English first, D3b). | 02 |
| [04a-term-rule](steps/04a-term-rule.md) | Editor | Apply D3b, fix the callback definition, update glossary, style guides and checks. | 03a |
=======
>>>>>>> origin/loop/es-v4
| [03-decide](steps/03-decide.md) | Owner | Decide the term rule and dispose of the notes. | 01, 02 |
| [04-apply](steps/04-apply.md) | Editor | Apply the approved changes in the source and regenerate derived text. | 03 |
| [05-verify](steps/05-verify.md) | Editor and owner | Rebuild, check the changed passages and record the native reread. | 04 |

## Parallelism

<<<<<<< HEAD
Steps 03a and 04a do not wait for the marked PDFs. Step 04 starts after 04a, so that the note edits use the new rule.

=======
>>>>>>> origin/loop/es-v4
Steps 01 and 02 have separate records. They can run at the same time. Apply approved edits in sequence because several notes can point to the same PO entry.

## Risks

- **Pages move.** Match the highlighted quote against the PDF the reader used, then against the current source. An unresolved match stays open with a reason.
- **The English-first rule conflicts with D3 or the edition principle.** Record the owner decision before any corpus change. If the owner approves a rule change, update the glossary, the style guides and the checks that enforce the rule in the same change.
- **A cleaner sentence changes the lesson.** Check the new prose against the pinned source and the example. Read it in Spanish with its neighbors.
- **The summary has wider scope than a marked passage.** Expand the edit only when the pilot and actual notes support a named rule with an agreed scope.

## References

- [v4-es-2 plan and source workflow](../v4-es-2/plan.md)
- [Feedback format and six issue types](../../review/editors/formato.md)
- [D3 and D6 decisions](../v4-es-2/records/d01-decisions.md)
