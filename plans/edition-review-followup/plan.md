---
gist: "Read me when: you act on the December v6 review of Spanish terminology, README comments, JavaScript Events, native review, branch naming and the production case study."
---

# Follow up on the Spanish v6 review

Start point: `f780ee9b`. The book metadata says v6. Use the English commit in `translation/source.json` for PO and code comparisons. The edition label in that file serves a different purpose. The review sampled GitHub. Check the current checkout before accepting a finding.

| Review finding | Decision for this run | Evidence to start with |
| --- | --- | --- |
| *retrollamada* sounds awkward | Keep D3 and the first-use *callback* gloss during editing. Ask a native instructor about this choice in context. A change across the edition needs an explicit new decision. | `translation/glossary.es.yaml`, `plans/v4-es-2/records/d01-decisions.md`, reader question P28 |
| *oyentes de eventos* repeats | Use the approved short form *oyente* once the referent is clear. Keep the full term and first-use gloss where they teach the concept. | JavaScript Events README, glossary entry `listener`, questions P12 and P25 |
| English comments in README fences | Check the root and all 40 entry READMEs. Translate instructions written for the reader. Keep executable tokens, quoted source, and emitted lines faithful. | The root directory tree already has Spanish comments. The Events README still says `# run the demo` after a command. |
| English output with Spanish data | Show the real output. Explain in Spanish why the labels and category values differ. Check the transcript against a run. | Events README, `timecards.mjs`, `translation/part2/reports/F2-javascript-events-categories.md` |
| English JS comments, names and events | Translate explanatory comments through the code PO. Trace internal names, exports, Node APIs, event strings, tests and diagrams before proposing a rename. Use the approved identifier map for a single private-name pilot if usage and sandbox tests show it is safe. Record a reason for each retained class. | `translation/part2/reports/S5-fam-javascript-events.md`, `translation/localization-scope.yaml`, `src/javascript-events/check.mjs` |
| Versioned default branch | Check what is local and what GitHub reports. Give the owner a migration sequence if the versioned default is still in use. | `.github/workflows/{context,pdf-release-gate}.yml`, root AGENTS.md, `loop/push-backup.sh` |
| Instructor review | Reuse `review/editors/` for one chapter and its matching guide. Receipt of feedback and a record that a package was sent are distinct events. | `plans/v4-es-2/steps/z01-native-reader.md`, `review/editors/pendientes.md` |
| Document the production process and economics | Capture evidence early. Write a stand-alone `CASE-STUDY.md` for practitioners. Trace measured work, failures and missing data. | Git history, release and pilot reports, `translation/routing.md`, available aggregate usage records |

## Work order

| Step | Deliverable | Requires |
| --- | --- | --- |
| [01](steps/01-history.md) | Source and measurement register for the case study | — |
| [02](steps/02-js-code.md) | JS comment fixes, behavior proof and identifier decision | — |
| [03](steps/03-fences-a.md), [04](steps/04-fences-b.md), [05](steps/05-fences-c.md), [06](steps/06-fences-d.md) | Four batches of ten entry READMEs. The first also checks the root. | 02, then one batch at a time |
| [07](steps/07-event-prose.md) | Event terminology and truthful transcript | 02, 06 |
| [08](steps/08-case-study.md) | Production case study and link from the repository guide | 01 |
| [09](steps/09-branch.md) | Branch assessment and owner runbook | — |
| [10](steps/10-reader-packet.md) | Revision-specific chapter and guide assignment | 07 |
| [11](steps/11-instructor.md) | Sanitized response from a native CS instructor | 10, operator |
| [12](steps/12-resolve-feedback.md) | Local fixes and a disposition for each instructor finding | 11 |
| [12c](steps/12c-invitation.md) | Open invitation to review, `AYUDANOS-A-MEJORAR.md`, with an issue form (owner decision, 2026-12-02) | 10 |
| [12b](steps/12b-deps-repin.md) | Dependabot fixes taken from the English book by moving the pin (owner decision, 2026-12-02) | 12c, English change merged |
| [13](steps/13-build.md) | Two matching builds of the three publications | 12b, 12c |
| [15](steps/15-repairs.md) | Repairs of the six defects from the first closing check; step 13 then builds again | first run of 13 |
| [14](steps/14-close.md) | Independent check of review coverage and case-study claims | 08, 09, 13 |

The JS source step precedes the batches because the driver treats their source globs as overlapping. The shared comment dictionary applies to every translated fence. Only one README batch may write it at a time. All four use the rules below. Historical research can overlap the edits. The final review uses Codex on the standard Sonnet run. If a substitute writes the edits, select a different reviewer before launch. Writing steps use the runner's selected agent. Step 14 explicitly selects Codex for an independent review of Sonnet's work. The operator step uses the driver's human gate. `loop.yaml` selects Sonnet for both Claude tiers and limits retries.

Change of 2026-12-02: the owner sent the instructor assignment and decided that the plan continues without the response. Steps 11 and 12 stay pending and run when it arrives. The build and the closing check run first. If step 12 changes text, the publications are built again.

## Working rules

- For a README batch, inspect each fenced block. Separate commentary from commands, shebangs, strings, data, copied source and terminal output. A leading `#` can be program output. Compare with the producer before changing it. Add exact, reversible teaching-comment translations to `translation/fence-comments.json`. Check every use of each new mapping across the corpus before accepting it. Never let the global mapping translate part of a command, string or trace.
- Read `memory/po-edits-and-waivers.md` and `memory/anchors-and-links.md`. Regenerate from the pinned English text and the existing PO. Edit the authored root README directly if necessary. For generated lesson text, regenerate from the README or chapter source and sync exact copies in guides. A batch may update other rendered files only when its exact mapping changes them. Record the propagation. If a mapping cannot be applied safely, record the collision and block for a narrower fix.
- Each batch writes a TSV without a header. One line per assigned path: path, disposition (`changed`, `already-Spanish` or `retained`), concrete evidence. For a mixed page use `changed` if any comment changed. Cite a fence or line and why output or source was retained. For a page with no fences say so. Use the checked-in gate to compare the path set with Git.
- Use the repository Python environment, the read-only English clone declared in `translation/source.json`, Docker for the oracle, and the PDF and Mermaid dependencies from `.github/workflows/pdf-release-gate.yml`. Make the installed Python tools available on PATH to the driver and its fresh worktrees. Keep generated dependencies and build logs outside tracked files.
- Keep the existing branch, release and upstream authorization rules. The deliverables are local. The historical review, prior gates and the original six binaries are evidence for earlier work only.
- Use the existing packet if the old native-reader step has progressed. Coordinate one request through the owner. Keep old step records with their own plan. Record the exact revision read here.
- For first-hand claims, cite the record that supports the claim. Keep estimates, observations and unknowns distinct. Use role names in records.

## Start or resume

Run from the edition checkout whose HEAD contains this plan. Use the standard driver in the adjacent clone. The driver creates its own `plan/edition-review-followup` worktree. Keep the source branch checked out until the plan branch exists.

```bash
source .venv/bin/activate
../ralph-looper/ralph-looper --repo "$PWD" --plan edition-review-followup --agent claude
```

The same command resumes the run after an interruption. Exit 12 means only human work is ready. Commit the instructor record on the driver's plan branch in its plan worktree, then rerun. Exit 11 means a step is blocked. Read its resume notes. All steps start pending.
