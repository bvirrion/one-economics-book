# Translation score: One Economics Book 1, Hindi (`hi`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 1, grades 6–9 (`grade-6` … `grade-9`) |
| **Language** | Hindi (`hi`) |
| **Overall score** | **88 / 100**, sampled: 15 passages (5 per year from grades 6–8, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (52), 0 flags |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 244 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 244 calls, **$1.85 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 30 chapters + solutions (60 files); glossary `sources/GLOSSARY_BOOK_1_HI.md`; term config `tools/term_config/book1_hi.py` |

## Verdict

Clear, correct Hindi for readers aged 11 to 15 (*अवसर लागत*, *डूबी लागत*, *विनिमय अनुपात*, *संतुलन कीमत*), danda
sentence ends, ASCII digits, `\,` thousands. Kestria, Brenland, the dalen and the kest keep their Latin names, as the
series card says; author names in citations stay Latin, joined by और. A few renderings are stiff (*पकड़ने की
प्रक्रिया* for "catching up").

## Build and gates

- `build/one_economics_book_1_middle_school_hi.pdf`: 275 pp (English 280). Errors 0, undefined 0, overfull 0, missing
  characters 0. XeLaTeX, TeX Live 2026.
- `tools/check_translation.sh <year> hi`: PASSED for grades 6–9, including the Devanagari prose gate.
- Linker `--check`: every file matches. Links hi 2,624.
- Figure lint: 52 figures, 0 flags.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Invented names transliterated | 121+ lines | डैलेन, केस्ट्रिया, ब्रेनलैंड → dalen, Kestria, Brenland (`sw/latnames.py`) |
| Danda inside display math | 1 | `}}।` → `}}.` (the code-twin gate compares math) |
| English left | 4 | *million* (3, → मिलियन), *The share* (1) |
| Tick labels from English CSV keys | 2 axes | quintiles (`symticks.py`, map entries) |
| Credits page | 13 | *Chapter~\ref* → `\omnameChapter`, *public domain* → सार्वजनिक डोमेन |
| Gender agreement | 1 | *अंडों का थोक कीमत* → *की* |
| Prose gate false hits | ~300 | invented names, dataset codes and titles, citations: now allowed or blanked |

## Not done

- Not read in full; 15 sampled passages and the figure lint.
