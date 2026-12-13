---
id: 02-reuse
status: done
depends_on: [01-baseline]
touches:
  - "plans/test-ci-coverage/records/assertions.md"
  - "plans/test-ci-coverage/records/reuse.md"
  - "tools/verify.py"
  - "tools/inventory.py"
  - "tools/lock_code.py"
  - "tools/test_lock_code.py"
  - "tools/test_invariants.py"
  - "tools/test_verify.py"
  - "tools/test_inventory.py"
  - "AGENTS.md"
  - "lessons/book/build.py"
  - "lessons/book/test_repo_links.py"
lane: none
gate: "test -s plans/test-ci-coverage/records/assertions.md && test -s plans/test-ci-coverage/records/reuse.md && python3 scripts/plan_preflight.py --all"
requirements: [R2]
evidence: "Single rendered-ID scan replaces 1,041 scans on pinned output, 88 to 30 tooling reads per side, one patch validation per lock, exact preflight guide and test inventory classification, focused tests and unchanged workflow."
---

# Reuse metadata and consolidate equivalent assertions

Use the baseline counts to pick the highest-cost repeat. Confirm the need and trace the callers and data. Try existing code first, then the platform or standard library, then an installed dependency, then small new code. A single file read and validated parse per full-run snapshot is the default for common YAML, TOML, JSON, Markdown front matter and fixture metadata. With separate processes, load once per process unless an existing explicit immutable artifact can be shared safely. Give tests separate mutable state, databases, files and environments. For any longer-lived cache, prove correct refresh on file replacement, content or validation changes, and missing-file and tamper cases. Use representative call-count and isolation tests.

Record each duplicate group in `records/assertions.md`. Columns are old test ID and assertion, invariant or requirement IDs, fixture and boundary, retained test ID, every consuming gate, and verification evidence. Cite every retained assertion from the affected requirements or gate inventory. Compare positives and negatives. Use one owning test or shared setup only when the outcome and tested boundary match. A common prerequisite runs on the candidate before its dependent suites. A skipped, missing or failed prerequisite stops the full gate.

Keep I13 byte checks, clone-backed comparisons, and full and fast verification modes. Map PDF, diagrams, links, PO and terminology checks to their release commands. Preserve sandbox negative probes and exercise isolates. Keep separate Linux, Windows and PDF paths and keep the DOMPurify edition patch until the English pin includes the same upstream version.

Record timings and the reason for any no-change decision. Use fixed scratch mutations to prove that removing or breaking the retained high-value assertions that cover removed work still fails for the intended reason. Preserve the pipeline contract and measure the whole gate again. Limit workflow implementation to routing changes that keep that contract and record a scoped amendment first if the current step paths do not include it.

## Baseline repair

The existing clone-backed release check treats the contributor guide
`docs/plan-preflight.md` as a translated book input. Classify that exact
guide and the corresponding `tests/test_plan_preflight.py` as edition-owned,
as already done for `docs/prit.md`. Cover the classification and keep other book paths in the translation checks. Record
any other baseline failures independently. Keep the full gate and its
success criteria.

## Rendered document ID inventory

The shared HTML checker scans the complete HTML again for every candidate
ID. Count the IDs in one pass and use that inventory for missing-link,
predicted-ID and duplicate-ID checks. Preserve the pattern, ordering,
diagnostics and error exit. Verify the single scan, failing duplicates
and other link diagnostics through the existing editorial suite. The
book, study guides and curriculum all call this checker.
