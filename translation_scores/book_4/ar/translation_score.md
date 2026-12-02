# Translation score: One Economics Book 4, Arabic (`ar`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Arabic (`ar`), Modern Standard Arabic, right to left |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 2 flags, checked on the page (rotated edge labels, an arrow label) |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 295 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run, no subagents |
| **Canon** | English "verified and read" (2026-11-21); not re-verified here. |
| **Tokens** | 295 calls, **$3.67 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of `bachelor-2`; glossary `sources/GLOSSARY_BOOK_4_AR.md` |

## Build and gates

- `build/one_economics_book_4_university_year_2_ar.pdf`: 416 pp (English 455). Errors 0, undefined 0, overfull 0,
  missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-2 ar`: PASSED. `sw/foreachcount.py` and `sw/legendcount.py`: 0.
- `pdfsweep.py` (reference: `fr`): *CAPM* (the acronym the definition gives) and *Eurosystem* (a dataset title in the credits).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Empty legend entries (`{A}, , {B}`): labels shifted onto the wrong curve, one build stop | 3 | ch. 5, ch. 15 (two); `sw/legendcount.py` added and run over every series |
| Latin-Cyrillic hybrid word | 21 | *الكapтلات* for *الكارتلات* (39 missing glyphs) |
| Half-Latin word | 1 | *الكartل* |
| English author pairs in citations | 5 | `\babelsublr{Dyer, Kagel and Levin (1989)}` → *داير وكاغل وليفين (1989)* |
| Strategy names left English in a solution | 8 | *(In, Accommodate)* → *(دخول، تكيّف)*, as the game tree labels them |
| Dropped clause | 1 | ch. 26: "tightness rises by 11.6 per cent" |
| Figure labels | 3 | *و* stranded at a line end; decade ticks printed *1970s* |
| Small fixes | 3 | `;` after Arabic, *statsmodels' AutoReg*, *Hadza (small camp)* |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
