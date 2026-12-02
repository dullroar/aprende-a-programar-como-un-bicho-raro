---
id: 07-event-prose
status: pending
depends_on: [02-js-code, 06-fences-d]
touches:
  - "src/javascript-events/README.md"
  - "translation/po/src/javascript-events/README.md.po"
  - "translation/edition-blocks.yaml"
  - "lessons/lenguajes/javascript.md"
  - "lessons/informatica/*.md"
  - "lessons/guias-de-estudio/lenguajes/javascript.md"
  - "translation/po/lessons/study-guides/languages/javascript.md.po"
  - "plans/edition-review-followup/records/events.md"
  - "plans/edition-review-followup/records/events.stdout"
  - "plans/edition-review-followup/steps/07-event-prose.md"
lane: none
gate: python3 plans/edition-review-followup/check_transcript.py && python3 -I tools/edition_blocks.py --check && python3 -I tools/edition_checks.py && python3 -I tools/verify.py --fast --since f780ee9b && git diff --check
claimed_by: ""
claimed_at: ""
evidence: ""
---

# Make the Events explanation read naturally and check the transcript

Edit the Events entry README through its PO. Start with the paragraph after `program(realWorld()).emit('start')`. Give the full term and English gloss at first use. Shorten repeated references in that paragraph and the “Qué muestra” explanation where the referent is clear. Preserve the synchronous call versus later event-loop turn distinction. Keep the approved callback term and first-use gloss. Propagate changed generated or copied material through its source. Read `memory/edition-only-blocks.md` for a short Spanish note beside the transcript explaining the localized categories and the English status lines.

Reproduce the example with the Spanish module in a fresh sandbox, using seed 42, a fixed date in ISO week 47 of 2026, an empty data directory and no terminal. Use the repository's locked-down Node runtime. Inspect the invocation: the standard `run-image.sh` does not forward host SEED or NOW. Set them inside the container process. Keep network, UID, read-only mount and resource limits. Save just the real demo stdout without the harness, inspection output or stderr to `records/events.stdout`. A sanitized demonstration transcript contains only the printed demo data. The gate compares it to the README fence, including tabs, blank lines and English status text. If they differ, identify the cause and correct the example through the edition mechanism. A variance in the compiler or date is not permission to translate stdout.

Write `records/events.md` with the exact reproduction command, input values, tool versions, and one before/after example with English back-translation. Explain which English names remain and why. Check the matching chapter and guide for glosses and record findings for the instructor packet.

## Resume notes

Status: blocked. No README, PO or record file was changed.

Reason: the Bash tool denied every `docker` command in this run ("don't ask mode"). The test of `docker image ls` was denied. Other simple commands (`git status`, `python3 -I tools/edition_blocks.py --check`) ran. The step needs a sandbox run, so it cannot finish. The sandbox rule forbids running the example on the host with `node`, so no workaround was tried.

Findings for the next run:
- `sandbox/container/run-image.sh` builds `cc-entry-javascript-events:local` and runs it with `--network none`, `--read-only`, `--cap-drop ALL`, `--user 65534:65534`, `--pids-limit 256`, `--memory 2g`, `--cpus 2`. It forwards no host variables. `entrypoint.sh` runs `$CC_RUN` through `sh -c`, with stdout and stderr merged, and adds `=== RUN`, `=== EXIT` and `=== INSPECT` lines.
- `timecards.mjs` reads `SEED` (line 49) and `NOW` (line 50, `YYYY-MM-DD`, read as 12:00 UTC). Use `SEED=42` and a date in ISO week 47 of 2026, for example `NOW=2026-11-18`.
- Plan: build the image with the same flags, then run the same `docker run` lockdown with `-e SEED=42 -e NOW=2026-11-18 -e CC_RUN='node /app/timecards.mjs 2>/dev/null'` and no `-t`. Cut the harness lines so that only the program stdout stays in `records/events.stdout`. The gate compares it to the README fence plus one final newline.
- Prose edits are not started. Start at the paragraph after `program(realWorld()).emit('start')` (README line 29) and the "Qué muestra" paragraph (line 96). Use the PO workflow in `memory/po-edits-and-waivers.md`. Add the Spanish note beside the transcript as an edition block (`memory/edition-only-blocks.md`), anchored after the segment that holds the transcript fence.
- Check the lesson `lessons/lenguajes/javascript.md` and the guide for the same glosses.

Operator action: allow `docker` commands for this step, or run the sandbox capture by hand. Then rerun the step.
