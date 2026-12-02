# Translation score: One Economics Book 3, Dutch (`nl`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Dutch (`nl`) |
| **Overall score** | **88 / 100**, sampled: 20 passages, seed 1, not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure seen on a contact sheet |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 371 calls (translation, retries, repairs, `twinfix`, table map); glossary drafted by `claude-haiku-5-5` from the French glossary and reviewed by the coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | **371 calls, $2.27 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 32 chapters + solutions (64 files); glossary `sources/GLOSSARY_BOOK_3_NL.md`; term config `tools/term_config/book3_nl.py` (STOP from the English list, 34 forms) |

## Verdict

Correct, readable university Dutch. The 20 sampled passages held no meaning error. Code, listings and outputs stay
English, as in every edition. *Input* and *output* stay as Dutch economics writes them (loanwords in Van Dale);
*output gap* is *outputgap*. Formulas keep the English symbols (*AC*, *MC*), as in French.

## Build and gates

- `build/one_economics_book_3_university_year_1_nl.pdf`: 418 pp (English 396). Errors 0, undefined 0, overfull 0,
  missing characters 0, `.fls` 64 / 64. TeX Live 2026.
- `tools/check_translation.sh bachelor-1 nl`: PASSED (code twin included); `tools/gates.sh` green.
- Links: nl 1,418, en 1,409. Figure lint: 0 overlapping labels; 18 contact sheets read (sheets 6–16 are the
  Python chapters, sampled).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| English cells in CSV tables (`\pgfplotstabletypeset`) | 2 tables (also 17 columns in French Books 2–5) | *Calm ordinary days* → *Rustige gewone dagen*; `sw/tabfix.py` |
| Lines left identical to English | 33 | `twinfix.py` |
| Untranslated words in data sources | several | *(variabelen rgdpe, pop)*; *Fed-beleidsrente*; *Productie $Y$* |
| Bad regex insertion (coordinator) | ~10 | *variabelen* inside `sqrt(x)`, axis units, `\index` key: all reverted, code parentheses checked against English |
| Numbers (NUMDIFF) | 1 | caption year *2012.* restored (05-consumer-choice) |

## Not done

- Not read in full; only the 20 sampled passages and every figure.
