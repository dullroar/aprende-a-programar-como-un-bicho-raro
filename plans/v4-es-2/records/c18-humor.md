# Record: c18-humor

## Decided items (D10, approved 2026-11-30)

| Item | Result |
| --- | --- |
| a. "Contempla el engendro" | Applied in 21 lesson headings, in the PO files, and in the five-step table of `lessons/introduccion.md`. |
| b. "Haz esto en producción y te despiden" | Already applied by step c06. No old form remains. |
| c. "SQLite es pura plomería." | Applied in `src/tar-gnu/README.md`. |
| d. "Letra chica, pero honesta" | Applied in the C# lesson and in `src/regex-dotnet/README.md`. |
| e. "Pst, oye, tú" | Applied in `README.md` and in its PO record. |

The text came from the PO files, applied with `tools/apply.py`. Then `anchors.py --generate`, `apply.py --relink --write` and `anchors.py --check` ran. No link used the old anchors.
The phrase "Letra pequeña" stays in `CONTRIBUTING.md`. It is a quoted bad example, not the heading.

## Register review (175 rows)

| Status | Count |
| --- | --- |
| literal-ok | 159 |
| transcreated | 12 |
| needs-native | 4 |

The register and the text disagreed in 10 rows. The cause: the rows H089, H090, H097, H113, H119, H124 and H167 still held the old term "función de devolución de llamada". The text uses "retrollamada" (step c08). The rows H002, H012 and H044 held the old wording of the decided items. All 10 rows now match the text.

### Rows for the native reader (step z01)

| Row | Problem | Proposal | Back-translation |
| --- | --- | --- | --- |
| H013 | "¿Cómo es posible siquiera?" may sound stiff. | ¿Cómo diablos es posible? | How on earth is that possible? |
| H019 | "Un bucle hecho de reescaneo" is a calque of "rescanning". | Un bucle hecho de relecturas | A loop made of rereadings |
| H046 | "Ponerlo en marcha" loses "brings it to life". | Un `INSERT` de la tarjeta 1 lo hace cobrar vida: | One INSERT of card 1 makes it come to life: |
| H060 | "Deja escapar" may mean the opposite of "never gives up on". | Microsoft nunca abandona una idea. | Microsoft never abandons an idea. |

No joke was rewritten in this step.

## Glossary term "plumbing" (old finding in touched files, plan rule 10)

Item c makes "plomería" the right word for "plumbing". The glossary row `plumbing` said "cómo viaja el dato" and banned "plomería". It now says "plomería" and bans "cómo viaja el dato". Check I7 then reported the old form in five files. These now say "plomería": `lessons/languages/haskell.md`, `src/haskell/README.md`, `src/m4/README.md`, `src/apl/README.md` (one heading, so the anchors were regenerated) and the m4 study guide. No link used the old heading.

## Tool changes

- `tools/humor_register.py`: new statuses `literal-ok` and `needs-native`. A row with status `pending` now fails the check. A `transcreated` or `needs-native` row must have a `reviewer_note`.
- `tools/invariants.py` (I15): accepts the two new statuses.
- `tools/test_humor_register.py`: five new tests. `test_invariants.py` and `test_humor_register.py` pass.

## Check E06

`python3 -I tools/edition_checks.py --only E04,E05,E06` reports E04, E05 and E06 ok.

## Known limit of this sandbox

`python3 -I tools/verify.py --fast` reports check I23 ("Mermaid CLI is not installed") for each touched file that has a diagram. The renderer is not installed here, and the diagrams did not change. No other check fails.
