---
id: 11-instructor
status: pending
depends_on: [10-reader-packet]
touches:
  - "plans/edition-review-followup/records/instructor.md"
  - "plans/edition-review-followup/steps/11-instructor.md"
lane: none
gate: test -s plans/edition-review-followup/records/instructor.md && grep -Eq '^reviewed-on:[ ][0-9]{4}-[0-9]{2}-[0-9]{2}$' plans/edition-review-followup/records/instructor.md && grep -Eq '^revision:[ ][0-9a-f]{7,40}$' plans/edition-review-followup/records/instructor.md && grep -Eq '^role:[ ]native Spanish-speaking CS instructor$' plans/edition-review-followup/records/instructor.md && grep -Eq '^chapter:[ ].+' plans/edition-review-followup/records/instructor.md && grep -Eq '^guide:[ ].+' plans/edition-review-followup/records/instructor.md && grep -Eq '^P12:[ ].+' plans/edition-review-followup/records/instructor.md && grep -Eq '^P25:[ ].+' plans/edition-review-followup/records/instructor.md && grep -Eq '^P28:[ ].+' plans/edition-review-followup/records/instructor.md
agent: operator
claimed_by: ""
claimed_at: ""
evidence: ""
---

# Receive a review from a native Spanish-speaking CS instructor

Operator step. Deliver the assignment prepared in step 10, or reuse a response that covers the same material and state what changed since that revision. Obtain a response from a native Spanish-speaking CS instructor. Commit the sanitized response in the driver's plan worktree at `records/instructor.md`. Use the record fields below. Enter the role shown only if it describes the reviewer. Give the date and actual commit reviewed. Include the instructor's chapter and guide observations, distinct feedback on callback and listener terminology (P12, P25, P28), and an ID for each actionable finding. Quote only the short passages needed. Include an explicit “no change” if that is what the reviewer said. Keep names and correspondence private. A dispatch date, model verdict or unanswered request leaves this step pending.

```text
reviewed-on: <date in YYYY-MM-DD>
revision: <Git commit that the instructor read>
role: native Spanish-speaking CS instructor
chapter: <location and response>
guide: <location and response>
P12: <response on listener wording>
P25: <response on the first-use gloss>
P28: <response on callback wording>
```

## Resume notes

(none)
