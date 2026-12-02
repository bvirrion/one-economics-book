# Translation score: One Economics Book 3, Spanish (`es`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Spanish (`es`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (131), 0 flags after fixes |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 294 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 294 calls, **$1.83 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 64 files (course + solutions); glossary `sources/GLOSSARY_BOOK_3_ES.md`; term config `tools/term_config/book3_es.py` |

## Verdict

Correct university Spanish in the pack's register. The sample held no defect. Haiku's faults were structural: a box
title left without its closing bracket (`\begin{measure}[…`, a fatal build error), two citation lines reduced to `=`,
a chart caption that lost its years, and three dropped fragments (*de 1996*, *parte 2*, half a definition merged into
the line above). It wrote *TFP* where the Spanish text defines *PTF*.

## Build and gates

- `build/one_economics_book_3_university_year_1_es.pdf`: 419 pp (English 396). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-1 es`: PASSED; `tools/gates.sh` green.
- Linker `--check`: every file matches. Links es 1,449, en 1,409.
- Figure lint: 131 figures, 0 flags after fixes; `pdfsweep.py`: only Spanish words in the top list.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Fatal LaTeX (unclosed box title) | 1 | `\begin{measure}[Índices de cesta fija y encadenados]` |
| Citation line replaced by `=` | 2 | ch. 14: *2019). % ledger* restored |
| Lost numbers or fragments | 4 | caption *1952--2019*; *de 1996*; *parte 2* |
| Abbreviation not the text's | 2 | *TFP* → *PTF* in a caption and a legend |
| English left | 3 | weekend-problem title; source variables (*variables labsh…*, as fr) |
| Decades in words | 2 | *los años setenta* → *la década de 1970* |
| Overflow | 1 | legend *Alim. en el hogar*, *Comer fuera*, *Ocio* |

## Not done

- Not read in full; the sampled passages and the figure lint; contact sheets made, not read.
