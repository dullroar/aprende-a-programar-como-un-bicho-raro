---
id: 13-build
status: done
depends_on: [12b-deps-repin, 12c-invitation, 15-repairs]
touches:
  - "aprende-a-programar-como-un-bicho-raro.pdf"
  - "aprende-a-programar-como-un-bicho-raro.epub"
  - "aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf"
  - "aprende-a-programar-como-un-bicho-raro-guias-de-estudio.epub"
  - "programa-del-curso.pdf"
  - "programa-del-curso.epub"
  - "plans/edition-review-followup/records/artifacts.sha256"
  - "plans/edition-review-followup/records/build.md"
  - "plans/edition-review-followup/steps/13-build.md"
lane: none
gate: test "$(wc -l < plans/edition-review-followup/records/artifacts.sha256)" -eq 6 && diff -u <(git ls-files -- ':(top,glob)*.pdf' ':(top,glob)*.epub' | LC_ALL=C sort) <(cut -c67- plans/edition-review-followup/records/artifacts.sha256 | LC_ALL=C sort) && sha256sum -c plans/edition-review-followup/records/artifacts.sha256 && grep -Eq '^two-builds-match:[ ]yes$' plans/edition-review-followup/records/build.md && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast --since f780ee9b && git diff --check
claimed_by: claude sonnet
claimed_at: "2026-12-02T22:41:37Z"
evidence: gate passed 2026-12-02 (driver-verified)
---

# Verify and rebuild the three local publications

Use the current `.github/workflows/pdf-release-gate.yml` commands locally. Set `BOOK_LANG=es`. Run the three source checks, editorial tests, Mermaid render check and PDF lint fixtures. Build the book, guides and course with each builder's `--release --artifacts-dir` in two distinct, empty scratch directories. Both passes must produce three PDFs and three EPUBs. Compare each pair by SHA-256 before copying the products to the root. Use the current `lessons/programa-del-curso/build.py` path. Keep edition metadata, identifiers and version consistent with the current v6 edition.

Record exact commands, versions, both build results, PDF lint results and a visual check of the changed chapter, guide and transcript in `records/build.md`. Write `two-builds-match: yes` only after all six pairs match. Write the six root file hashes in standard sha256sum format to `records/artifacts.sha256`. If a generated Markdown source is stale, identify the owning content step and repair the cause before retrying. Do not upload or tag a release.

## Notes from the plan manager (2026-12-02)

The owner sent the instructor assignment on 2026-12-02. The response may take days or longer. The owner decided that the plan continues without it. This build therefore runs after step `12b-deps-repin` and before steps 11 and 12. Say in `records/build.md` that the build precedes the instructor review. If step 12 later changes text, the plan manager schedules a new build.

- Second run (2026-12-02): the first build passed, then the closing check found six defects. Step `15-repairs` changed the Events README and its copies. Build again from the repaired text, with two fresh scratch directories, and replace `records/build.md` and `records/artifacts.sha256`. Keep one line in the record that says this is the second build and why.

## Resume notes

Second build done on 2026-12-02, from the text repaired by step 15. See `records/build.md`. Both build passes match for all six files.
