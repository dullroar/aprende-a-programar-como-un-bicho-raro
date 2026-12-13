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

| Command or function | Reads and calls | Wall time |
| --- | --- | ---: |
| `verify.run_fast([], root)`, cold path layer | 3 config reads, 3 frozen-manifest loads, 3 localizing-scope scans, 2 patch validations, 1 localized-manifest load, 4 path-layer calls, 6 Git blob reads and 1 Git path listing | 0.170 s |
| `inventory.build_inventory(root)`, cold path layer | 225 calls to `enpath.load`. The path map and layout each parse once under the existing cache. One Git path listing. | 0.191 s |
| `Env.tooling_problems`, 30 allowlist rows | 88 English blob lookups, 88 working byte lookups, and one configuration read | 0.169 s |

`tree_problems` validates patches once to construct effective entries and
again to collect diagnostics. The raw frozen manifest is the authority
for the declared English patch hash. With a clone, the checker applies
the patch strictly to the pinned blob and checks both hashes. Without a
clone, it compares the working file to the recorded patched hash.

`check_tooling` checks the requested paths and then checks for obsolete
allowlist rows. Both paths reread bytes. Each diagnostic has its own
purpose. The CLI lock, the I13 finding adapter and verifier release
negatives exercise distinct boundaries even when they use a similar
frozen-byte mutation.

The focused probes also observed existing process-wide cache limits.
A second path-layer lookup retained a changed mapping in the same
process. The authored-file registry retained a same-size edit with its
original modification time. The candidate reused data within a single
lock or tooling check and added no process-wide cache.

The local test inventory includes 60 tool modules with 1,647 method IDs,
12 plan unittest cases, and the 10 modules in the Spanish publication
workflow with 296 method IDs. The comparison checks method IDs and
existing publication skips and reasons. Independent execution of the
original standalone tool modules found path and anchor failures from
the preflight classification. Browser processes also failed to launch
inside the process sandbox. Native render checks use the pinned browser
in the offline scratch environment.
