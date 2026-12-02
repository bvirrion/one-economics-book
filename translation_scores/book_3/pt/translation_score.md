# Translation score: One Economics Book 3, Portuguese, Brazilian (`pt`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Portuguese, Brazilian (`pt`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (130), 0 flags after fixes |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 411 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 411 calls, **$2.01 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 64 files (course + solutions); glossary `sources/GLOSSARY_BOOK_3_PT.md`; term config `tools/term_config/book3_pt.py` |

## Verdict

Correct, fluent Brazilian Portuguese for a first university year in economics, with the usual Brazilian loanwords
(*markup*, *markdown*, *payoff*) kept as Brazilian textbooks keep them. Haiku's faults were local and caught by the sweeps
or the gate: four contractions split across a line (*dividida em / as* → *dividida / nas*), a number broken in two
(*2.40.01* for 240.01), a weekend-problem title left in English, and a duplicated English line in an exercise. The
run-wide defect seen in Spanish came back here: eight references to the University Year 2 and 3 volumes written as
school grades (*ano~2*), now *segundo ano* / *terceiro ano*; `volyear.py` now does this for every es and pt year.

## Build and gates

- `build/one_economics_book_3_university_year_1_pt.pdf`: 412 pp (English 396). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-1 pt`: PASSED; `tools/gates.sh` green.
- Linker `--check`: every file matches. Links pt 1,488, en 1,409.
- Figure lint: 0 flags in 130 figures.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| *Year N* volume written as a grade | 8 | *(ano~2)* → *(segundo ano)* |
| Contraction split across a line | 4 | *nula em / a quantidade* → *nula / na quantidade* |
| Title left in English | 3 | *Weekend problem --- a layoff and a reform*; *Markup* → *Markup de preço* |
| Dataset codes identical to English | 2 | *(variáveis labsh, rgdpe, pop)* |
| Broken number, duplicated English line | 2 | *2.40.01* → *240.01* |
| Overflow | 1 | the spending-shares chart, at the French width with short legend entries |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
