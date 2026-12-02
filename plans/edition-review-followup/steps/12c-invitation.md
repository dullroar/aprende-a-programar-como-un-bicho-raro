---
id: 12c-invitation
status: pending
depends_on: [10-reader-packet]
touches:
  - "AYUDANOS-A-MEJORAR.md"
  - "README.md"
  - "GUIA-DEL-REPO.md"
  - ".github/ISSUE_TEMPLATE/*.yml"
  - "review/editors/README.md"
  - "review/inbox/README.md"
  - "tools/inventory.py"
  - "tools/test_inventory.py"
  - "tools/edition_checks.py"
  - "tools/test_edition_checks.py"
  - "translation/manifest.json"
  - "memory/**"
  - "plans/edition-review-followup/records/invitation.md"
  - "plans/edition-review-followup/steps/12c-invitation.md"
lane: none
gate: test -s AYUDANOS-A-MEJORAR.md && grep -Fq '(AYUDANOS-A-MEJORAR.md)' README.md && grep -Fq '(AYUDANOS-A-MEJORAR.md)' GUIA-DEL-REPO.md && test -n "$(git ls-files -- ':(top,glob).github/ISSUE_TEMPLATE/*.yml')" && grep -Fq 'review/editors/pendientes.md' AYUDANOS-A-MEJORAR.md && grep -Fq 'review/inbox/' AYUDANOS-A-MEJORAR.md && test -s plans/edition-review-followup/records/invitation.md && python3 -I tools/test_edition_checks.py && python3 -I tools/edition_checks.py && python3 -I tools/lock_code.py --verify && python3 -I tools/verify.py --fast --since f780ee9b && python3 scripts/check_context.py && python3 scripts/secret_guard.py --tracked && git diff --check
claimed_by: ""
claimed_at: ""
evidence: "2026-12-02: gate passes. See plans/edition-review-followup/records/invitation.md (E20 and its tests, edition_checks, lock_code, verify --fast --since f780ee9b, check_context, secret_guard)."
---

# Write an open invitation to review the Spanish edition

The owner decided on 2026-12-02 to invite any Spanish-speaking reader on the web to review this edition. The repository is public. Write the invitation in the root, in Spanish (es-419, "tú", the voice of the edition), with the file name `AYUDANOS-A-MEJORAR.md`. The file name has no accent. The title inside the file is correct Spanish ("Ayúdanos a mejorar").

Read first: `review/editors/README.md`, `review/editors/formato.md`, `review/editors/pendientes.md`, `review/editors/eventos-v6.md`, `memory/edition-authored-files.md`, `memory/inventory-and-verify-gates.md`, `memory/edition-wording-rules.md`.

## What the invitation says

Keep it short. A reader decides in one minute whether to help.

1. **The honest state.** AI models made this translation from the English book. Tools check it. No native Spanish speaker has reviewed it yet. Say this in plain words. Never write or imply that a person reviewed any part.
2. **What helps.** A sentence that sounds translated, a wrong or awkward term, a technical error, a joke that fails, a gloss that is missing. A reader can review one page. "This reads well" is also a useful answer.
3. **The open questions at this revision.** Give the date and the full commit of the texts (use the commit that `review/editors/eventos-v6.md` names, or HEAD of this step's base if you can show that the reader texts are the same). Link to `review/editors/pendientes.md` for the full list of questions. Print a short index of that list between two HTML comment markers: one line per group heading of `pendientes.md`, with the range of question numbers. Name the three questions that matter most now (P12, P25, P28) in one sentence each. Do not copy the questions themselves.
4. **Two ways to send a review.**
   - An issue (the main way). Add a Spanish issue form in `.github/ISSUE_TEMPLATE/` with the fields of `formato.md`: the text and place, the exact quotation, the type of problem, the proposed wording or "sin cambio". Add one optional field for the question number.
   - A pull request that adds one new file in `review/inbox/` and changes nothing else. Give the file name pattern (date, a short handle or "anonimo", a topic) and say that the format of `formato.md` applies.
5. **What happens to a review.** The maintainers merge a review file as a record. They do not merge direct edits to the book text from a review, because the Spanish text is built from PO files and passes the gates. Each item gets a public disposition: applied, kept with a reason, or sent to the owner for a decision. A change of a term across the whole edition needs a decision of the owner.
6. **Credit, personal data and licence.** The reviewer chooses to be named or not. No personal data is required. The credit of the book names human review only for the parts that a person reviewed. A review that someone sends is under the licence of the repository (see `LICENSE`).

Add one short line in English at the end for a reader who lands here without Spanish: what the file is, and that reviews in Spanish are welcome.

## The rest of the change

- Link the invitation from the root `README.md` (the edition writes this file directly; one sentence near the front, after the paragraph about the edition) and from `GUIA-DEL-REPO.md`, both with the relative target `AYUDANOS-A-MEJORAR.md`.
- `review/inbox/README.md`: say in Spanish what the folder holds, the file name pattern, and the rule about dispositions. Add one line to `review/editors/README.md` that points to the invitation.
- The new files have no English source. Class them in `tools/inventory.py` the way `CASE-STUDY.md` and `GUIA-DEL-REPO.md` are classed, so that `verify` and the code lock accept them. Add or update the test. If a derived list must be rebuilt for the new files, rebuild it with its tool.
- Add one edition check to `tools/edition_checks.py`, with tests in `tools/test_edition_checks.py`: the index between the markers in `AYUDANOS-A-MEJORAR.md` equals the group headings and question ranges of `review/editors/pendientes.md`, and both link targets exist. The test must include a failing case (an index that lacks a group).
- Add a memory note for the next maintainer: where the invitation is, that its index follows `pendientes.md`, and how a web review is handled. Follow the format of the files in `memory/`.
- `records/invitation.md`: what you added, the commit of the reader texts, the check and its test result, and one line per decision that you made where this step gave a choice.

## Do not change

- Files outside `touches`. The `gate` command. The book text, a PO file, a locked program, the pin.
- Nothing is published or announced from this step. The owner decides when the branch is merged.

## Resume notes

(none)
