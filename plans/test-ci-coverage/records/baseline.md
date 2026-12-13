# Spanish edition baseline

The clean local and live default revision is
`33193f8392058cde315672e0f856588ddcc7cef9` on `loop/es-v4`. The pinned
read-only English clone is at `29a2d0e50ee2ade69de06b8e319b7c73155e2c69`.
The local runtime uses Linux, Python 3.12.3, PyYAML 6.0.3, polib 1.2.0,
Node 24.15.0, the locked Mermaid CLI, Chrome headless shell 147.0.7727.15,
Pandoc 3.1.3, PyMuPDF 1.27.2.3, Pillow 13.0.0 and WeasyPrint 70.0.
Commands run from the root of an isolated checkout. Raw logs and release
outputs stay outside Git.

## Commands and workflows

| Boundary | Existing path |
| --- | --- |
| Clean and touched-path edition verification | `python3 -I tools/verify.py --fast`, with optional `--files` or `--since` routing |
| Standalone clone-backed lock | `python3 -I tools/lock_code.py --verify` |
| Full edition release | `python3 -I tools/verify.py --release`, including inventory, lock and clone, path invariants, PO and link checks, localized data, negative fixtures, tool tests, book gates and double-build comparison |
| Native harness and tests | `python3 scripts/plan_preflight.py --all`, `python3 scripts/build_indexes.py --check`, `python3 -m unittest discover -s tests -v`, and the independent `python3 -I tools/test_*.py` modules |
| PDF and EPUB CI | `BOOK_LANG=es` source checks, editorial modules, full Mermaid validate, PDF fixtures and all three release builds in `.github/workflows/pdf-release-gate.yml` |
| Sandbox | Separate manual `.github/workflows/sandbox-gate.yml` with scope, Linux and Windows jobs and guarded entry selection |

Ruleset 27997818 requires strict `controls` and `secret-guard` checks
and a pull request. The `context` jobs on this exact default revision
passed in 22, 14 and 8 seconds for controls, secret guard and preflight.
Control install, evaluation and edition fast verify took 5, 7 and 1
seconds. The tracked secret scan passed with the existing 13 unscanned files.
Range scan skips on default push and runs on PR. [Context run](https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro/actions/runs/49007409609)

The exact default PDF job passed in 470 seconds. Checkout took 3 seconds,
Node setup 4, dependency install 33, source checks 293, editorial tests 49,
PDF fixtures 4 and release builds 78. The full Mermaid stage used the
warm cache. All three PDF reports had zero errors. The failure-only
artifact step skipped and no artifact was retained. [PDF run](https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro/actions/runs/49007409696)

The manual sandbox workflow remains out of the automatic gate. The
available dispatch history contains no sandbox run. This comparison does
not rerun executable examples, contact a translation provider or publish
an archive.

## Local baseline

| Command | Repeat 1 | Repeat 2 | Repeat 3 |
| --- | ---: | ---: | ---: |
| `verify --fast`, clean checkout with English clone | 0.19 s | 0.17 s | 0.15 s |
| `lock_code --verify`, with English clone | 0.23 s | 0.22 s | 0.20 s |

All three fast checks passed. Standalone lock verification matched 229
frozen files in each repetition and independently compared the English
blobs to the manifest.

The unmodified local `verify --release` stopped after 82.65 seconds
while setting up its negative checks. `anchors.current_document` asked
for `docs/plan-preflight.md` at the English pin. That file was introduced
in the Spanish repository by #16 as a contributor document. Two cases in
`test_anchors.py` reproduce the same baseline error. This makes the
baseline release command a failing observation. It provides no passing
native release timing. Test the repository's publication workflow as a
separate boundary and keep the exact local release result visible.

## Focused read and parse profile

| Safe scope | Calls and reads | Observed wall time |
| --- | --- | ---: |
| `verify.run_fast([], root)`, cold path-layer cache | `inventory.read_config` 3; `lock_code.load_manifest` 3; `localizing_paths` 3; `patched_expectations` and patch registry parse 2; `load_localized` 1; path-layer load 4 but map/layout/dirs each parsed once; 6 `git show`, 1 `git ls-files` | 0.170 s |
| `inventory.build_inventory(root)`, cold path-layer cache | `enpath.load` 225 calls via 224 `full_path` calls, but map/layout/dirs each parsed once under existing cache; 1 `git ls-files` | 0.191 s |
| `Env.tooling_problems` for 44 allowlisted paths | 88 `verify.english_bytes` / Git show and 88 working byte reads; 1 config read | 0.169 s |

The fast lock's checkout open counts include 3 `loop/CONFIG.yaml`, 3 frozen manifests, 3 code-inventory JSONL reads, 2 patch registries, 1 localized manifest and 1 path map. `tree_problems` computes patched expectations during `effective_entries`, then computes them again for diagnostics. `patched_expectations` deliberately rereads the raw frozen manifest even if the input entries have already been overridden. The patch registry requires clone-backed strict application and hash checks when a clone is available; otherwise the recorded patched hash is used. Preserve the same raw manifest authority, `PATCH-*` diagnostics, and missing clone distinctions.

`check_tooling` first checks requested paths, then revisits the allowlist; callbacks currently refetch English blobs and local bytes on each encounter. A local per-call cache for each callback, including missing results, can remove duplicate fetches while keeping all findings and order. Do not reuse across independent verification invocations.

The lock change can compute `patched_expectations(root, entries)` once per `tree_problems` call, pass that result to an optional argument on `effective_entries`, and reuse its diagnostics. Leave default `effective_entries`, staged checks, writer and standalone CLI behavior intact. Compare clean, missing, malformed and stale patch/frozen state, clone-backed and no-clone behavior; prove same-process later calls observe candidate-byte changes and manifest/registry edits.

Existing cache risks are separate from these proposals. Synthetic temp-root checks showed `enpath.load(root, 'spanish')` continues to return an old mapping after the map changes until `_CACHE` is cleared. `edition_authored.load` also retains an old parsed record after a same-size registry edit with restored `st_mtime_ns`. These are pre-existing module-wide caches, not evidence that the proposed lock/tooling snapshots are stale. Do not widen R2 silently; document scope and prove the affected new snapshots are isolated.

Assertion overlap does not establish redundant tests: `LockTests.test_one_byte_change_in_frozen_file_fails` and `test_single_byte_flip_even_same_length_fails` exercise the lock CLI plus English-clone boundary; `TestI13.test_protected_files_clean_then_changed` exercises `invariants.protected_files` and its I13 finding conversion; `negative.py` cases `frozen-byte-flipped` and `frozen-file-deleted` exercise `verify.check_lock` via the release negative-fixture harness. `LockTests.test_tampered_manifest_fails_against_english_clone`, `test_manifest_missing_a_frozen_file_fails`, and `test_unreachable_clone_fails_not_passes` cover other boundaries. `EditionPatchTests.test_no_clone_*` and clone hash/strict applier tests own the fallback and strict patch contract. Keep all of them; no removed assertion is supported by current evidence.

Full release requires clone-backed lock and checks distinct from fast mode; `--release --no-gates` returns incomplete exit 3. `inventory --check` relies on its output file and can skip English tree comparison when the clone is not reachable, while lock CLI full verification fails on unreachable clone. DOMPurify patch remains a separate edition contract. Use the actual workflow and source to inventory full PDF, PO, terminology, link and manual sandbox boundaries.
