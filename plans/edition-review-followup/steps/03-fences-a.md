---
id: 03-fences-a
status: done
depends_on: [02-js-code]
touches:
  - "README.md"
  - "translation/fence-comments.json"
  - "src/*/README.md"
  - "lessons/**/*.md"
  - "lessons/*.md"
  - "docs/*.md"
  - "translation/po/**/*.md.po"
  - "plans/edition-review-followup/records/fences-a.tsv"
  - "plans/edition-review-followup/steps/03-fences-a.md"
lane: none
gate: python3 plans/edition-review-followup/check_batch.py a && python3 -I tools/test_fence_comments.py && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast --since f780ee9b && git diff --check
claimed_by: claude sonnet
claimed_at: "2026-12-02T20:08:54Z"
evidence: gate passed 2026-12-02 (driver-verified)
---

# Translate teaching comments in README batch A

Take batch A from `python3 plans/edition-review-followup/check_batch.py a --list` (GoChallenge1 through apl (also root README.md) at the start commit). Process ten entry READMEs using the common fence rules in `plan.md`. Batch A also owns the root README.

For each authored English comment, translate only the comment span. Check commands before and after, including tabs, options and quoting. Keep output such as `# DEMO ONLY run 1` and copied code literal. Inspect other matches of the dictionary key and regenerate affected pages. Make the smallest edits needed to keep every affected copy in sync. Do not translate incidental prose in another batch.

Write `records/fences-a.tsv` using the three-column format in the plan. Check the actual rendered files. The coverage check rejects missing paths, duplicates and empty evidence. The edition tests check the mapping and source integrity.

## Resume notes

Done. The gate passes. Six comments changed in four READMEs (LinqChallenge1, LinqChallenge2, apl, apl-weird). The record is `records/fences-a.tsv`. The gate needs the Mermaid CLI: run `npm ci --prefix lessons/book/diagrams` in a fresh worktree first.
