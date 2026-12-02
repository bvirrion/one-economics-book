# Translation score: One Economics Book 3, Hindi (`hi`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Hindi (`hi`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (116), flagged pages read |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 594 calls (translation, retries and repairs); glossary, hand-finished sections and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 594 calls, **$4.44 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 32 chapters + solutions (64 files); glossary `sources/GLOSSARY_BOOK_3_HI.md`; term config `tools/term_config/book3_hi.py` |

## Verdict

Correct university Hindi (*अधिमान*, *उत्तल*, *सीमांत प्रतिस्थापन दर*, *अवस्फीतिक*), danda sentence ends, math and code identical to English. A few sentences keep an English word order (ch. 27).

## Build and gates

- `build/one_economics_book_3_university_year_1_hi.pdf`: 382 pp (English 396). Errors 0, undefined 0, overfull 0, missing characters 0. XeLaTeX, TeX Live 2026.
- `tools/check_translation.sh <year> hi`: PASSED for bachelor-1, including the Devanagari prose gate and the code twin.
- Linker `--check`: every file matches. Links hi 1,564.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Hand-finished sections | 2 | ch. 3 course and ch. 4 solutions: Haiku had put each sentence on its first line, then padded the next lines with paraphrases and added math |
| Math order differs from English | 5 lines | ch. 3 exercises, rephrased |
| English left | 4 | ch. 22 title, *deflator*, *Penn table*, *release 6* |
| Danda after a Latin acronym | 2 | *उपयोगिता और MRS.* headings |
| Dot thousands | 3 | ch. 16 *10.000* → `10\,000` |
| Overfull | 3 | a display shortened (*अवस्फीतिक*), two solutions set `\sloppy` locally |
| Invented names transliterated | 98 lines | `sw/latnames.py` |

## Not done

- Not read in full; the sampled passages, the figure lint and the flagged pages.
