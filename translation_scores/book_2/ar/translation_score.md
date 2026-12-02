# Translation score: One Economics Book 2, Arabic (`ar`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 2, grades 10–12 (`grade-10` … `grade-12`) |
| **Language** | Arabic (`ar`), Modern Standard Arabic, right to left |
| **Overall score** | **88 / 100**, sampled: 21 passages (seed 1; 7 per year), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 0 overlapping words; the multipliers chart read on the page |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 234 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 234 calls, **$2.64 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of three years; glossary `sources/GLOSSARY_BOOK_2_AR.md`; term config `tools/term_config/book2_ar.py` |

## Verdict

Clear Modern Standard Arabic for readers aged 15 to 18, imperative in exercises, Western digits as in the other Arabic
editions of the family. Kestria, Brenland and the dalen stay in Latin script; OPEC and the OECD take their Arabic names
(*أوبك*, *منظمة التعاون الاقتصادي والتنمية*). The sampled passages keep every value; one grammar slip fixed (*أما … فهي*).

## Build and gates

- `build/one_economics_book_2_high_school_ar.pdf`: 389 pp (English 416). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> ar`: PASSED for grades 10–12.
- `pdfsweep.py` (reference: `fr`): 5 English word types, dataset names in the credits and *Labour Force Survey*.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Table options merged into a column name by an Arabic comma | 5 | *السنة، int detect* printed in two tables (grade 12 ch. 10, 12) |
| Weekend-problem title and part headings left in English | 4 | grade 11 ch. 13 *Weekend problem --- money creation…*, *Part II --- All banks* |
| English citations and source lines | 9 | *Duflo, Kremer and Robinson 2008* → *Duflo وKremer وRobinson، 2008* (`sw/arcite.py`); WDI indicator names |
| Strategy names Latin in solutions, Arabic in exercises | 9 | *Top*, *Right* → *الأعلى*, *اليمين*; *(stay, stay)* → *(البقاء، البقاء)* |
| English terms in prose | 13 | *T-account*, *OPEC*, *OECD*, *Kestrian*, *Acid Rain Program* |
| Wide tables and paragraphs | 5 | two-line headers with `\shortstack`; three `\sloppy` paragraphs |

## Not done

- Not read in full; 21 sampled passages, the figure lint and the pdfsweep list.
