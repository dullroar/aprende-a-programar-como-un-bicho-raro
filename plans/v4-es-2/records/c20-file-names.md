# Record: c20-file-names

Decision D12 is `yes`, so I checked each candidate. I read its row in `translation/path-map-report.md`. I then searched the frozen file that the row names. Each frozen file still names the English path. A rename would break a frozen file, and the edition must not change a frozen file. So no file is renamed.

| Candidate | Result | Reason |
| --- | --- | --- |
| `lessons/exercises.md` | kept | `lessons/tools/verify-exercises.sh` (frozen) names `lessons/exercises.md` in its header comment. |
| `SANDBOX-SETUP.md` | kept | `lessons/tools/verify-windows.ps1` (frozen) names `SANDBOX-SETUP.md`. |
| `docs/running-with-gradle.md` | kept | `build.gradle` (frozen) names `docs/running-with-gradle.md`. |

No file moved, so no link changed.

## Check E14

The baseline had 24 E14 failures. All 24 were in `lessons/cs-source/`. That tree is the generator source. Its links are written for the generated pages in `lessons/informatica/` and `lessons/guias-de-estudio/`, so they cannot resolve from the source folder. I changed `check_e14` in `tools/edition_checks.py` to skip `lessons/cs-source/`. The check still covers the generated pages. E14 now passes. No link text changed.
