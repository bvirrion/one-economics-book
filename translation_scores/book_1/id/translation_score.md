# Translation score: One Economics Book 1, Indonesian (`id`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 1, grades 6–9 (`grade-6` … `grade-9`) |
| **Language** | Indonesian (`id`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (5 per year, seed 1) plus 10 more from grade 6 (the Spanish trial year), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (50), the flagged page read |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 245 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 245 calls, **$1.56 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 30 chapters + solutions (60 files); glossary `sources/GLOSSARY_BOOK_1_ID.md`; term config `tools/term_config/book1_id.py` |

## Verdict

Correct, natural Indonesian for readers aged 11 to 15 (*rumah tangga*, *pendapatan yang dapat dibelanjakan*,
*nilai tambah*, *keunggulan komparatif*), decimal point and `\,` thousands as in the series' other editions.
Kestria, Brenland and the dalen keep their names; *dalen* takes no plural.

## Build and gates

- `build/one_economics_book_1_middle_school_id.pdf`: 295 pp (English 280). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> id`: PASSED for grades 6–9, including the Indonesian prose gate.
- Linker `--check`: every file matches. Links id 2,916, en 2,749.
- Figure lint: 0 flags.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Indonesian prose gate missing from the repo | 1 | `tools/check_indonesian_prose.py` copied from Earth and tuned (source names, region legends, image paths) |
| Orphan English fragment | 1 | *be?* alone on the last line of an exercise (grade 9) |
| *dalens* (no plural in Indonesian) | 4 lines | now *dalen*; sweep `sw/dalens.py` |
| Wrong glossary target | 1 | *terms of trade* → *term of trade*; now *nilai tukar perdagangan* in every id glossary (Book 2 onward) |
| Overflow, figure overlap | 3 | a two-line flow-chart box, a stacked `\text{}` in a display, a shorter tick label |

## Not done

- Not read in full; 20 sampled passages and the figure lint.

## Fixed after closing (2026-11-30)

- *kests* (Kestria's currency) is invariable in Indonesian like *dalen*: the sweep `sw/dalens.py` now covers both; rebuilt 295 pp, 0/0/0.
