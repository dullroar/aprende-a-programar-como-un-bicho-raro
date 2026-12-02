---
id: 02-js-code
status: pending
depends_on: []
touches:
  - "src/javascript-events/timecards.mjs"
  - "translation/po/code/src/javascript-events/timecards.mjs.po"
  - "translation/identifier-map.jsonl"
  - "translation/localized-code.sha256"
  - "translation/part2/code-inventory*"
  - "translation/line-anchors.jsonl"
  - "plans/edition-review-followup/records/js-code.md"
  - "plans/edition-review-followup/steps/02-js-code.md"
lane: none
gate: test -s plans/edition-review-followup/records/js-code.md && ! grep -Fq 'the one place where a step waits for a new turn' src/javascript-events/timecards.mjs && python3 -I tools/part2_inv.py --check && python3 -I tools/lock_code.py --verify && bash sandbox/run.sh src/javascript-events && python3 -I tools/oracle.py --entry src/javascript-events --english "$(python3 -c 'import json; print(json.load(open("translation/source.json"))["english_clone_path"])')"
claimed_by: ""
claimed_at: ""
evidence: "records/js-code.md: 4 comments translated via loc_apply; no rename (later has external uses); sandbox PASS 14 tests Node v24.22.3; oracle PASS"
---

# Localize the remaining JS teaching comments and test the identifier boundary

Read `memory/code-localization-part2.md`, `translation/part2/policy.md` (P-01 to P-10, H-01 to H-07), and both family reports named in the plan. Inspect the entire module. Translate remaining explanatory spans, including “Any listener that throws”, the Park–Miller replay comment, and the comment on `later`. Preserve the ASCII arrows and code in comments. Apply the code PO through `tools/loc_apply.py`. Refresh the derived inventory and localized hashes as required. Never create a tooling patch for an entry.

Trace one private helper such as `later` and contrast its consumers with the exported `program`, Node methods and protocol events such as `card-created`. Search code, tests, prose, quoted fences and diagrams. P-04 permits a mapped private rename. Pilot at most one if it improves instruction, is truly internal, has no external occurrences to migrate, and passes the documented mapping and container checks. Otherwise retain it and give the actual reason. Keep exports, event values, SQL, data and stdout stable. Record each class with an example and disposition in `records/js-code.md`.

Run the event lab in the repository sandbox as well as the differential oracle. Capture the commands, Node version, pass count and oracle verdict in the record. Use a project interpreter and installed sandbox bases. A missing runtime or a failed oracle blocks this step. Never present an old family report as the current run.

## Resume notes

(none)
