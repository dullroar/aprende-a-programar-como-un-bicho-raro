---
id: 05-fences-c
status: done
depends_on: [04-fences-b]
touches:
  - "translation/fence-comments.json"
  - "src/*/README.md"
  - "lessons/**/*.md"
  - "lessons/*.md"
  - "docs/*.md"
  - "translation/po/**/*.md.po"
  - "plans/edition-review-followup/records/fences-c.tsv"
  - "plans/edition-review-followup/steps/05-fences-c.md"
lane: none
gate: python3 plans/edition-review-followup/check_batch.py c && ! grep -Fq '# run the demo' src/javascript-events/README.md && ! grep -Fq '# the plain, CI-style output' src/javascript-events/README.md && python3 -I tools/test_fence_comments.py && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast --since f780ee9b && git diff --check
claimed_by: claude sonnet
claimed_at: "2026-12-02T20:16:38Z"
evidence: gate passed 2026-12-02 (driver-verified)
---

# Translate teaching comments in README batch C

Take batch C from `python3 plans/edition-review-followup/check_batch.py c --list` (forth through make-gnu (includes javascript-events) at the start commit). Process ten entry READMEs using the common fence rules in `plan.md`. Batch A also owns the root README.

For each authored English comment, translate only the comment span. Check commands before and after, including tabs, options and quoting. Keep output such as `# DEMO ONLY run 1` and copied code literal. Inspect other matches of the dictionary key and regenerate affected pages. Make the smallest edits needed to keep every affected copy in sync. Do not translate incidental prose in another batch.

Write `records/fences-c.tsv` using the three-column format in the plan. Check the actual rendered files. The coverage check rejects missing paths, duplicates and empty evidence. The edition tests check the mapping and source integrity. The JavaScript Events README contains `# run the demo` and `# the plain, CI-style output`. Confirm both teaching comments have become Spanish. Step 07 owns the surrounding prose and transcript.

## Resume notes

Work is done. The full gate passed on 2026-12-02.

- Added 18 comment keys to `translation/fence-comments.json`. One long key for `tar-gnu-weird` sits before `# run the demo`, so the short key does not cut it.
- The same keys changed `src/regex-dotnet`, `src/regex-perl`, `src/regex-sed` and `src/tar-gnu-weird`. Regenerated with `tools/apply.py --write`.
- The Mermaid CLI was missing. `npm ci --prefix lessons/book/diagrams` fixed it (untracked folder).
- Output notes such as `# committed total=...` stay literal. The programs print them.
