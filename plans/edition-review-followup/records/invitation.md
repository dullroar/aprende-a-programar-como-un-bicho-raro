# Record: the open invitation to review (step 12c)

Date: 2026-12-02.

## What this step added

- `AYUDANOS-A-MEJORAR.md`: the invitation, in Spanish. It has six parts and one English line at the end.
- `.github/ISSUE_TEMPLATE/revision-del-texto.yml`: a Spanish issue form. Its fields follow `review/editors/formato.md`, plus an optional field for the question number.
- `review/inbox/README.md`: what the folder holds, the file name pattern and the rule about dispositions.
- One line in `review/editors/README.md` that points to the invitation.
- One sentence in the root `README.md` and one line in `GUIA-DEL-REPO.md`. Both use the target `AYUDANOS-A-MEJORAR.md`.
- `tools/inventory.py`: the invitation and the issue form are classed `owned`, like `CASE-STUDY.md`. The test is in `tools/test_inventory.py`.
- `tools/edition_checks.py`: the new check E20. The tests are in `tools/test_edition_checks.py`.
- `memory/open-invitation-to-review.md`: the note for the next maintainer. `memory/AGENTS.md` was rebuilt with `scripts/build_indexes.py`.

## Commit of the reader texts

`59517caad2ef24a5527f45dd8a292e31776f380d`, the commit that `review/editors/eventos-v6.md` names. `git diff` between that commit and the base of this step shows no change in the three reader texts, `pendientes.md` and `formato.md`. The invitation uses this commit and the date 2026-12-02.

## The check and its result

E20: the index between the two markers equals the group headings of `pendientes.md`, with the first and last question number of each group. Each local link of the invitation has a target. The invitation links to `pendientes.md`. `README.md` and `GUIA-DEL-REPO.md` link to the invitation.

- `python3 -I tools/test_edition_checks.py`: 38 tests, OK (1 skipped, as before). The tests include a failing case: an index that lacks a group. They also cover a wrong range, a wrong order, a link without a target, a missing marker and a README without the link.
- `python3 -I tools/edition_checks.py`: E01 to E20 ok.
- `python3 -I tools/test_inventory.py`: 19 tests, OK.

## Decisions where the step gave a choice

- Index format: `- <group heading>: P<first> a P<last>`. The group "Defectos de maquetación que ya conocemos" has no questions, so it has no line.
- Index order: the order of the groups in `pendientes.md`. E20 fails if the order differs.
- Tests of E20 build their trees in a temporary folder. Fixture folders under `tools/fixtures/` are outside `touches`. The tests that need a pass and a fail fixture for each check skip E20 (`TEMP_TREE_CHECKS`).
- The issue form link uses the public address of the repository from the locale catalog (`identity.repo_url`), because a relative link does not open the form.
- File name pattern for a pull request: `AAAA-MM-DD-alias-tema.md`, with `anonimo` as the alias for a reader who wants no name.
- The three questions that matter most now are P12, P25 and P28, as the step said.
- `translation/manifest.json` is not changed. It lists no owned file (`CASE-STUDY.md` is not in it), and the rebuild needs the English clone.
- `python3 tools/inventory.py --check` fails here because `translation/work/inventory.json` is untracked and absent in this worktree. This is not caused by this step. It is not in the gate.
- `verify --fast` needs the Mermaid CLI. I ran `npm ci` in `lessons/book/diagrams`. The folder `node_modules` is excluded from Git.
- Nothing was pushed, published or announced.
