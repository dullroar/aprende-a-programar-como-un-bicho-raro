---
gist: "Read me when: you need to shorten the aprende-a-programar-como-un-bicho-raro test gate and preserve coverage."
---

# Spanish edition verification, sandbox exercises and PDF gates

Reduce repeated parsing, fixture construction and equivalent assertions where the measurements support it. Preserve the existing full test and release paths. The [goal](goal.md) specifies what must pass.

## Baseline at 7dfeeeb032c86407621541c19f1dac13b2d7f401

Default branch `loop/es-v4`. These entries come from the tracked tree. Confirm branch protection, exact checks, timings and the complete local inventory in step 01.

- [.github/workflows/context.yml](../../../.github/workflows/context.yml) runs on pull_request, push with jobs controls, plan-preflight, secret-guard. Entry points include `python3 scripts/plan_preflight.py --all`, `python3 scripts/secret_guard.py --tracked`, `python3 scripts/secret_guard.py --range "$BASE_SHA..$HEAD_SHA"`.
- [.github/workflows/pdf-release-gate.yml](../../../.github/workflows/pdf-release-gate.yml) runs on pull_request, push, workflow_dispatch with jobs pdf-release.
- [.github/workflows/sandbox-gate.yml](../../../.github/workflows/sandbox-gate.yml) runs on workflow_dispatch with jobs Scope check, Linux sandbox, Windows runner.

Start with `tools/verify.py`, `tools/inventory.py` and `tools/lock_code.py`. Count re-reads of the source and edition configuration, path and source maps, patch registry, and frozen and localized lock manifests. Share parsed metadata for the lifetime of a verify run. Test stale English pins, changed candidate bytes and missing-clone mode. Compare overlapping lock and invariant probes in `tools/test_lock_code.py`, `tools/test_invariants.py` and the negative fixtures.

Keep I13 byte checks, clone-backed comparisons, and full and fast verification modes. Map PDF, diagrams, links, PO and terminology checks to their release commands. Preserve sandbox negative probes and exercise isolates. Keep separate Linux, Windows and PDF paths and keep the DOMPurify edition patch until the English pin includes the same upstream version.

## Steps

| Step | Evidence | Depends on |
| --- | --- | --- |
| [01-baseline](steps/01-baseline.md) | Test inventory, timing and candidate duplicate list | None |
| [02-reuse](steps/02-reuse.md) | Assertion map, parser counts and fixture isolation | 01-baseline |
| [03-guidance](steps/03-guidance.md) | Maintenance instructions and review decisions | 02-reuse |
| [04-verify](steps/04-verify.md) | Coverage, workflow parity and full gate results | 03-guidance |

## References

- [Ralph runner efficiency](https://github.com/dullroar/ralph-looper/pull/29) and [template efficiency](https://github.com/dullroar/repo-template/pull/13) show fixture reuse, full discovery and verification on the exact candidate.
- [LOS performance](https://github.com/dullroar/reg-driven-los-poc/pull/12) describes the baseline, assertion map and common gate. `compliance_poc` local commit `94da1e6b6530eb492391865dff952a411560dfc6` is the source prototype for counting parses, protecting mutations and refreshing changed input.
- [Ralph review workflow](https://github.com/dullroar/ralph-looper/pull/28) and [template guidance](https://github.com/dullroar/repo-template/pull/12) describe the implementation order, fresh review, decisions and shortcut log.
