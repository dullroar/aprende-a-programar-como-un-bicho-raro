---
id: 01-baseline
status: done
depends_on: []
touches:
  - "plans/test-ci-coverage/records/baseline.md"
lane: none
gate: "test -s plans/test-ci-coverage/records/baseline.md && python3 scripts/plan_preflight.py --all"
requirements: [R1]
evidence: "Exact baseline checkout and branch rules, context and PDF job inventory, three local fast and clone-backed lock measurements, focused read counts, and diagnosed existing local release failure. Full paired and exact method inventory follow with the verification record."
---

# Measure the complete current gate

Record the tested commit, runner/OS, runtime versions, tool and lock pins, working directories, commands and exact check names. Include test node IDs or unittest IDs, parameter cases, subtests, skips and reasons. If a runner has no collection mode, record stable cases from its runner output. List the current hosted jobs and the exact branch rules using an authenticated read-only query. Distinguish hosted required jobs from local and manual jobs.

Run the applicable full suite and representative entry points three times on identical input. Record cold setup and warm measurements separately. For Actions, record queue, checkout, dependency setup, test and artifact/deploy stages separately. Read existing logs for deploy evidence. Leave live publish and deploy events to their regular authorized workflow.

Start with `tools/verify.py`, `tools/inventory.py` and `tools/lock_code.py`. Count re-reads of the source and edition configuration, path and source maps, patch registry, and frozen and localized lock manifests. Share parsed metadata for the lifetime of a verify run. Test stale English pins, changed candidate bytes and missing-clone mode. Compare overlapping lock and invariant probes in `tools/test_lock_code.py`, `tools/test_invariants.py` and the negative fixtures.

Trace callers and measure reads, parses, validation, hashing, setup and subprocess starts. List candidate duplicate assertions by covered invariant, input, observable effect, layer and execution environment. Record the unchanged baseline paths and any commands that could not run. Use this inventory to narrow step 02 and amend any missing paths before starting it.
