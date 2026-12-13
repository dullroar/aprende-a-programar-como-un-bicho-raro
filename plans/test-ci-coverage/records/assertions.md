# Assertion and gate ownership

All existing assertions and tests retain their owners. Changes remove
repeated input acquisition and rendered-ID scans. The [baseline](baseline.md)
records the separate boundaries.

| Existing owner | Contract | Consuming gates and verification |
| --- | --- | --- |
| `LockTests.test_one_byte_change_in_frozen_file_fails` and `test_single_byte_flip_even_same_length_fails` | Changed frozen bytes fail the lock CLI against a scratch tree, manifest and English clone | The standalone lock and verifier release retain this check. The new patch test verifies one validation and detects a same-size working-file change. |
| `LockTests.test_tampered_manifest_fails_against_english_clone`, `test_manifest_missing_a_frozen_file_fails` and `test_unreachable_clone_fails_not_passes` | The pinned English tree is authoritative in clone-backed verification | Standalone lock and verifier release passed. |
| `EditionPatchTests` and staged-hook tests | Strict patch application, raw manifest authority, no-clone verification and the staged boundary | The lock suite passed. The new patch test detects a same-mtime patch edit. A separate test checks malformed localized-manifest precedence. |
| `TestI13.test_protected_files_clean_then_changed` and negative cases `frozen-byte-flipped` and `frozen-file-deleted` | The I13 adapter and verifier release negatives report frozen-file violations | The invariants and release negative fixtures retain distinct wrapper and failure checks. The stock release passed. |
| `AllowlistTests.test_changed_tooling_off_the_allowlist_fails`, `test_missing_and_new_tooling_fail` and `test_stale_allowlist_row_fails` | The tooling comparison reports missing, changed and obsolete allowlist paths | Fast and release tooling checks retain these diagnostics. The new test checks one lookup per path, repeated findings and refresh on the next call. |
| `ClassifyTests.test_each_class` and anchor whole-tree tests | Classify book and edition-owned inputs precisely | The new test covers the two exact preflight exceptions and neighboring files. Inventory, path and anchor checks passed in the stock release. |
| `Identity.test_the_build_check_reports_a_foreign_link_and_fails` and new `DocumentIds` tests | The rendered HTML checker reports foreign links, missing and predicted IDs, and sorted duplicate IDs | Book, guides and curriculum source checks and editorial tests keep these diagnostics. The added tests cover success, failure and one ID scan. |

The publication workflow and the release commands in `tools/baseline.py`
retain the source checks, editorial regressions, Mermaid gate, PDF
fixtures and all three release builds. The release also runs authored
file checks, PO invariants, terminology, locale and negative fixtures.
The manual sandbox retains its separate scope, Linux and Windows jobs.
See the [verification record](verification.md) for the exact results.
