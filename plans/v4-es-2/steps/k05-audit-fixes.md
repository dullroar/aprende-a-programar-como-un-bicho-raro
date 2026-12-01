---
id: k05-audit-fixes
status: done
depends_on: [v02-cold-read-fixes]
touches:
  - tools/**
  - translation/**
  - scripts/verify_fast.sh
  - lessons/**
  - docs/**
  - src/*/README.md
  - "*.pdf"
  - "*.epub"
  - memory/**
  - plans/v4-es-2/records/**
  - plans/v4-es-2/steps/k05-audit-fixes.md
lane: none
gate: python3 -I tools/test_humor_register.py && python3 -I tools/humor_register.py --check && python3 -I tools/test_glossary_check.py && python3 -I tools/glossary_check.py && python3 -I tools/test_edition_checks.py && python3 -I tools/test_apply.py && python3 -I tools/test_invariants.py && python3 -I tools/test_verify.py && python3 -I tools/edition_checks.py && test -s plans/v4-es-2/records/k05-audit-fixes.md && grep -Eq '^pdfs-rebuilt: (yes|no)$' plans/v4-es-2/records/k05-audit-fixes.md && python3 scripts/build_indexes.py --check && python3 scripts/secret_guard.py --tracked && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T16:53:10Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Close what the audit of the tool changes found

The steps of this plan were allowed to extend the checking tools. An audit then compared every changed checker, allow list and waiver with the state before the plan (branch `loop/es-v4`). Most changes are declared, scoped and tested. This step closes the items that are not. Each item says what the audit saw. Check each one yourself first: the audit can be wrong.

## Change

1. **The humor register check is red.** `python3 -I tools/humor_register.py --check` fails on 4 rows (H096, H132, H136, H150: "English text not found in source", all in `lessons/cs-source` concept files), and 3 tests of `tools/test_humor_register.py` fail. Find the cause (a register row that is stale after the new pin, or English text that the Wikipedia link rewrite changed before the check reads it). Correct the rows or make the check read the same text. Keep the check strict.
2. **Two glossary tests are red** (`tools/test_glossary_check.py`: `test_path_words_do_not_reach_the_term_list`, `test_removing_a_path_word_entry_is_caught`). The plan added the terms `informática` and `objetivos`, which are also path words. Removing the path-word entry for `informatica` is no longer detected. Make the glossary check handle a word that is a term and a path word, so that both tests pass and the removal is detected again.
3. **`scripts/verify_fast.sh`**: the header says "Exit code is not 0 if either one fails". Read the script. If a failed `verify.py --fast` can be hidden by a passing `edition_checks.py`, correct it: run both, and exit with a non-zero code if either failed. Prove it with two small runs (one where each tool fails) and write the commands in the record.
4. **Check E13 lost coverage in `text` blocks**: a line that starts with a comment marker inside a `text` or unlabeled block is scanned only if it ends with a `<- note`. A comment that the book wrote in English in such a block now passes. Scan those lines again, unless the line is listed as program output (the output allow list or `translation/fence-comments.json`). Add a test. If the tighter check finds English comments in the book, translate them through the normal route.
5. **Check E01 skips code spans and fenced blocks**: scan the comments that `translation/fence-comments.json` lists as well, if that is simple. If it is not, say why in the record.
6. **The keep marks `⁅ ... ⁆` in `tools/apply.py`** (a `msgstr` between the marks is left out of the category passes): no check limits where the marks can be. Add a check: the marks are allowed only in the PO files named in a list (start it with the one file that uses them today), and each use needs the frozen-family reason. Add a test.
7. **`tools/fence_comments.py` `to_english`** replaces a listed Spanish comment anywhere in a line. Replace only the text after the comment marker, so that a change of the code part of the line is not masked. Add a test.
8. **`translation/category-english-allow.txt`** allows a whole line. A second English category word added to an allowed prose line would pass, and check E09 reports only the first match of a line. Make the allow rule exact: the line text must match exactly as today, and E09 must count each English category word of a line; an allowed line is allowed only with the words that it has in the list today. If the present form already gives that (the entry is the exact line text, so a line with one more word is a different line), write that in the record and add a test that proves it.
9. **Weak waivers in `translation/exception-register.jsonl`**: rows EXC-598 and EXC-599 are duplicates (keep one). Rows EXC-600 to EXC-604 waive five checks for one whole segment of the study-guide copyright page, of which only the license wording is English: say in each row which sentence it covers, or split the waiver if the tool has a way. Rows EXC-611 and EXC-612 waive "este programa": teach the glossary rule the short form of "Programa del curso" and remove the two rows, if the rule allows a short form.
10. **`tools/test_code_inventory.py`** fails after a test run, because a run of the book scripts writes an ignored file `lessons/book/__pycache__/*.pyc` and the lock manifest does not list it. Make the inventory ignore files that Git ignores, or make the tests run with no bytecode. Then that test must pass after a full run of `for t in tools/test_*.py`.
11. Run every `tools/test_*.py` and compare with `plans/archive/adopt-ralph/tools-test-baseline.txt`. No test may fail that the baseline does not list. Write the list of failing test names in the record.

Not a defect (do not change): the hosts in `lessons/book/link-hosts.txt`. The owner approved `es.wikipedia.org` (decision D5) and the four hosts of the graduate track (decision U5 of the English plan).

`plans/v4-es-2/records/k05-audit-fixes.md`: one row for each item 1 to 11 (the cause that you found, what you changed, the test), and one line at line start: `pdfs-rebuilt: yes` or `pdfs-rebuilt: no`. If this step changes any text that the three documents print, build the three documents again (two builds into two scratch folders, equal hashes, the method of `plans/v4-es-2/records/b01-rebuild.md`), copy them to the root, write `pdfs-rebuilt: yes` and list the changed pages or sections. If no printed text changes, do not build, and write `pdfs-rebuilt: no`.

## Done when

- The gate passes and no check is weaker than at `loop/es-v4`, except the declared mechanisms of this plan.

## Do not change

- Any fact, number, condition or warning. A locked program. The workflow.

## Record

Fill the record file. The driver sets the status.
If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
