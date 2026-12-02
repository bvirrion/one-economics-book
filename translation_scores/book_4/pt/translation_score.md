# Translation score: One Economics Book 4, Portuguese, Brazilian (`pt`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Portuguese, Brazilian (`pt`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (167), 0 flags after fixes |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 427 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 427 calls, **$2.79 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 68 files (course + solutions); glossary `sources/GLOSSARY_BOOK_4_PT.md`; term config `tools/term_config/book4_pt.py` |

## Verdict

Correct, fluent Brazilian Portuguese for a second university year: expected utility, asset prices, general
equilibrium, games, growth, macroeconomic policy and econometrics. The new `volyear.py` sweep rewrote 21 references to
the University Year 1 and 3 volumes that Haiku had written as school grades (*volume do ano~1* → *volume do primeiro
ano*). The sample of 20 passages needed no change. Two misses that every edition shared or nearly shared: the
bank-run timeline's *date 0, 1, 2* (left English in `es` and `nl` too, fixed in all three) and a regression
superscript *long* beside a translated *curto*.

## Build and gates

- `build/one_economics_book_4_university_year_2_pt.pdf`: 482 pp (English 455). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-2 pt`: PASSED; `tools/gates.sh` green.
- Linker `--check`: every file matches. Links pt 1,556, en 1,440.
- Figure lint: 0 flags in 167 figures.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| *Year N* volume written as a grade | 21 | *volume do terceiro ano* |
| Figure label left in English | 2 | *date \t* → *data \t* (also `es` *fecha*, `nl` *tijdstip*); *long* → *longo* |
| Figure overlap | 2 | the planner/market diagram (*seu excesso de demanda*); *Natureza* moved below the node |
| Contraction split across a line | 1 | *sob risco em / a teoria* → *sob risco / na teoria* |
| Section left after five passes | 1 | a pure-math solution line, given its verb |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
