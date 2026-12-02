# Translation score: One Economics Book 4, Indonesian (`id`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Indonesian (`id`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure, 0 flags |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 403 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 403 calls, **$3.42 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 34 chapters + solutions (68 files); glossary `sources/GLOSSARY_BOOK_4_ID.md`; term config `tools/term_config/book4_id.py` |

## Verdict

Correct, plain Indonesian for a second university year: choice under risk, game theory, information, macro dynamics
and econometrics (*ekuivalen kepastian*, *harga keadaan*, *rumah tangga hand-to-mouth*, *kontrak second-best*,
*pengurangan emisi*). The glossary's English loans stay (*folk theorem*, *random walk*, *tit for tat*).

## Build and gates

- `build/one_economics_book_4_university_year_2_id.pdf`: 493 pp (English 455). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-2 id`: PASSED; `tools/gates.sh bachelor-2`: OK.
- Linker `--check`: every file matches. Links id 1,676, en 1,440.
- Figure lint: 0 flags.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Dropped `]` in a `forest` tree | 1 | the bargaining tree of ch. 12 stopped the build (a fatal error no gate sees); a census of all 52 translated forest trees found no other |
| Section misaligned by Haiku | 1 | asset-price solutions lost their `% code:` lines and shifted up a line; realigned by hand |
| English left in prose | 5 | *winner likely.* after its translation, *day 10* in a figure, `\text{long}`, *foresight*, *untask 10000* |
| Invented loanword | 13 | *abatemen* → *pengurangan emisi* (the glossary's word) |
| Term drift | 5 | *mean* → *rata-rata* in two definitions |

## Not done

- Not read in full; 20 sampled passages and the figure lint.
