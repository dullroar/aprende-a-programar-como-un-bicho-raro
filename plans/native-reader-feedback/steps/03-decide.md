---
id: 03-decide
status: pending
depends_on: [01-intake, 02-pilot]
touches:
  - plans/native-reader-feedback/records/03-decisions.md
  - plans/native-reader-feedback/steps/03-decide.md
lane: none
gate: "test -s plans/native-reader-feedback/records/03-decisions.md && grep -Eq '^approved-on: [0-9]{4}-[0-9]{2}-[0-9]{2}$' plans/native-reader-feedback/records/03-decisions.md && git diff --check"
agent: operator
claimed_by: ""
claimed_at: ""
evidence: ""
---

# Decide the term rule and dispose of each finding

## Actions

<<<<<<< HEAD
1. The callback rule is decided in step 03a (records/03a-term-rule.md). Here, decide only other terms that the notes raise. Decide whether to keep the Spanish-first rule with a stronger gloss or to allow English first for an explicit list of terms and contexts. Start with the current rule plus clearer glosses and build on the pilot evidence. If English first is approved, specify the lead term, the first-use wording, the scope per standalone reading unit and the form after first use. A change to D3 or the edition principle needs an explicit dated decision.
=======
1. Decide whether to keep the Spanish-first rule with a stronger gloss or to allow English first for an explicit list of terms and contexts. Start with the current rule plus clearer glosses and build on the pilot evidence. If English first is approved, specify the lead term, the first-use wording, the scope per standalone reading unit and the form after first use. A change to D3 or the edition principle needs an explicit dated decision.
>>>>>>> origin/loop/es-v4
2. Give each intake ID a disposition: apply, already fixed, duplicate, decline, or defer. Give a reason and the source revision. For a duplicate, name the finding it follows. For a defer, name the open question and owner. For a technical or output mismatch, compare the claim with the pinned source or existing test evidence before classifying it. Record confirmed English-source defects in the apply list for translation/source-issues.md.
3. Confirm the wording of the named credit to Ivan Gennaro (proposed in plan.md) and the scope of the reading it describes. Record the approved Spanish text and its English back-translation.
4. Record which findings support a shared rule. Limit the apply list to named passages and approved rules with a file or term scope. Keep the date, the approved wording and the pilot examples with the decision.

## Done when

- Every intake ID and all three general items have a disposition. The named-credit wording is approved. The apply list has an approved scope and the decision record has approved-on.

## Record

The operator writes the approval record. The gate supplies the step evidence.

## Resume notes

(none)
