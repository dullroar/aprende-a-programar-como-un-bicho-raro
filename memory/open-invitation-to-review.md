---
gist: "Read me when: you change review/editors/pendientes.md, you handle a review from the web (an issue or a pull request), or edit AYUDANOS-A-MEJORAR.md."
---

# The open invitation to review

## Fact

- The invitation is `AYUDANOS-A-MEJORAR.md` in the root. It is Spanish text that the edition writes. It has no English source. `tools/inventory.py` classes it as `owned`, like `CASE-STUDY.md`.
- It links to `review/editors/pendientes.md`. It holds an index of that list between the markers `<!-- INDICE-PENDIENTES:INICIO -->` and `<!-- INDICE-PENDIENTES:FIN -->`. The index has one line for each group heading that has questions: `- <heading>: P<first> a P<last>`.
- Edition check E20 compares the index with `pendientes.md`. If you add, move or rename a group or a question, update the index by hand. Run `python3 -I tools/edition_checks.py --only E20`. E20 also checks that each local link of the invitation has a target, and that `README.md` and `GUIA-DEL-REPO.md` link to it.
- The invitation names the Git commit of the reader texts and a date. When the reader texts change, update both. The commit is the one that `review/editors/eventos-v6.md` names, until a new assignment names another.
- The issue form is `.github/ISSUE_TEMPLATE/revision-del-texto.yml`. Its fields follow `review/editors/formato.md`.

## How to handle a web review

1. A pull request may add one new file in `review/inbox/` and nothing else. Merge it as a record. Do not merge an edit to book text from a review. The Spanish text comes from PO files and passes the gates.
2. An issue is a review item. Copy its content to a file in `review/inbox/` if it needs a record.
3. Give each item a public disposition: applied, kept with a reason, or sent to the owner. A change of a term across the edition needs a decision of the owner.
4. Apply a change through the PO files (see `po-edits-and-waivers.md`). Name a reviewer in the credit only if the reviewer asks for it.
5. The credit of the book names human review only for the parts that a person reviewed. Never write or imply more.
