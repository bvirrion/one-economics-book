# Translation score: One Economics Book 1, Portuguese (`pt`, Brazilian)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 1, grades 6–9 (`grade-6` … `grade-9`) |
| **Language** | Portuguese (`pt`, Brazilian) |
| **Overall score** | **88 / 100**, sampled: 20 passages (5 per year, seed 1) plus 12 more from grade 6 (the Portuguese trial year), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (49), 0 flags |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 254 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 254 calls, **$1.14 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 30 chapters + solutions (60 files); glossary `sources/GLOSSARY_BOOK_1_PT.md`; term config `tools/term_config/book1_pt.py` |

## Verdict

Natural, correct Brazilian Portuguese for readers aged 11 to 15, in the register of the Portuguese pack: impersonal
text, *você* imperatives in exercise stems (*Calcule*, *Use o gráfico*), never *tu*. Brenland, Kestria and the dalen keep
their names; the decimal point is kept and thousands are thin spaces. Dollar amounts read *US\$~3.00*, clearer for a
Brazilian reader than a bare *\$*; *the 1500s* is rendered by the century (*séculos XVI e XVII*), which is correct. The
sample held one defect: an uncontracted *por os* split over a line break (now *pelos*; new report sweep
`ptcontract.py`, which found no other).

## Build and gates

- `build/one_economics_book_1_middle_school_pt.pdf`: 288 pp (English 280). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> pt`: PASSED for grades 6–9; `tools/gates.sh` green.
- Linker `--check`: every file matches. Links pt 2,714, en 2,749.
- Figure lint: 49 figures, 0 flags; `pdfsweep.py`: only Portuguese words in the top list.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Chart label left in English | 2 | *Dólares por pessoa* |
| Uncontracted preposition | 1 | *divididos pelos trabalhadores* |
| Overflow | 5 | an elasticity chart's long tick labels (*Refeições fora de casa*) and x label; wrapped paragraphs |

## Not done

- Not read in full; 32 sampled passages and the figure lint; contact sheets made, not read.
