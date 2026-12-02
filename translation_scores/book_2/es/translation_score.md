# Translation score: One Economics Book 2, Spanish (`es`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 2, grades 10–12 (`grade-10`, `grade-11`, `grade-12`) |
| **Language** | Spanish (`es`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (6–7 per year, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (66), 0 flags |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 281 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 281 calls, **$2.07 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 40 chapters + solutions (80 files); glossary `sources/GLOSSARY_BOOK_2_ES.md`; term config `tools/term_config/book2_es.py` |

## Verdict

Natural, correct Spanish for readers aged 15 to 18, in the register of the Spanish pack (impersonal *se*,
*Calcúlese / Explíquese*). The sample held two references to grades written off the card (*11.º año*, *6.º a 9.º año*),
now *año~11* and *los años 6--9*. Haiku's faults in this book were mostly typographic: decimal commas in one solution,
decades written as words (*los años sesenta*), now *la década de 1960* as the card asks, and one solution item
dropped whole.

## Build and gates

- `build/one_economics_book_2_high_school_es.pdf`: 453 pp (English 416). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> es`: PASSED for all three years; `tools/gates.sh` green.
- Linker `--check`: every file matches. Links es 2,118, en 1,947.
- Figure lint: 0 flags in 66 figures.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Cost-curve labels not matching the text's symbols | 15 | figures said *CMT*, *CTMe*, *CMe* for one curve while the math says $\mathit{ATC}$; now ATC, AVC, AFC, MC, MR as in the text (new sweep `costlabels.py`; the same defect fixed in fr and nl) |
| Decimal comma | 4 | `269{,}8` → `269.8` |
| Decades in words | 8 | *los años sesenta* → *la década de 1960* |
| Solution item dropped | 1 | *(«injusto»). 5.~Positivo.* restored |
| English left in a solution or a figure | 3 | *so*, *sellers/buyers* |
| Overflow | 3 | table headers *puesto (renta)*; *dalens/docena* |

## Not done

- Not read in full; the sampled passages and the figure lint; contact sheets made, not read.
