# Translation score: One Economics Book 2, Portuguese, Brazilian (`pt`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 2, grades 10–12 (`grade-10`, `grade-11`, `grade-12`) |
| **Language** | Portuguese, Brazilian (`pt`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (6–7 per year, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (67), 0 flags |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 317 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 317 calls, **$2.12 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 40 chapters + solutions (80 files); glossary `sources/GLOSSARY_BOOK_2_PT.md`; term config `tools/term_config/book2_pt.py` |

## Verdict

Natural Brazilian Portuguese for readers aged 15 to 18: impersonal course text, *você* imperatives in exercises
(*Calcule*, *Explique*), decimal point and `\,` thousands as the card asks. Haiku wrote decimal commas in three grade-12
files; the sweeps restored the points. The pilot's sweeps found no contraction split across a line (`ptcontract.py`), and
the sample of 20 passages had nothing to fix. The coordinator's work was layout: the four-point frame of the model
boxes (grade 10, ch. 1) grew to four-line boxes and its dashed *revisar as hipóteses* arrow sat on the text, now routed
round the left side; a table's headers, a legend and a three-formula display were narrowed.

## Build and gates

- `build/one_economics_book_2_high_school_pt.pdf`: 449 pp (English 416). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> pt`: PASSED for all three years; `tools/gates.sh` green.
- Linker `--check`: every file matches. Links pt 2,103, en 1,947.
- Figure lint: 0 flags in 67 figures.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Decimal commas | 3 files (grade 12) | *2,6\,\%* → *2.6\,\%* (sweep) |
| Orphan English word | 1 | *so $G$* → *logo $G$* |
| Figure overlap | 1 | the four-point frame's dashed arrow label |
| Overflow | 3 | composite-index table headers in two lines; *mensalidades*; label spaces in a display |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
