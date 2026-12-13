# Candidate verification

The comparison uses the original revision
`33193f8392058cde315672e0f856588ddcc7cef9` and implementation head
`975f2bd6d4c9818ae521fd0551629c088eddbc98`. The [baseline](baseline.md)
records the exact hosted baseline and local edition failure. The
[assertion map](assertions.md) lists the distinct checks and their owners.

## Publication workflow

The warm native comparison uses separate detached clones, the same copy
of the pinned diagram cache at the start of each run, the Spanish
publication environment and the same browser and renderer versions.
Pair 2 reverses the order. Each pass runs the source checks for all three
publications, the existing editorial modules, the full Mermaid check,
PDF fixtures and all three release builds.

| Pair | Full baseline | Full candidate | Baseline source checks | Candidate source checks |
| --- | ---: | ---: | ---: | ---: |
| 1 | 382.35 s | 201.23 s | 242.41 s | 64.71 s |
| 2 | 247.43 s | 314.13 s | 115.26 s | 76.96 s |
| 3 | 259.25 s | 206.96 s | 119.30 s | 65.43 s |
| Median | 259.25 s | 206.96 s | 119.30 s | 65.43 s |

Source checks were faster in all three comparisons. Full-run timings
ranged from 247.43 to 382.35 seconds on the baseline
and 201.23 to 314.13 seconds on the candidate.
The second candidate spent 144.48 seconds in editorial and fixture
tests, up from 46.07 seconds. The unchanged diagram suite accounted
for 74.060 of those seconds, up from 25.102. The full ranges overlap
and show execution-time variation outside the changed source checks.

Each pair retained the same 296 publication method IDs, added two,
and preserved all 55 existing skips and their reasons. The source
checks covered 518 book headings, 265 guide headings and 16 curriculum
headings. All six newly built PDFs and EPUBs matched within each pair.
PDF lint scanned 420, 245 and 12 pages with zero errors and the same
7, 0 and 0 warnings.

The optional `lessons/book/test_document_links.py` expects English text
in its two C2 cases. Those cases fail on the untouched Spanish checkout
and pass in the candidate's pinned English layer, where the module is
applicable. The extra English-layer command, `tools/scratch_proof.py
--tests`, reports the same two localization failures on both revisions
in `test_cs.py` and `test_outline.py`. This command is separate from
the Spanish release and hosted publication gates.

## Edition release

The candidate's stock `python3 -I tools/verify.py --release` passed all
98 checks in 684.15 seconds after generating the ignored inventory in
its detached checkout. This includes all 212 authored files and PO
checks, the negative fixture controls, 60 tool test modules, the
publication gates and both builds of each of the three publications.
The built-in comparison found identical hashes for both rounds. The
original revision aborts in this command, so these observations give
one passing candidate result and no full-edition speed comparison.

The tool inventory retains all 1,647 prior method IDs and adds four.
The pinned deterministic-controls fixture also passed a direct
forbidden-artifact negative and recovery with the exact controls
library. The existing fast CLI, clone path, index checks and plan
preflight passed.

The edition keeps the separate locked-code verification against 229
frozen files and the pinned English clone, the fast verification path,
and the no-clone hosted fallback. The two preflight paths
are explicitly edition-owned. The CLI still runs in GitHub preflight and the harness test still runs
in the local suite, and the translated book remains
in the pin, anchor and path comparisons.

The assertion regressions were also run against the old implementation
using the new test files in a disposable clone. The original HTML
checker scanned the fixture IDs six times where one was expected. The
original tooling check called a fixture lookup six times where two were
expected. The original lock compared the fixture patch twice where one
was expected. All three probes failed at their intended assertions.

The workflow files, sandbox sources, pinned dependencies, edition patch,
English pin, source chapters and checked-in publication artifacts are
byte-identical. The manual sandbox is a separate dispatch with guarded
inputs. It was not run during this review. All local build products and
the edition inventory were written to scratch storage.

## Hosted stages

The exact baseline PDF job took 470 seconds and the implementation
candidate took 333 on a separate GitHub runner. Source checks changed
from 293 to 159 seconds. Dependency installation changed from 33 to
48 seconds and release builds changed from 78 to 66. The successful
runs correctly skipped the failure-only lint artifact. The three
`context` jobs passed and the PR commit-range scan ran.

## Hosted implementation candidate

[PR #19](https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro/pull/19) had base `33193f8392058cde315672e0f856588ddcc7cef9`, implementation head `975f2bd6d4c9818ae521fd0551629c088eddbc98` and synthetic candidate `65418c2a6be0d545899f5974f479c7aaf5c2be75`. The candidate had the recorded base and head parents and its tree matched the head tree.

- `.github/workflows/context.yml` attempt 1 completed with `controls` (success), `plan-preflight` (success), `secret-guard` (success). The job log confirms checkout `65418c2a6be0d545899f5974f479c7aaf5c2be75`. [Actions run](https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro/actions/runs/49050412687)
- `.github/workflows/pdf-release-gate.yml` attempt 1 completed with `pdf-release` (success). The job log confirms checkout `65418c2a6be0d545899f5974f479c7aaf5c2be75`. [Actions run](https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro/actions/runs/49050412755)

The archive update requires an independent exact-head run before merge. The PR keeps that final hosted result and merge record.
