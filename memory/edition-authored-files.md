---
gist: "Read me when: a repository file (the root README.md) must differ in structure from its English file, so the edition writes it by hand and does not build it from a PO file; or the English file of such a file changed."
---

# Files that the edition writes itself

## When to list a file

List a file only if it is a front-door or process file that must differ in structure from the English file. Today: `README.md`. Later, maybe `CONTRIBUTING.md`.

Never list a chapter, a lesson, a guide or an entry README. Those stay PO files.

## The list

`translation/edition-authored.yaml`. Each entry has `file`, `english` (empty if there is none), `english_sha256`, `decision` and `reason`. The header of the file shows the format.

The PO file of a listed file stays in `translation/po/`. It is the record of the translation. The tools ignore it.

## What the tools do with a listed file

- `apply.py` never writes it (`--write`, `--relink`, `--identity` skip it).
- `verify.py` skips: the file equals the PO applied (I16), orphan, stale and missing PO entries, and the checks that compare with the English text (I2, I4, I5, I6, I13).
- `verify.py` runs: the card category check (I13), the banned forms of `translation/edition-terms.yaml` (I7), the diagram, gloss and fence lints (I23, I24, I26) and the hash check.
- `impact.py` reports a change of the English file as "review by hand". `translate.py`, `plan_tasks.py`, `jury_packet.py` and `release_report.py` skip it.
- One function answers the question in every tool: `edition_authored.is_authored(rel, root)`.

## Commands

- `python3 -I tools/edition_authored.py --check`: each file exists and each English hash is current.
- `python3 -I tools/edition_authored.py --list`: one line for each entry.
- `python3 -I tools/edition_authored.py --accept FILE`: write the present hash.

## When the English file changes

`--check` and `verify.py` fail with the name of the file. Do this:

1. Read the English change (`git diff` in the English clone between the old and the new pin).
2. Update the Spanish file by hand.
3. Run `--accept FILE`.
4. Run `verify.py --fast --files FILE`.

Test: `python3 -I tools/test_edition_authored.py`.
