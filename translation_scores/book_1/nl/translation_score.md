# Translation score: One Economics Book 1, Dutch (`nl`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 1, grades 6–9 (`grade-6` … `grade-9`) |
| **Language** | Dutch (`nl`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (5 per year), seed 1, not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure seen on a contact sheet |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 257 calls (translation, retries and repairs); glossary drafted by `claude-haiku-5-5` from the French glossary and reviewed by the coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | grade-6 82 calls $0.43, grade-7 57 calls $0.32, grade-8 59 calls $0.41, grade-9 59 calls $0.27: **257 calls, $1.43 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 30 chapters + solutions (60 files); glossary `sources/GLOSSARY_BOOK_1_NL.md`; term config `tools/term_config/book1_nl.py` (STOP: *aandeel*, *ruil*, *opbrengst*) |

## Verdict

Plain, correct Dutch for readers aged 11 to 15, in the series register (no *u*, *je* only in a fixed phrase; imperative exercise
stems). The sample held two defects: a sentence that lost its subject (*Met een elasticiteit van 0.09 voorspelt bij een
prijsstijging…*) and a missing hyphen at a vowel clash (*benzineelasticiteiten*); both fixed. Numbers, math and the
Brenland/Kestria/dalen names came through intact; the decimal point is kept, as in every edition of the series.

## Build and gates

- `build/one_economics_book_1_middle_school_nl.pdf`: 287 pp (English 280). Errors 0, undefined 0, overfull 0, nullfont 0,
  missing characters 0, `.fls` 14 / 14. TeX Live 2026.
- `tools/check_translation.sh <year> nl`: PASSED for grades 6–9; `tools/gates.sh` green.
- Linker `--check`: every file matches the config. Links: nl 2,466, en 2,749 (*aandeel* was linked 163 times against 30
  in English, *ruil* 33 against 1; both went to STOP, with *opbrengst*, which also means revenue).
- `pdfsweep.py` (reference: this book in fr): Dutch words, names and dataset titles; it found *exports/imports/output*
  kept as English loans in grade 6 (now *export/import/productie* where the glossary says so) and one English chart.
- Figure lint: 0 overlapping labels; six contact sheets read.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Lines left identical to English (French differs) | 15 lines (`twinfix.py`) | chart sources: *series …* → *reeks …* |
| Chart labels printed from a CSV `meta` column | 1 chart | lamp names: explicit `\node`s, as in fr (`metawords.py` now lists these) |
| English loans for glossary terms | 7 lines | *exports* → *export*; one CSV key restored (`y=exports`) |
| `\foreach` label lists, `\text{}` words | 3 | *food: 2.00* → *voedsel: 2.00* |
| Overfull tables | 3 | `\resizebox` (`fittab.py`) |
| TeX accents in sources | 4 | `Jord\`a` → *Jordà* |
| Decimal comma in a parenthesis | 1 | *(13,8)* → *(13.8)* |
| Grammar / spelling (sample) | 2 | see Verdict |

## Not done

- Not read in full; only the 20 sampled passages and every figure.
