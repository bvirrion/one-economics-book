# Translation score: One Economics Book 2, Indonesian (`id`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 2, grades 10–12 (`grade-10`, `grade-11`, `grade-12`) |
| **Language** | Indonesian (`id`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (6–7 per year, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (66), 0 flags |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 272 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 272 calls, **$2.13 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 40 chapters + solutions (80 files); glossary `sources/GLOSSARY_BOOK_2_ID.md`; term config `tools/term_config/book2_id.py` |

## Verdict

Correct, natural Indonesian for readers aged 15 to 18 (*keunggulan komparatif*, *elastisitas*, *surplus konsumen*,
*kesenjangan output*, *nilai tukar perdagangan*). The glossary keeps the loanwords Indonesian economics uses
(*output*, *input*, *crowding out*, *deflator*). Institutions and datasets keep their English names, as in every edition.

## Build and gates

- `build/one_economics_book_2_high_school_id.pdf`: 466 pp (English 416). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> id`: PASSED for grades 10–12, including the Indonesian prose gate.
- Linker `--check`: every file matches. Links id 2,299, en 1,947.
- Figure lint: 0 flags.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Wrong glossary target | 7 lines | *term of trade* (English fragment) → *nilai tukar perdagangan*, fixed in the glossary for Books 3–5 too |
| Currency plurals | 50+ lines | *dalens*, *kests* → *dalen*, *kest* (`sw/dalens.py`) |
| Chapter title left in English | 1 | *Elasticities* → *Elastisitas* |
| Figure label list printed in English | 1 | `\foreach {sellers, buyers}` → *penjual*, *pembeli* |
| Term mismatch formula/text | 1 | Taylor rule: *kesenjangan produksi* vs *gap* → *kesenjangan output* in both |
| Credit descriptor left in English | 2 | *international energy statistics*, *capture fisheries production* |
| Overflow | 2 | a table's headers stacked, a hyphenation hint |

## Not done

- Not read in full; 20 sampled passages and the figure lint.
