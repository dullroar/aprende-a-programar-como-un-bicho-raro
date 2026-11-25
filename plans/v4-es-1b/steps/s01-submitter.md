---
id: s01-submitter
status: pending
depends_on: [a03-batch-review-kind, a04-batch-openai, f01-price-table]
touches:
  - tools/batch_submitter.py
  - tools/test_batch_submitter.py
  - tools/fixtures/batch-submitter/**
  - plans/v4-es-1b/steps/s01-submitter.md
lane: none
gate: python3 plans/v4-es-1/gatelib.py tests tools/test_batch_submitter.py && python3 plans/v4-es-1/gatelib.py tests && python3 plans/v4-es-1/gatelib.py verify && python3 plans/v4-es-1/gatelib.py guard && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: ""
---
# Write the submitter: the only program that holds a key and spends money

The submitter replaces the manual `submit` and `collect` operator steps of `v4-es-1`. It runs by itself after one install command. Jim does not run it again. Agents never run `run`.

## Change

- `tools/batch_submitter.py` (standard library only; call `tools/batch.py` and `tools/batch_openai.py` functions):
  - Work folder: `$RALPH_WORK/aprende-a-programar-como-un-bicho-raro/v4-es-1b/batch/` (`--work` overrides). Sub-folders `outbox/`, `submitted/`, `inbox/`, `ledger/`. Cost file `costs.jsonl`.
  - `serve`: the long-running mode. Loop forever: do one `run --once` pass, sleep 300 seconds, repeat. Catch every error, write it to the log and go on. Never prompt. Never exit when a batch is late.
  - `install-service`: write a systemd user unit (`Restart=always`, `WantedBy=default.target`, `loginctl enable-linger` hint) and start it. If `systemctl --user` does not work (for example WSL without systemd), write a cron line (`@reboot` and every 10 minutes with `--once` and the lock) instead. Print which one it used. It runs once and changes nothing if the service is already there.
  - Keys: read each key from the keyring with `secret-tool lookup service batch-submitter name <vendor>` (the command is a setting in the work folder), and fall back to the environment. Never print, log or write a key.
  - Prices: `collect` reads the prices from `translation/batch-prices.yaml`. No price option for the operator.
  - Over a cap: hold the ticket, write the reason in `status` and in `NEEDS-JIM.md` in the work folder, and go on with the other tickets. Never raise a cap.
  - `run --once`: for each ticket in `outbox/` (oldest first): check the sha256 of the request file against the ticket; check the budget (below); submit; move the ticket to `submitted/` with the batch ID. For each submitted batch: poll; when it ends, collect to `inbox/<ticket>.results.jsonl`, write the cost record, then resubmit errored, expired and empty requests as a new ticket `<ticket>.retry1`, then `.retry2`, then `.retry3`. After the third failure write the request in `inbox/<ticket>.failed.jsonl`. An empty reply (no text, or finish reason `length`) counts as a failure. Hold a lock file so that two runs never overlap.
  - `budget --wave W --record FILE`: read `estimate-usd:` from FILE and the caps of `plans/v4-es-1b/records/f02-operator-budget.md` (`cap-W0-usd:` to `cap-W6-usd:`, `cap-C-usd:`, `cap-anthropic-total-usd:`, `cap-openai-total-usd:`). Exit 1 if the estimate plus the spend of that wave so far is over the wave cap, or if the vendor total would go over its cap. The Anthropic total cap can never be over `PROGRAM_CAP_USD` of `tools/batch.py`, unless that constant was changed by Jim.
  - `check --wave W`: exit 0 when every ticket of the wave is collected (including its retry) and every request has a result or a line in a `failed` file. Print the counts. Read only; no key needed.
  - `status`: one line for each ticket. No key needed.
  - `failed-share --wave W (--write FILE | --max X --record FILE)`: the share of requests of the wave that ended in a `failed` file. `--write` appends `failed-share: <value>` to FILE. `--max` exits 1 if the share is over X, unless FILE has a line `failed-accepted: <reason>`.
  - Never write a key, a header or a full response envelope. Refuse to run `run` and `serve` when `BATCH_SUBMITTER_UNATTENDED=1` is not set. The service unit sets it. An agent step does not have it, so an agent cannot start the submitter by accident.
- `tools/test_batch_submitter.py`: injected HTTP for both vendors. Over the wave cap; over the vendor cap; changed request file; retry once then fail; two runs and the lock; `check` before and after collection.
- Write the service unit and the cron fallback in the tool docstring, with placeholders for paths. Add tests for: the retry rounds, an empty reply counted as a failure, a held ticket and `NEEDS-JIM.md`, and the key never appearing in the log.

## Do not change

- Files outside `touches`. The `gate`. `tools/batch.py` and `tools/batch_openai.py` (use them).

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

2026-11-24: a first version of `tools/batch_submitter.py` and `tools/test_batch_submitter.py` exists (11 tests pass). It has `run --once`, `serve`, `install-service`, `status`, `check`, `budget` and `failed-share`, for both vendors. `translation/batch-prices.yaml` has the format that it reads (step f01 owns the file and its checker). The next agent must run the gate, add the fixtures folder if the gate needs it, and set `status: done`. Not done: a test with the real Anthropic results shape, and `serve` has no test.
