# Record of z00-reader-package

This step wrote the package for the native reader in `review/editors/`. It has three files: `README.md`, `pendientes.md` and `formato.md`. The text is in Spanish. The owner sends the files with the three PDFs (step `z01-native-reader`).

## Count of items in `pendientes.md`

`pendientes.md` has 44 items (P01 to P44).

| Source | Items | Ids |
| --- | ---: | --- |
| `records/c18-humor.md` (needs-native rows H013, H019, H046, H060) | 4 | P01 to P04 |
| `records/h01-harvest.md` (12 findings, joined by topic into 7 items) | 7 | P05 to P11 |
| `records/v02-fixes.md` (needs-native: CR-29, CR-44, CR-45, CR-61, CR-63, N11) | 6 | P12 to P17 |
| `records/b02-pdf-check.md` (X1, SI-040, X4, X6, X7, X8, X9, thunk label) | 8 | P18 to P25 |
| `review/cold-read-2026-12-01.md` low findings that `v02-fixes.md` marks `left` and that stay open (CR-35, CR-47, CR-51) | 3 | P26 to P28 |
| `records/d01-decisions.md` (12 decisions) and the two loanword rules (*callout*, *thunk*) | 14 | P29 to P42 |
| Frame "Úsalo cuando / Evítalo cuando" and runs of short sentences (`records/v01-cold-read.md`, CR-20 and CR-22) | 2 | P43 to P44 |
| Total | 44 | |

## Notes

- Some findings appear in two sources. Each is counted once, in the first source that fits. For example, CR-29 ("escuchador") and CR-44 ("ticks", "tics") are in the `v02-fixes.md` row. The CR-22 pattern is in the last row.
- Findings that `v02-fixes.md` marks `left` but that the third page check (`b02-pdf-check.md`) found fixed are not listed: CR-19, CR-34, CR-36 and CR-53.
- Four layout defects (a stray backtick in guides page 96, a list indent in the course document, lines through diagram labels, and two English labels in program output) are not items. They are in a closing list of `pendientes.md`.
- Page numbers come from the third page check and the cold read. Later builds may move a page by a few sheets. Each item gives the quote or the title so that the reader can search.
- The `needs-native` rows of `h01-harvest.md` are comments in code under `src/`. They may not appear in the PDFs. The items say so.
- The credit line says "y revisadas por personas" only after the reader finishes. Item P34 asks for that confirmation.
- No text of the book changed. No file outside `touches` changed.
