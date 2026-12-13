---
id: 04-verify
status: done
depends_on: [03-guidance]
touches:
  - "plans/test-ci-coverage/records/verification.md"
lane: none
gate: "test -s plans/test-ci-coverage/records/verification.md && python3 scripts/plan_preflight.py --all && git diff --check && python3 -I tools/verify.py --fast && python3 -I tools/lock_code.py --verify && python3 -I tools/test_lock_code.py"
requirements: [R4]
evidence: "Stock edition release passed 98 checks and double builds. Three paired Spanish publication gates retained 296 IDs and 55 skips and matched all six artifacts byte for byte. Tool inventory retained 1,647 IDs. Exact authored PR candidate passed four hosted jobs."
---

# Prove coverage and pipeline parity

Run the baseline's complete command inventory and compare executions, coverage if measured, skips, outcomes, subtests, required check contexts and all mapped assertions. Check that every old assertion retains an owner, and prove critical regressions go red with independent scratch mutations. Compare three paired full-gate timings under the same configuration and report the median, spread and variance limits. Keep measurements as evidence for each platform measured. Avoid extrapolating local timing to a hosted runner.

Check the hosted PR candidate and latest attempts against the recorded base, head, checkout SHA, repository, workflow and named successful jobs. Verify equivalent branch push, tag, dispatch, schedule and release wiring where applicable. Keep action pins, permissions, job conditions, matrix, artifacts and deployment semantics. Treat approval and publication as operator actions. If the implementation requires a different CI or evidence contract, record the gap and resolve it with the owner before declaring the plan done. Archive the completed plan according to repository practice after the records and gates are verified.
