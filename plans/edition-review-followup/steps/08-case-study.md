---
id: 08-case-study
status: pending
depends_on: [01-history]
touches:
  - "CASE-STUDY.md"
  - "GUIA-DEL-REPO.md"
  - "plans/edition-review-followup/steps/08-case-study.md"
lane: none
gate: test -s CASE-STUDY.md && grep -Fq '(CASE-STUDY.md)' GUIA-DEL-REPO.md && grep -Fq 'translation/' CASE-STUDY.md && grep -Fq 'plans/' CASE-STUDY.md && python3 scripts/secret_guard.py --tracked && git diff --check
claimed_by: ""
claimed_at: ""
evidence: "2026-12-02: wrote CASE-STUDY.md, linked from GUIA-DEL-REPO.md. secret_guard --tracked: 0 findings."
---

# Write the production case study

Write a stand-alone case study in English for a technical reader who has never seen the project. Link it from `GUIA-DEL-REPO.md` using the relative target `CASE-STUDY.md`. Explain why localizing an executable curriculum creates dependencies among prose, programs, databases, diagrams and publication builds.

Use `records/history.md` for the chronology and measurement table. Cover elapsed time, human hours, model roles, tokens, batch use, costs and limitations. Explain which decisions belonged to the operator, which agents did bounded tasks, how a fresh worker resumed, and what executable gates measured. Name versions only when recorded. Show two actual failures with evidence and outcome. Discuss model tier fit and a loop that stalled if the records support those claims. Cite the source for each example and quantitative claim with a repository-relative link or a public commit. Explain how another team could repeat the method and which costs it cannot reconstruct. Compare totals only over the same scope. Keep publication and external sharing with the owner.

## Resume notes

(none)
