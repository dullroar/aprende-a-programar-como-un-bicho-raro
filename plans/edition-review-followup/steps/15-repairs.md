---
id: 15-repairs
status: pending
depends_on: [12b-deps-repin]
touches:
  - "src/javascript-events/README.md"
  - "translation/po/**/*.md.po"
  - "translation/exception-register.jsonl"
  - "lessons/**/*.md"
  - "docs/*.md"
  - "CASE-STUDY.md"
  - ".github/ISSUE_TEMPLATE/*.yml"
  - "plans/edition-review-followup/records/history.md"
  - "plans/edition-review-followup/records/branch.md"
  - "plans/edition-review-followup/records/events.md"
  - "plans/edition-review-followup/records/instructor-sent.md"
  - "plans/edition-review-followup/records/repairs.md"
  - "plans/edition-review-followup/steps/15-repairs.md"
lane: none
gate: test -s plans/edition-review-followup/records/repairs.md && test "$(grep -Ec '^\| R[1-6] \|' plans/edition-review-followup/records/repairs.md)" -eq 6 && ! grep -Eq 'para que la (invoque|llame) después' src/javascript-events/README.md && ! grep -Fq 'blob/main/' .github/ISSUE_TEMPLATE/revision-del-texto.yml && python3 plans/edition-review-followup/check_transcript.py && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast --since f780ee9b && python3 scripts/secret_guard.py --tracked && git diff --check
claimed_by: ""
claimed_at: ""
evidence: "2026-12-02: all six claims checked and correct; fixed. See records/repairs.md. Gate parts run: check_transcript ok, edition_checks E01-E20 ok, verify --fast --since f780ee9b ok (48 checks; needed npm ci in lessons/book/diagrams for the Mermaid CLI), secret_guard 0 findings, git diff --check clean."
---

# Repair the six defects that the independent check found

The closing check (step 14, an independent reviewer) found six defects in earlier deliverables on 2026-12-02 and refused to close. The plan manager checked repairs 1 and 6 against the files and accepts all six for repair. The reviewer's text is below, word for word. Check each claim against the files before you change anything. If a claim is wrong, do not change the file: give the evidence in the record.

Read first: `memory/po-edits-and-waivers.md`, `memory/anchors-and-links.md`, `translation/glossary.es.yaml` (entry `callback`), `plans/edition-review-followup/records/history.md`, `CASE-STUDY.md`, `plans/edition-review-followup/records/branch.md`.

## Rules for each repair

- **R1 (Events definition).** Edit through the PO of the Events README and regenerate. Use the timing-neutral definition that the chapter already gives. Keep *retrollamada* and its *callback* gloss (decision D3). Then find every copy of the two sentences (the lesson `lessons/lenguajes/javascript.md` and its generated blocks, guides, any other file) and bring it in line through its source: a PO for translated text, `BOOK_LANG=es python3 lessons/book/build.py --generate` for generated blocks. The instructor is reading revision `59517caad2ef24a5527f45dd8a292e31776f380d`. Add to `records/instructor-sent.md` the exact lines of the three reader texts that differ from that revision after this step, with the old and the new wording. Do not change the chapter or the concept guide.
- **R2, R3, R4 (measurements, batch outcome, costs).** Recompute each number yourself from the files that the reviewer names, with a command that you write in the record. Correct `records/history.md` first, then `CASE-STUDY.md` so that the two agree. Each number keeps its unit, scope, source and status (measured, estimated, unavailable). Do not add amounts whose overlap you cannot rule out. The full bill stays unknown.
- **R5 (migration sequence).** Correct the runbook in `records/branch.md` so that the candidate commit for `main` contains the workflow change, both workflows are proven at that exact commit before the switch, and the old ref and its protection stay for rollback. No remote action from this step.
- **R6 (issue-form link).** Use a link that follows the default branch (`blob/HEAD/`), so that it works before and after a change of the default branch. Check every other hosted link in the form and in `AYUDANOS-A-MEJORAR.md` for the same fault.

Write `records/repairs.md` with a table. One row for each repair, and the first cell is exactly `R1` to `R6` (the gate counts rows that start with `| R1 |` to `| R6 |`): the claim, what you verified and how, what changed (files), and the result. Do not rebuild the PDF or EPUB files: step 13 runs again after this step.

## The reviewer's findings (verbatim)


1. **Events definition, step 07.** README lines 147 and 197 define a callback with *para que la invoque después* or *para que la llame después*. The two English PO entries give no such definition. The glossary entry for `callback` explicitly allows a synchronous call and forbids a definition by delay. The chapter already gives a timing-neutral definition. Use it in the README PO and regenerate. This wording predates the review. D3 can stay in force while the owner waits for P28.
2. **Segment counts, steps 01 and 08.** There are 8,519 distinct ID strings, but 191 IDs occur in more than one file. For example, `s-bc9ccbb685ed-0000` occurs in both Forth READMEs. The translator selects a PO by file and an entry by ID. Grouping by `(file, segment_id)` gives 9,039 units and 1,133 repeat rows. The published 1,653 includes 520 first occurrences in other files. Taking the latest timestamp per file and ID gives 8,343 accepted and 696 marked for revision, with no conflicting status at the latest timestamp. These are ledger states. Correct the register, study and counting instructions before using them as evidence about the finished text.
3. **Batch outcome, steps 01 and 08.** The [source record](../../../translation/review-decisions-2026-11-24-openai-batch.md) assigns the dropped findings, mostly zero recall and weight 0.25 to the first run. Its resubmission section says all 17 retries returned text, no new findings were dropped and recall rose to 70–100%. The study puts the first-run results in the retry outcome and calls the juror weak without stating its recovery. Correct the chronology and scope in both documents.
4. **Cost coverage, steps 01 and 08.** The [driver checkpoint](../../../loop/STATE.md) reports USD 112.6405 through iteration 274. The [release report](../../../translation/releases/v4-es.0-rc1-report.md) rounds the same figure to USD 112.64 and excludes Codex costs. The [S4 table](../../../translation/part2/pilot-measurements.md) sums to USD 0.9722 and 131 seconds for iterations 416–419. It covers classification and review work with no localization run. The [pilot recall](../../../translation/reviews/pilot-recall.md) and [Part II recall](../../../translation/reviews/part2-recall.md) also report scoped spend. Include measured amounts with their units and limits. Count the repeated checkpoint once. Keep the full bill unknown and avoid adding figures with unverified overlap.
5. **Migration sequence, step 09.** [The runbook](branch.md) creates `main`, then targets the workflow change at `loop/es-v4`. No later action brings that change to `main`. A PDF dispatch on the original candidate and a context run on a different PR do not prove the two updated workflows on the commit that will become default. Specify how the candidate receives the workflow change. Verify both checks at that SHA before the switch. Keep the backup ref and protection in place for rollback.
6. **Issue-form backlink, step 12c.** The form directs readers to `blob/main/AYUDANOS-A-MEJORAR.md`. The remote has no such branch. E20 checks local invitation targets. It cannot prove this hosted link. Use a target that follows the default branch when the form and invitation land together, or make the stable branch an explicit prerequisite and verify the link before enabling the form.

## Resume notes

(none)
