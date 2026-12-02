# Translation score: One Economics Book 4, Hindi (`hi`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Hindi (`hi`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (164), flagged pages read |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 507 calls (translation, retries and repairs); glossary, hand-finished sections and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 507 calls, **$5.30 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 34 chapters + solutions (68 files); glossary `sources/GLOSSARY_BOOK_4_HI.md`; term config `tools/term_config/book4_hi.py` |

## Verdict

Correct university Hindi (*प्रसरण*, *उप-खेल-पूर्ण संतुलन*, *प्रतिकूल चयन*, *एफ़ाइन*), danda sentence ends, math and code
identical to English. Haiku had the most trouble with this book's long proofs: one section came back with its paragraphs
merged and half in English, and was translated again.

## Build and gates

- `build/one_economics_book_4_university_year_2_hi.pdf`: 446 pp (English 455). Errors 0, undefined 0, overfull 0,
  missing characters 0. XeLaTeX, TeX Live 2026. The title page date of a local build is now Hindi (*30 नवंबर 2026*).
- `tools/check_translation.sh bachelor-2 hi`: PASSED, including the Devanagari prose gate and the code twin.
- Linker `--check`: every file matches. Links hi 1,932.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Rejected sections | 4 | ch. 6 §4 re-run (merged paragraphs); ch. 3 display, ch. 6 proposition title, ch. 11 game labels by hand |
| Latin full stop for danda | 9 | ch. 5 *एकमात्र मॉडल.* |
| English left | 8 | *affine*, *point games*, *matching pennies*, *bundled data*, a Grunfeld credit, *randhie dataset* |
| Markdown backticks | 4 lines | ch. 12 definitions wrapped in `` ` `` |
| Value printed twice / inverted postposition | 2 | solutions ch. 21 *0.874 … 0.874*; solutions ch. 2 *\dal{1585.7} के लिए $n = 1$* |
| Overfull | 2 | two solutions set `\sloppy` locally |
| Invented names transliterated | 72 lines | `sw/latnames.py` |

## Not done

- Not read in full; the sampled passages, the figure lint and the flagged pages.
- Citations keep Latin author lists joined by *and*, as in the other Hindi books.
