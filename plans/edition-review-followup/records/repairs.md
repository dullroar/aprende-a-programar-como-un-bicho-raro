# Repairs after the closing check

Date: 2026-12-02. Step: 15-repairs. The reviewer of step 14 found six defects. This table gives the claim, the check, the change and the result for each.

| Repair | Claim | Verified how | Changed files | Result |
| --- | --- | --- | --- | --- |
| R1 | README lines 147 and 197 define a callback by delay ("para que la invoque/llame después"). The English PO entries have no such definition. | Read both lines and both English `msgid` entries in `translation/po/src/javascript-events/README.md.po`: the English gives no definition. The glossary entry `callback` says a callback may run at once and never to define it by an event or a delay. Searched all tracked text for the two sentences with `Grep` on "Cuando los errores importan" and "hacia quien lo llamó": only the README and its PO hold them. `lessons/lenguajes/javascript.md` has no copy (it names a "retrollamada programada" and does not define the term). The chapter and the concept guide stay as they are. | `src/javascript-events/README.md`, `translation/po/src/javascript-events/README.md.po` (the same two edits in both, so the PO and the file agree). New wording: "una función que se entrega a otro código, que decide cuándo la llama". The term *retrollamada* with its *callback* gloss stays (D3). The exact old and new lines are in `records/instructor-sent.md`. | Claim correct. Fixed. The gate bans the old phrases in the README. |
| R2 | 8,519 distinct IDs, but 191 IDs occur in more than one file. Units are `(file, segment_id)`: 9,039 units and 1,133 repeat rows. The old 1,653 counts 520 first occurrences in other files. The latest row for each unit gives 8,343 `accepted` and 696 `needs-revision`, with no conflict at the latest `ts`. | Recomputed with the command below. All five numbers match the claim. | `records/history.md`, `CASE-STUDY.md` (first `history.md`, then the study, so the two agree). Rows, units, repeats and latest states now carry unit, scope and status. The text says that these are ledger states, not evidence about the finished text. | Claim correct. Fixed. |
| R3 | The weak result (weight 0.25, mostly zero recall, about 300 dropped findings) belongs to the first run. The resubmission of the 17 requests returned text for all 17, dropped no new findings and had recall of 70 % to 100 %. | Read `translation/review-decisions-2026-11-24-openai-batch.md`, sections "Quality of the run" and "Resubmission of the 17 empty requests". The record does not say that the weight changed afterward. | `records/history.md` (failure 2, evidence section), `CASE-STUDY.md` (batch row, failure 2, section 6). The chronology and scope are now stated. | Claim correct. Fixed. |
| R4 | The checkpoint (USD 112.6405, through iteration 274) and the release report (USD 112.64) are one figure. The S4 table sums to USD 0.9722 and 131 s for iterations 416 to 419, with no localization run. The two recall reports give scoped spend. The full bill is unknown. | Read `loop/STATE.md`, the release report, `translation/part2/pilot-measurements.md`, `translation/reviews/pilot-recall.md` (USD 1.87) and `translation/reviews/part2-recall.md` (USD 3.53). Sum of S4: 0.2397 + 0.1981 + 0.2816 + 0.2528 = 0.9722. Seconds: 37 + 25 + 27 + 42 = 131. | `records/history.md` (four new rows), `CASE-STUDY.md` (cost rows, limits, "Costs we cannot reconstruct"). The checkpoint figure is counted once. The recall spends are marked scoped, with overlap not ruled out. No total is given. | Claim correct. Fixed. The full bill stays unknown. |
| R5 | The runbook creates `main` and then targets the workflow change at `loop/es-v4`. Nothing brings the change to `main`. Runs on other commits do not prove the commit that becomes default. | Read `records/branch.md`, ordered actions 1 to 3. The claim holds: action 2 changed the workflows on a PR to `loop/es-v4` after `main` existed, and no action moved it to `main`. | `records/branch.md`: action 1 now merges the workflow change first and fixes the final candidate SHA. Action 2 creates `main` at that exact SHA. Action 3 checks `headSha` of both runs against it before the switch. A new prerequisite keeps `loop/es-v4` and its protection for rollback. The rollback line names step 1. No remote action was taken. | Claim correct. Fixed in the runbook only. |
| R6 | The issue form links to `blob/main/AYUDANOS-A-MEJORAR.md`, and the remote has no `main`. | Read the form. `git ls-remote --symref origin HEAD` in step 09 shows HEAD = `loop/es-v4` and no `main`. Listed every hosted link in the form and in `AYUDANOS-A-MEJORAR.md` with `grep -o 'https://github.com[^) ]*'`: one `blob/main/` link in the form, and one `issues/new?template=revision-del-texto.yml` link in the invitation. | `.github/ISSUE_TEMPLATE/revision-del-texto.yml`: `blob/main/` is now `blob/HEAD/`, which follows the default branch before and after a change. The invitation link has no branch in it. GitHub reads an issue form from the default branch, so the form must be on the default branch for that link to work. That is true when the form and the invitation land together. | Claim correct. Fixed. |

## Commands for R2

Run from the repository root.

```
python3 -I -c "
import json,collections as C
rows=[json.loads(l) for l in open('translation/ledger/v4-es.0-rc1.jsonl')]
ids=set(r['segment_id'] for r in rows)
units=set((r['file'],r['segment_id']) for r in rows)
f=C.defaultdict(set)
for r in rows: f[r['segment_id']].add(r['file'])
lat={}
for r in rows:
    k=(r['file'],r['segment_id'])
    if k not in lat or r['ts']>lat[k]['ts']: lat[k]=r
print(len(rows),len(ids),len(units),len(rows)-len(units),sum(1 for v in f.values() if len(v)>1),len(rows)-len(ids),len(units)-len(ids))
print(C.Counter(r['status'] for r in lat.values()))
"
```

Output on 2026-12-02: rows 10172, IDs 8519, units 9039, repeat rows 1133, IDs in more than one file 191, old repeat figure 1653, first occurrences in other files 520. Latest status: `accepted` 8343, `needs-revision` 696. A second check found no unit with two statuses at its latest `ts`.

## Not done here

- The PDF and EPUB files are not rebuilt. Step 13 runs again after this step.
- No remote action. The runbook of R5 is for the owner.
