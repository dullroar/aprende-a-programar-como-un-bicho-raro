# c11-exercises-verify record

verifier: `bash lessons/tools/verify-exercises.sh` (Docker available, full run, 2026-12-01) with the patched scripts: 110 passed, 2 failed (B17a, B17b). After a second fix, `bash lessons/tools/verify-exercises.sh B17` gives 4 passed, 0 failed. Result with the patch: 112 passed, 0 failed.

The patch is committed by step `k04-edition-code-patches` as a declared edition patch (see `plans/v4-es-2/records/k04-edition-code-patches.md`). The section "Blocked: the code lock" below is the history that led to it.

## Verifier defects and the patch

The verifier matches English category names. 30 families print Spanish names, so it fails on them.

- `lessons/tools/check-demo.sh`: one variable, `cats`, accepts the English and the Spanish names.
- `lessons/tools/verify-exercises.sh`: the variables `C_MEET`, `C_CODE`, `C_DEBUG`, `C_LEARN` and `CATS` hold the names in one place. Each pattern uses them.
- `lessons/tools/verify-exercises.sh`, B17: the row counter `^[A-Z][a-z]*<TAB>` does not match `Programación` or `Depuración`. The patch uses `^[^#<TAB>][^<TAB>]*<TAB>[0-9]`. This is the cause of B17a and B17b.
- The patch now lives at `translation/edition-code-patches/verifier-categories.patch` (step `k04`).

## Blocked: the code lock

The pre-commit hook (`tools/lock_code.py --check-staged`) rejected the patch, even with `lessons/tools` set to `localizing` in `translation/localization-scope.yaml` and the hashes written with `--write-localized`:

```
CHANGED  lessons/tools/check-demo.sh (UNMAPPED: no identifier-map or code PO entry)
CHANGED  lessons/tools/verify-exercises.sh (UNMAPPED: no identifier-map or code PO entry)
```

The only sanctioned editor of a locked file is `tools/loc_apply.py`. For these lines it allows only a whole-line `C` edit where each English category word maps one to one to its Spanish word. This does not fit the decision:

1. The decision needs a pattern that accepts both languages (10 frozen families print English). A `C` edit cannot add an alternative.
2. The patch adds variable lines. A `C` edit keeps the line count.
3. The patterns are strings of class `format-or-template`. `loc_apply` changes only display strings.

I did not add a dummy code PO entry to pass the hook, and I did not bypass the hook. The scope file and `translation/localized-code.sha256` are back at their old state (`lessons/tools` stays `frozen`).

Options for the operator:

- (a) Extend `tools/loc_apply.py` with a new, narrow edit kind for the category alternation, then apply the patch through it. This is the clean way. It needs an owner decision, because it widens what the lock allows.
- (b) Accept that the verifier tests only the frozen families, and use another check for the localized families.
- (c) Lock `lessons/tools` as `never` and write the Spanish-aware verifier in a new file outside the lock list (for example `scripts/`), and leave the two old scripts unchanged.

## E09

- Allowed (frozen families, prose that names the English output): `src/JavaChallenge1/README.md` lines 27 and 28, `src/regex-dotnet/README.md` line 82. They are in `translation/category-english-allow.txt`.
- `src/find-posix/README.md:139` said "la quinta tarjeta vuelve a ser Meetings". `find-posix` prints `Reuniones`. Fix: the file is now in `translation/part2/category-localized-prose.txt`, and `tools/apply.py` (`_AGAIN_RE`) also rewrites a word after "vuelve a ser" when it closes a parenthesis. The README is regenerated with `python3 -I tools/apply.py src/find-posix/README.md --write`. Only line 139 changed.
- `python3 -I tools/edition_checks.py --only E09` passes.

## Exercises with output

`lessons/respuestas.md` already had the Spanish words in every sample (16 lines). It is unchanged.
`lessons/exercises.md` had English words in 13 lines of the acceptance text. They name the output of localized families. `lessons/exercises.md` is now in `translation/part2/category-localized-prose.txt` and `python3 -I tools/apply.py lessons/exercises.md --write` rewrote the 13 lines. No fact, number or condition changed.

| Entry | Family status | What changed |
| --- | --- | --- |
| A1 baseline rows | cobol-weird, forth-weird, regex-sed localized; regex-dotnet frozen | nothing in the text; the patched verifier passes all four |
| B11 m4 (line 211) | m4 localized | `Meetings 19`, `Coding 13`, `Debugging 16` became Spanish |
| B13 AWK (lines 240-241) | awk-weird localized | `Meetings`, `Coding`, `Debugging` became Spanish |
| B14 find (lines 262-264) | find-posix localized | same; also the "fifth card" sentence |
| B16 tar (lines 288-289) | tar-gnu localized | `Meetings`, `Coding`, `Debugging`, `Learning` became Spanish |
| B17 tar weird (line 297) | tar-gnu-weird localized | same |
| B18 ed (lines 317, 323) | ed-weird localized | same |
| B19 Ex (line 343) | ex-weird localized | same |
| B20 JavaScript (line 357) | javascript localized | same |
| B21 JavaScript (line 383) | javascript-weird localized | same |
| B1-B10, B12, B15, B22, C, D | per family | no category word in the text; the patched verifier passes |

## Open items, not blocking

- `lessons/respuestas.md` A1 sample has a code line with an English comment: `<- crossing card: the total before it was 34, which is <= 40`. It sits inside a code fence. The owner may translate it.
- `verify.py --fast` renders Mermaid diagrams for `src/find-posix/README.md`. It needs `mmdc` on `PATH` and a Chromium. Without `mmdc` it fails with I23. Do not put `node_modules` inside `lessons/book/diagrams`: `tools/test_apply.py` then scans it and fails. In this session `mmdc` 12.2.0 was installed outside the repository (`npm install -g --prefix <dir>`), and `PATH` pointed to it. With it, `verify.py --fast` passes.
- `python3 -I tools/code_inventory.py --check` reports two problems that this step did not cause: the `.pyc` file of `lessons/book` and `src/awk/timecards.awk`.
