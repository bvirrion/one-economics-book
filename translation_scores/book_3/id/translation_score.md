# Translation score: One Economics Book 3, Indonesian (`id`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Indonesian (`id`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (135), 0 flags |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 332 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 332 calls, **$2.43 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 32 chapters + solutions (64 files); glossary `sources/GLOSSARY_BOOK_3_ID.md`; term config `tools/term_config/book3_id.py` |

## Verdict

Correct, plain Indonesian for a first university year of micro, macro and econometrics (*lema Shephard*, *efek
crowding out*, *asumsi rata-rata bersyarat nol*, *transmisi pajak*). The dalen keeps no plural. Python identifiers,
`\texttt` arguments and dataset names stay English.

## Build and gates

- `build/one_economics_book_3_university_year_1_id.pdf`: 415 pp (English 396). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-1 id`: PASSED; `tools/gates.sh bachelor-1`: OK.
- Linker `--check`: every file matches. Links id 1,632, en 1,409.
- Figure lint: 135 figures, 0 flags.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Wrong figure label | 1 | two curves labelled *firm 1* and *Perusahaan 1*; now *perusahaan 1*, *perusahaan 2* |
| English left in prose | 5 | *salience*, *melt*, *to*, a *measure* box name, a dataset name half-translated |
| Haiku addition | 1 | *Satuan itu ...* appended to a definition |
| Term drift | 22 | *lemma* → *lema* (as the Indonesian maths books), *pengusiran* → *crowding out*, *mean bersyarat* → *rata-rata bersyarat* |
| Mid-sentence line split | 1 | a proof's *produk marginal* split around an English *products* |
| Plural of the dalen | 5 | *dalens* → *dalen* |

## Not done

- Not read in full; 20 sampled passages and the figure lint.
