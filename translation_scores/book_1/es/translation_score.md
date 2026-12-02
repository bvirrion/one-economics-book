# Translation score: One Economics Book 1, Spanish (`es`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 1, grades 6–9 (`grade-6` … `grade-9`) |
| **Language** | Spanish (`es`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (5 per year, seed 1) plus 10 more from grade 6 (the Spanish trial year), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (50), the flagged page read |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 226 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 226 calls, **$1.18 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 30 chapters + solutions (60 files); glossary `sources/GLOSSARY_BOOK_1_ES.md`; term config `tools/term_config/book1_es.py` |

## Verdict

Natural, correct Spanish for readers aged 11 to 15, in the register of the Spanish pack: impersonal *se* in the text and
*Calcúlese / Explíquese* in exercise stems, never *tú* or *usted*. Brenland, Kestria and the dalen keep their names;
the decimal point is kept and thousands are thin spaces, as in every edition of the series. The sample held one
defect, a terse item (*Calcúlese dentro de veinte años*), now explicit. Haiku cut one sentence short in grade 8
(*que recibe ...* in place of a full clause), and that line has been rewritten.

## Build and gates

- `build/one_economics_book_1_middle_school_es.pdf`: 289 pp (English 280). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> es`: PASSED for all four years; `tools/gates.sh` green.
- Linker `--check`: every file matches. Links es 2,677, en 2,749.
- Figure lint: 1 flag in 50 figures (the lamp chart), fixed and the page re-read.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Chart labels printed from a CSV left in English | 1 chart | the lamp chart sets `nodes near coords` on the axis, which `datlabels.py` does not read; explicit Spanish nodes |
| Truncated sentence | 1 | grade 8 ch. 07: *que recibe ...* |
| Number written twice | 1 | *1\,850 niños* after a math span ending in 1\,850 |
| Figure labels left in English | 4 | *La demanda aumenta / disminuye …* |
| Crowded or clipped labels | 3 | lamp chart labels moved; *Comer fuera* |
| Terse exercise item | 1 | *Calcúlese la misma tasa dentro de veinte años* |

## Not done

- Not read in full; the sampled passages and the figure lint; contact sheets made, not read.
