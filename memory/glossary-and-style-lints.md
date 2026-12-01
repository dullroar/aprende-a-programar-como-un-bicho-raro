---
gist: "Read me when: verify --fast reports I3, I7, I11, I12, I24 or I25, or you add a glossary term, an identifier rule or a style rule, or an edition check (E01 to E19) fails."
---

# Glossary and style lints

## Fact

- I7 checks each segment. A segment must hold the glossary form of each term that its English holds. Example: "hours" needs `horas`, and "running total" needs `total acumulado`. Reword to include the approved term. Do not waive when a reword works.
- I3 counts digit tokens for each segment. Reuse a digit only as often as the English does. Keep "1,000" as written. Spell out "ten", "three" and "zero" where the English does.
- I12 limits a sentence to 28 or 29 words. Placeholders count. Split long sentences at the draft stage.
- I24 allows one `(*term*)` gloss for each file.
- I25 fires on ", y" after a list and on a comma before "y". Use ";" or a new sentence. It also fires on NBSP before `%`. A percent sign in a protected URL: confirm that the percent-encoded destination stayed byte-identical, then record a segment exception.
- I11 enforces only catalog keys named `lead_in_*` for fixed bold lead-ins. Bold count must match the English.

## Add a glossary term

- Add the glossary row first. Run `python3 -I tools/glossary_check.py`.
- A term whose English word is ambiguous (port, in place, dispatcher, input line) gets a parenthesized `en`, so I7 builds no regex for it. Put the other sense in `note`.
- Check the English files for a second sense before you add a `banned` entry.
- A new plain-word term makes I7 flag every already-translated file that lacks it. Run `verify --fast --files` on them first.
- After you edit `translation/glossary.es.yaml`, run the glossary check. Quote YAML scalars that contain `: `. Never write `banned: [a, "b" text]`.
- Fixed renderings: "exit code" is `estado de salida` (`código de salida` is banned). Expect an I7 waiver for the word "code". "callback" is `función de devolución de llamada`. "string" is `cadena de texto`. English "build" as a verb needs an I7 waiver. I7 wants `compilación` for the noun "build". Keep English "branch" and "loop" as `rama` and `bucle`, and "thread" as `hilo`. When the glossary wants `forzar` or `costo`, use that literal lemma ("antes de forzar", "ningún costo").
- English "entry" next to "registers" or "log" makes I7 ban `registro`. Waive that segment.
- A table of "Compara los diseños ordinarios y los raros" uses that glossary heading even for one pair.

## Identifier and style rules

- Add a name that must stay literal (label, accDescr, table cell) as a rule in `translation/identifiers.yaml` with an English-context regex.
- Add a new absolute-claim phrase to `translation/style-lint.yaml`.
- Run `python3 -I tools/test_prose_lint.py` and `python3 -I tools/negative.py` after. Item 13 fixtures use the second control pair EN_B/ES_B. Write a non-breaking space as `chr(0xA0)` or `<NB>`.
- Style checks (I7, I9, I10, I12, I14) read the MASKED target with placeholders stripped, never the restored text. Check literal phase letters on the PO msgstr BEFORE macro expansion (`check_segment raw=`). Check ambiguity on the expanded text. A colliding letter after "fase" needs its name (`phase_lint.py`).
- A waiver is only an exception-register row that names the segment and the invariant.
- After you touch `tools/invariants.py`, run `python3 -I tools/test_invariants.py`.
- Add a plan 10.2 negative case as a Fixture in `tools/negative.py`. Mutate the finished file with `after=` when the target is a protected token, because the PO layer restores code from the English mask. A fixture that returns no problems means the gate is disarmed. Fix the gate, never the fixture.

## Edition checks (plan v4-es-2)

- Command: `python3 -I tools/edition_checks.py`. Options: `--list`, `--only E01,E05`, `--summary` (counts only). Each failure prints `ID path:line message`. Exit 0 only when every selected check passes.
- Tests: `python3 -I tools/test_edition_checks.py`. Each check has a `pass` and a `fail` fixture in `tools/fixtures/edition/<ID>/`.
- The checks:
  - E01 English locale string in a Spanish file.
  - E02 README link with no target, or to an English artifact.
  - E03 English PDF or EPUB tracked in the root.
  - E04 Introduction step names and the "Cómo ... cada programa" heading against the lessons.
  - E05 One form for each recurring `##` heading of `lessons/lenguajes/`.
  - E06 Banned form of `translation/edition-terms.yaml`.
  - E07 Subtitle of decision D7.
  - E08 English title in the three preliminary pages; `¡` and `!` on the book title.
  - E09 English card category (`Meetings`, `Coding`, `Debugging`, `Learning`). An output line of a frozen family goes in `translation/category-english-allow.txt` as `path:line-text`.
  - E10 Mermaid edge label `yes`, `sí`, `no`, `true` or `false`. A literal code value needs a row with a reason in `E10_LITERAL_ALLOW` of the tool.
  - E11 Link to English Wikipedia or MDN `en-US` without "en inglés".
  - E12 English thousands comma in prose.
  - E13 English comment line in example code. An exception needs a row with a reason in `E13_ALLOW` of the tool.
  - E14 Local Markdown link with no target file.
  - E15 A quote of regex-pcre2 agrees with its source. E16 No English question in a text block.
  - E17 A link text that starts with a capital letter, has three words or more and is close to the title of its target (similarity 0.85) must equal that title. "Guía de estudio de", "Por" and a leading article do not count. A lower-case description is free. Change the link text, the PO msgstr and the title together.
    Since step c01 of plan bow-es, E17 also fails (a) a link text that is only the start of the title ("Expresiones regulares: cinco motores"), (b) a link text that is near the title at similarity 0.72 ("Cómo leer programas adversariales" for "Lectura de programas adversariales"), and (c) the short title of a guide that is close (0.88) to the title of a chapter: write the full guide title ("Guía de estudio de eventos, retrollamadas y control reactivo"). A table row is exempt from (c).
  - Tick: write "tic" (plural "tics") for a clock tick in prose. Keep `tick` in code, in file names, in options and in the name of the Forth word. There is no glossary entry, because lint I7 would then fail every segment that keeps `tick` in code.
- A text of `translation/fence-comments.json` that starts with a comment marker is a comment (E13 reads it; I13 maps back only the tail of a line). Other texts (`<your copy>`) are placeholders and may stand anywhere in a line.
- A segment that prints the name of a callout (`book`) needs an I7 row in `translation/exception-register.jsonl` for each copy (README and guide).
- Use `--only` with the ids of your step before each commit. The baseline of 2026-11-30 is in `plans/v4-es-2/records/r02-baseline.md`.
- The tool is not in `scripts/verify_fast.sh` yet. Step c21 adds it when all 14 checks pass.
