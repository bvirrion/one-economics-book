# Translation score: One Economics Book 5, Portuguese, Brazilian (`pt`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Portuguese, Brazilian (`pt`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (171), 0 flags |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 506 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 506 calls, **$2.87 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 72 files (course + solutions); glossary `sources/GLOSSARY_BOOK_5_PT.md`; term config `tools/term_config/book5_pt.py` |

## Verdict

Correct Brazilian Portuguese for the third university year: causal-inference methods, trade, open-economy macro,
public economics, labour and industrial organisation. The run's sweeps did most of the work here: 39 references to the
University Year 1 and 2 volumes rewritten as ordinals (`volyear.py`), 35 + 8 evidence grades (*Grade 2*, ch. 6's
scale) written as *grau*, not as a school year (`evgrade.py` and eight lowercase tags by hand), and 89 chart labels
that read `{English | Portuguese}`. The last came from the coordinator's label map, not from the sections: Haiku
answered 87 lines of the map draft with both columns; the map is repaired, `map_draft.py` now keeps only the last
field, and `bilabel.py` checks every year. Brazilian econometrics keeps *complier*, *always-taker*, *never-taker* and
*MQ2E* (2SLS), as the glossary says.

## Build and gates

- `build/one_economics_book_5_university_year_3_pt.pdf`: 496 pp (English 470). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-3 pt`: PASSED; `tools/gates.sh` green.
- Linker `--check`: every file matches. Links pt 1,178, en 1,044.
- Figure lint: 0 flags in 171 figures.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Chart labels `{English \| Portuguese}` | 89 | *{Slovakia \| Eslováquia}* → *{Eslováquia}* |
| Evidence grade written as a school year | 43 | *ano~2* → *grau~2* |
| *Year N* volume written as a grade | 39 | *volume do segundo ano* |
| Contraction split across a line | 4 | *em cerca de / o valor* → *em cerca / do valor* (the `de` case is new in `ptcontract.py`; it found 5 more in other pt books) |
| French spaced punctuation | 2 | `frleak.py` |
| Overflow | 10 | the 89 doubled labels (7); table headers *e.p.*; a chart at the French width; a proof |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
