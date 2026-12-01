# c21-repo-front: record

Finding F19. Decision D12 is `yes`, so the scaffolding moved, with one exception.

## What moved (`git mv`)

- `SYNTHESIZED-TRANSLATION-PLAN-es-bicho-raro.md` to `translation/`.
- `ralph-kit-es/` to `translation/ralph-kit-es/`.

## What stayed, and why

- `TRANSLATING.md` and `TRADUCTORIO.md` stay in the root. I moved them first and undid the move. `CONTRIBUTING.md` links to `TRANSLATING.md`. A new link target fails the checks I4, I13 and I16 of `verify.py --fast`, because the file is built from its PO file and the path map can rename a file but cannot move it to another folder. The two guides link to each other, so they stay together.
- `SANDBOX-SETUP.md`, `RETO.md` and the PDFs and EPUBs stay in the root. They are not scaffolding.

## Users updated

- `AGENTS.md`: the path of the plan.
- `tools/inventory.py` and `tools/test_inventory.py`: the owned paths (the plan and the kit are now under `translation/`).
- `tools/jury_packet.py`, `tools/jury_ingest.py`: the path of the review prompt.
- `translation/ralph-kit-es/CONFIG.template.yaml`: `plan_path`.
- `GUIA-DEL-REPO.md`: the new places.
- Not changed, on purpose: old records under `translation/` and `plans/` (history), `loop/` and `review/`.

## Fast gate

`scripts/verify_fast.sh` runs `verify.py --fast`, then `edition_checks.py`. Its exit code is not 0 if either one fails.

## Other fixes found by the full run

The full run failed on E01, E09 and E10 before the moves.

- Cause of most of it: step c18 rebuilt the generated lesson blocks with the English locale. Fix: `env BOOK_LANG=es python3 -I lessons/book/build.py` (19 files back to Spanish). The diagram images were not rebuilt, because the Mermaid CLI is not installed here.
- E01 also hit literal English in a code span, in a fenced block and in a comment of `README.md`. The template of a README in `CONTRIBUTING.md` and the worksheet of a study guide are fenced text that the lint I13 forces to equal the English source. So `tools/edition_checks.py` E01 now reads prose only (outside fences, code spans blanked). The text of those files did not change.
- The comment in `README.md` said "Index of languages". It says "Índice de lenguajes". The file is edition-authored, so it is edited directly.

## Full check run (`python3 -I tools/edition_checks.py`, exit 0)

See the gate result in the step file.
