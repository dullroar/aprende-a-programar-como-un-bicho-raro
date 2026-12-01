# Record of c14-wikipedia-links

## What was done

- `tools/wikipedia_map.py` has `--build`, `--review`, `--apply`, `--check`. `tools/test_wikipedia_map.py` has 27 tests. None needs the network.
- `translation/wikipedia-es-map.yaml` has 193 English Wikipedia URLs and 14 English MDN URLs.
  - Wikipedia: 141 have a Spanish page, 52 have none.
  - MDN: 11 have a Spanish page, 3 have none (`Glossary/Idempotent`, `JavaScript/Event_loop`, `Reference/Global_Objects/Iterator`).
  - Every `none` has a `reason`.
- `lessons/book/link-hosts.txt` lists `es.wikipedia.org`. `translation/tooling-allowlist.txt` lists the file (check I13).
- Concepts, chapters, `docs/plan-de-estudios.md`, the language pages, the 17 study guides and four READMEs or audit files: Spanish URL where one exists. Label says "en inglés" where none exists.

## Review of the map

- A Spanish article counts only if the language link exists. The tool never guesses a title.
- The first sentence of all mapped Spanish articles was read. None was a disambiguation page.
- Kept English by decision (`keep_none: true`): `Hyrum's_law`, `Pickle_(Python)`, `Tail_call`, `Integrity_constraint`, `Thunk`. In each case the Spanish page is about a wider or different topic.
- Rejected by the tool: `Tcl` (the Spanish page is a disambiguation page).
- 25 sample pairs were read in detail. All are the same concept.

## Tool changes (rule 13)

- `tools/apply.py`: `apply_text` runs `wikipedia_map.rewrite_urls` for a PO that is not an identity PO. The URL of a link is a masked `DEST` placeholder, so a `msgstr` cannot hold it (check I2).
- `tools/invariants.py`: `check_files` applies the same pass to the English text before it compares link destinations (I4) and protected tokens (I2).
- No check was relaxed or disabled.

## Final pass

- `apl.md.po`, segment `s-f942b38a6bcd-0111`, reworded to keep 29 words or fewer (check I12).
- The study guides were regenerated with `lessons/book/build.py --generate`.
- "en inglés" was added through the PO files of `src/apl`, `src/apl-weird`, `src/javascript-events` and `lessons/book/editorial-audit.md`. Each file was regenerated with `tools/apply.py --write`.
- `verify.py --fast` ran with no missing Mermaid CLI problem: 26 checks OK.
