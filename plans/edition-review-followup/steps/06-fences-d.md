---
id: 06-fences-d
status: done
depends_on: [05-fences-c]
touches:
  - "translation/fence-comments.json"
  - "src/*/README.md"
  - "lessons/**/*.md"
  - "lessons/*.md"
  - "docs/*.md"
  - "translation/po/**/*.md.po"
  - "plans/edition-review-followup/records/fences-d.tsv"
  - "plans/edition-review-followup/steps/06-fences-d.md"
lane: none
gate: python3 plans/edition-review-followup/check_batch.py d && python3 -I tools/test_fence_comments.py && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast --since f780ee9b && git diff --check
claimed_by: ""
claimed_at: ""
evidence: "Gate passed: check_batch d, test_fence_comments, edition_checks (E01-E19 ok), verify --fast (36 checks ok), git diff --check. Record: plans/edition-review-followup/records/fences-d.tsv"
---

# Translate teaching comments in README batch D

Take batch D from `python3 plans/edition-review-followup/check_batch.py d --list` (regex-dotnet through xaml at the start commit). Process ten entry READMEs using the common fence rules in `plan.md`. Batch A also owns the root README.

For each authored English comment, translate only the comment span. Check commands before and after, including tabs, options and quoting. Keep output such as `# DEMO ONLY run 1` and copied code literal. Inspect other matches of the dictionary key and regenerate affected pages. Make the smallest edits needed to keep every affected copy in sync. Do not translate incidental prose in another batch.

Write `records/fences-d.tsv` using the three-column format in the plan. Check the actual rendered files. The coverage check rejects missing paths, duplicates and empty evidence. The edition tests check the mapping and source integrity.

## Resume notes

- Added 23 comment keys to `translation/fence-comments.json`. No other file holds these comments, so no lesson or guide changed.
- The key `# text` maps to `# salida de texto`. The form `# texto` fails check E01, because it contains the English key.
- Run `npm ci --prefix lessons/book/diagrams` once if `verify --fast` says the Mermaid CLI is missing. The folder is not tracked.
