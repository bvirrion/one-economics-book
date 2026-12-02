# Translation score: One Economics Book 4, Spanish (`es`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Spanish (`es`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (168), 0 flags after fixes |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 367 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 367 calls, **$2.93 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 68 files (course + solutions); glossary `sources/GLOSSARY_BOOK_4_ES.md`; term config `tools/term_config/book4_es.py` |

## Verdict

Correct university Spanish in the pack's register; the sample held no defect. Haiku invented one cross-reference
(`\cref{exo:b2:specification:elasticity}` for *Exercise 7*, a label that does not exist), turned a US *twelfth grade* into the
series' own *año~12*, and wrote one value twice across a line break.

## Build and gates

- `build/one_economics_book_4_university_year_2_es.pdf`: 491 pp (English 455). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-2 es`: PASSED; `tools/gates.sh` green.
- Linker `--check`: every file matches. Links es 1,616, en 1,440.
- Figure lint: 168 figures, 0 flags after fixes; `pdfsweep.py`: only Spanish words in the top list.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Reference to a label that does not exist | 1 | *el ejercicio~7* restored |
| Wrong sense | 1 | US *twelfth grade* → *duodécimo grado* (not the series' *año~12*) |
| Value or fragment doubled or lost | 3 | *rechazarlo, 0.* / *0.*; *yo del momento 0* |
| Dangling article | 1 | *… $25.2021$. El* |
| Decades in words | 2 | *de las décadas de 1970 y 1980* |
| Crowded figure labels | 2 | *Naturaleza* moved; *su exceso / de demanda* |
| Overflow | 1 | tick label *Asoc. de exportación* |

## Not done

- Not read in full; the sampled passages and the figure lint; contact sheets made, not read.

## Fixed after closing

- 2026-11-29 (pt run): the bank-run timeline (ch. 29) labelled its dates *date 0, 1, 2* in English; now *fecha*. Rebuilt 0/0/0.
