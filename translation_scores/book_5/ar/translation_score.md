# Translation score: One Economics Book 5, Arabic (`ar`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Arabic (`ar`), Modern Standard Arabic, right to left |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 0 flags |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 343 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run, no subagents |
| **Canon** | English "verified and read" (2026-11-21); not re-verified here. |
| **Tokens** | 343 calls, **$4.06 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of `bachelor-3`; glossary `sources/GLOSSARY_BOOK_5_AR.md` |

## Build and gates

- `build/one_economics_book_5_university_year_3_ar.pdf`: 432 pp (English 470). Errors 0, undefined 0, overfull 0,
  missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-3 ar`: PASSED. `sw/foreachcount.py` and `sw/legendcount.py`: 0.
- `pdfsweep.py` (reference: `fr`): *OECD*, *Eurosystem* and *bundled* (dataset titles in the credits), *GDP* in an axis
  formula (math is code-twinned, as in French).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| *و* stranded at a line end (prints detached) | ~770 across all Arabic books of both series | moved to the next line; before a Latin word it keeps the run's space (*و Kestria*) |
| English author lists in source credits | 11 | *Flyvbjerg, Holm and Buhl (2002)* → *فلايفبيرغ وهولم وبول (2002)* |
| Legend entries merged or empty | 2 | `{قبل}, , {بعد}`; `المتغيرات الأداتية، المربعات الصغرى` |
| `{,}` thousands left in prose after *و*; one turned into a decimal | 26 + 1 | *3.010* for 3,010 (also in `id`) |
| A comment split across lines (its value would print) | 1 | `% output:` / `cluster_sim` |
| Gloss added inside an equation | 1 | ch. 11 ERP |
| Overfull lines | 4 | long `\text{}` in a proof, table headers (*خ.م.*, *الناتج$_o$*), one solution |
| Grammar | 1 | ch. 31 *فكما تبيّن في … أنّ* |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
