---
id: k03-authored-files
status: done
depends_on: [c02-identity]
touches:
  - tools/**
  - README.md
  - translation/**
  - memory/edition-authored-files.md
  - memory/po-edits-and-waivers.md
  - memory/edition-only-blocks.md
  - memory/AGENTS.md
  - plans/v4-es-2/records/k03-authored-files.md
  - plans/v4-es-2/steps/k03-authored-files.md
lane: none
gate: python3 -I tools/test_edition_authored.py && python3 -I tools/edition_authored.py --check && python3 -I tools/test_apply.py && python3 -I tools/test_invariants.py && python3 -I tools/test_verify.py && python3 -I tools/test_edition_blocks.py && python3 -I tools/verify.py --fast --files README.md && test -s memory/edition-authored-files.md && test -s plans/v4-es-2/records/k03-authored-files.md && python3 scripts/build_indexes.py --check && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T06:50:31Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Let the edition own a file that it writes in Spanish (first file: the root README.md)

Step `c03` stopped. The root `README.md` is built from the English README through its PO file. So it cannot have links to the Spanish PDF files, a Spanish repository map (a fenced block must equal the English one, check I5), or a first paragraph that says what this edition is. The owner's rule for the edition: it must read as written by a Spanish speaker. The front door of the repository is the first place for that. Decision of the plan manager for the owner: the root `README.md` becomes a file that the edition writes itself.

This step builds the mechanism and lists `README.md`. It does not rewrite `README.md`. Step `c03` writes the new text.

## Change

Design rule: a small, declared, checked list. A listed file is not compared with the English file segment by segment. It is still linted as Spanish text, and the tools still tell the maintainer when its English file changes.

- `translation/edition-authored.yaml` (new, tracked). A list. Each entry: `file` (the path in this repository), `english` (the English path, or empty if there is none), `english_sha256` (the SHA-256 of the English file at the pinned commit when a person or agent last compared the two), `decision` (step or decision id), `reason` (one English sentence). Header comment with the format. First entry: `README.md`.
- `tools/edition_authored.py` (new, standard library plus PyYAML, `python3 -I tools/edition_authored.py`). `--check`: each listed file exists; each `english` file exists in the pinned English clone; its hash equals `english_sha256`. If the hash differs, fail with a message that says: the English file changed, compare, update the Spanish file, then run `--accept FILE`. `--accept FILE`: write the present hash. `--list`.
- `tools/apply.py`: never write a listed file. Say so and continue.
- `tools/verify.py` (and `tools/invariants.py` where needed): for a listed file, do not run the checks that compare with the English or with the PO (I16 "file equals PO applied", I4, I5, I6, I13, I2 against the English, and the orphan, stale and missing PO entry checks). Do run: the Spanish prose lints, the glossary and banned-term checks that work on plain Spanish text if the code allows it, and the hash check above. Keep one function that answers "is this file authored by the edition?" and use it in every tool.
- Other tools that walk all files and expect a PO for each (`release_report.py`, `inventory.py`, `anchors.py`, `impact.py`, `negative.py`, `next_task.py`, and others that you find by reading): they must not fail on a listed file. `impact.py` must still report a change of the English file of a listed file, as "review by hand". Find the places by reading the code and by running the tool tests.
- The PO file of `README.md` (`translation/po/README.md.po`): keep it in the repository, unchanged, as the record of the translation. The tools ignore it. Say so in the header comment of the list.
- `tools/test_edition_authored.py` (new, with fixtures under `tools/fixtures/edition-authored/`): a listed file with free Spanish text passes the finished-file check; the same file NOT listed fails (the negative case); a changed English hash fails `--check`; `--accept` repairs it; `apply.py` does not write a listed file; a file that is not listed behaves as before.
- `memory/edition-authored-files.md` (new, with `gist:` front matter): when to list a file (only a front-door or process file that must differ in structure from the English: `README.md`, and later maybe `CONTRIBUTING.md`; never a chapter, a lesson, a guide or an entry README), the format, the commands, what the maintainer does when the English file changes. One line in `memory/po-edits-and-waivers.md` and in `memory/edition-only-blocks.md` that points to it. Run `python3 scripts/build_indexes.py`.
- `plans/v4-es-2/records/k03-authored-files.md`: the design in 10 lines, the files changed, each check that a listed file skips and each check that still runs, the test results, and the full tool test suite compared with `plans/archive/adopt-ralph/tools-test-baseline.txt` (no new failure).

## Done when

- The gate passes and `README.md` is listed.
- `python3 -I tools/verify.py --fast --files README.md` passes. If the lints that still run report the two old terms of `README.md` ("ciencias de la computación", "funciones de devolución de llamada"), correct only those two terms in `README.md`, to "informática" and "retrollamadas". That is the only text change that this step may make.

## Do not change

- The text of `README.md`, except the two terms named above. The text of any other Spanish file. Any PO file. The meaning of a check for a file that is not listed.

## Record

Fill the record file. The driver sets the status.
If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
