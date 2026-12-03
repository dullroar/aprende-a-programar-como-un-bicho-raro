---
id: 04-fences-b
status: done
depends_on: [03-fences-a]
touches:
  - "translation/fence-comments.json"
  - "src/*/README.md"
  - "lessons/**/*.md"
  - "lessons/*.md"
  - "docs/*.md"
  - "translation/po/**/*.md.po"
  - "plans/edition-review-followup/records/fences-b.tsv"
  - "plans/edition-review-followup/steps/04-fences-b.md"
lane: none
gate: python3 plans/edition-review-followup/check_batch.py b && python3 -I tools/test_fence_comments.py && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast --since f780ee9b && git diff --check
claimed_by: claude sonnet
claimed_at: "2026-12-02T20:14:06Z"
evidence: gate passed 2026-12-02 (driver-verified)
---

# Translate teaching comments in README batch B

Take batch B from `python3 plans/edition-review-followup/check_batch.py b --list` (awk-weird through forth-weird at the start commit). Process ten entry READMEs using the common fence rules in `plan.md`. Batch A also owns the root README.

For each authored English comment, translate only the comment span. Check commands before and after, including tabs, options and quoting. Keep output such as `# DEMO ONLY run 1` and copied code literal. Inspect other matches of the dictionary key and regenerate affected pages. Make the smallest edits needed to keep every affected copy in sync. Do not translate incidental prose in another batch.

Write `records/fences-b.tsv` using the three-column format in the plan. Check the actual rendered files. The coverage check rejects missing paths, duplicates and empty evidence. The edition tests check the mapping and source integrity.

## Resume notes

Work is done and committed. The full gate passes (checked after the merge that classed `CASE-STUDY.md` as an edition-owned file).

- `check_batch.py b`, `test_fence_comments.py`, `edition_checks.py`, `verify.py --fast --since f780ee9b` and `git diff --check` all pass.
- The Mermaid CLI was missing at first. `npm ci --prefix lessons/book/diagrams` fixed it (the folder is untracked).
- New keys also matched other pages. Regenerated with `tools/apply.py --write`: `src/forth`, `src/javascript`, `src/tar-gnu`, `src/tar-gnu-weird`, `src/make-gnu`. Added two longer keys so the `javascript` and `tar-gnu-weird` comments are translated whole.
- Fixed an old glossary error in `translation/po/src/make-gnu/README.md.po`: "Plumbing" now reads "Plomería".
- Output notes such as `# committed total=...` and `# no loop word anywhere` are printed by the programs. They stay literal.
