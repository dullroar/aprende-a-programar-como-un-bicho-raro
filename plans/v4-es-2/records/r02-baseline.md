# Baseline of the edition checks (step r02)

Date: 2026-11-30. Tree: the branch of step r02, before any content step.
Command: `python3 -I tools/edition_checks.py --summary`.

Every check fails today. That is correct: the checks were written to catch the findings of the review. The content steps make them pass. Step `c21` adds the tool to `scripts/verify_fast.sh` when all 14 pass.

| Check | Failures | Finding | Content step that clears it |
| --- | --- | --- | --- |
| E01 | 20 | F01 (English generated block in AWK; English headings in `CONTRIBUTING.md` and the README) | c01, c21 |
| E02 | 2 | F02 (README links to `curriculum.pdf` and `curriculum.epub`) | c03 |
| E03 | 6 | F02 (English PDFs and EPUBs tracked in the root) | c04 |
| E04 | 3 | F04 (introduction step names and the "Cómo ... cada programa" heading) | c06, c07 |
| E05 | 13 | F08 (recurring headings with several forms) | c07 |
| E06 | 286 | F08, F09, F11, F16, F17 (banned forms of `translation/edition-terms.yaml`) | c06 to c18 |
| E07 | 6 | F05 (subtitle with four forms) | c02 |
| E08 | 4 | F05 (English title missing; title page lacks the marks) | c02 |
| E09 | 165 | F03 (English card categories in prose and in the guides) | c09, c10, c11 |
| E10 | 75 | F14 (decision labels in Mermaid edges) | c12 |
| E11 | 488 | F12 (links to English Wikipedia and MDN without "en inglés") | c14 |
| E12 | 10 | F15 (English thousands comma) | c16 |
| E13 | 1 | F16 (English comment in example code) | c17 |
| E14 | 24 | F02, F13 (local links with no target file) | c03, c15, c20 |

Notes for the content steps:

- E06 counts each banned form on each line. One line can give more than one failure.
- E09 allows a line only if `translation/category-english-allow.txt` lists it as `path:line-text`. The file is empty today. Add the output lines of the 10 frozen families when step c09 reaches them.
- E10 has a small allow list in the tool (`E10_LITERAL_ALLOW`). E13 has one too (`E13_ALLOW`). Each row needs a reason.
- E11 fails everywhere until step c14. Do not add an exception before that step.
