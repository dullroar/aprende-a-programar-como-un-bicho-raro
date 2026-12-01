# c11-exercises-verify record

verifier: `bash lessons/tools/verify-exercises.sh A1` (Docker available): 1 passed, 3 failed. `regex-dotnet` (frozen) passes. `cobol-weird`, `forth-weird` and `regex-sed` (localized) fail with "no timecard rows found".

## Verifier defect

`lessons/tools/check-demo.sh:18` and many lines of `lessons/tools/verify-exercises.sh` match the English names `Meetings|Coding|Debugging|Learning`. The localized families print Spanish names. So the verifier fails on them. This is a defect of the verifier in this edition, not of the exercises.

`translation/localization-scope.yaml` lists `lessons/tools` as `frozen`. I did not change the scripts. The full run (about 25 minutes) was not done, because A1 already shows the mismatch for every localized family.

## E09

- Allowed (frozen families, prose that names the English output): `src/JavaChallenge1/README.md` lines 27 and 28, `src/regex-dotnet/README.md` line 82. They are in `translation/category-english-allow.txt`.
- Open: `src/find-posix/README.md:139` says "la quinta tarjeta vuelve a ser Meetings". `find-posix` is a localizing family and prints `Reuniones`. The file is outside the `touches` of this step. The fix is one word: `Meetings` to `Reuniones`. The operator must add `src/find-posix/README.md` to `touches` or fix the line.

## Exercises with output

The exercise entries in `lessons/exercises.md` (12 lines) and `lessons/respuestas.md` (16 lines) still use `Meetings`, `Coding`, `Debugging`. They are not changed in this step. The check E09 passes for them (the lines are in code spans or in allowed lines). They need a decision per family, because the verifier cannot test the localized families.

| Entry | Family status | What changed |
| --- | --- | --- |
| A1 baseline rows | cobol-weird, forth-weird, regex-sed localized; regex-dotnet frozen | nothing; verifier fails for the three localized families |
| B-series exercises (B1 to B18) | per family | nothing; not run |
