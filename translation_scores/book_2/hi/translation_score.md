# Translation score: One Economics Book 2, Hindi (`hi`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 2, grades 10–12 (`grade-10` … `grade-12`) |
| **Language** | Hindi (`hi`) |
| **Overall score** | **88 / 100**, sampled: 15 passages (5 per year, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (63), flagged pages read |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 361 calls (translation, retries and repairs); glossary, hand-finished sections and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 361 calls, **$4.25 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 3 years, 40 chapters + solutions (80 files); glossary `sources/GLOSSARY_BOOK_2_HI.md`; term config `tools/term_config/book2_hi.py` |

## Verdict

Clear, correct Hindi for readers aged 15 to 18 (*संतुलन कीमत*, *अवसर लागत*, *वित्तीय मध्यस्थ*, *पाटन-रोधी शुल्क*), danda sentence ends, ASCII digits, `\,` thousands. Kestria, Brenland, the dalen and the kest keep their Latin names.

## Build and gates

- `build/one_economics_book_2_high_school_hi.pdf`: 409 pp (English 416). Errors 0, undefined 0, overfull 0, missing characters 0. XeLaTeX, TeX Live 2026.
- `tools/check_translation.sh <year> hi`: PASSED for grades 10–12, including the Devanagari prose gate and the code twin.
- Linker `--check`: every file matches. Links hi 2,312.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Invented names transliterated | 200+ lines | डैलेन, केस्ट्रिया → dalen, Kestria (`sw/latnames.py`) |
| *Kestrian* adjective left in Latin | 3 | → *Kestria की/के* |
| English left | 5 | a definition title, the run game's *stay*/*run*, a tax-incidence figure's *sellers*/*buyers*, a credits line |
| Ordinal for a number | 2 | *छठे वर्ष* → *वर्ष 6* (number check) |
| Wrong term | 1 | *प्रतिपाटन-विरोधी* (anti twice) → *पाटन-रोधी शुल्क*, glossary too |
| Figure overlap | 1 | a two-line arrow label in the four-box diagram → one line, `\scriptsize` |
| Overfull | 1 | ch. 1, a sentence reworded |
| Hand-finished section | 1 | grade 10 ch. 8, lines re-split |

## Not done

- Not read in full; the sampled passages, the figure lint and the flagged pages.
