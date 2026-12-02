# Translation score: One Economics Book 3, Arabic (`ar`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Arabic (`ar`), Modern Standard Arabic, right to left |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 0 overlapping words |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 278 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 278 calls, **$3.19 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions, 32 chapters; glossary `sources/GLOSSARY_BOOK_3_AR.md`; term config `tools/term_config/book3_ar.py` |

## Verdict

Clear Modern Standard Arabic for first-year university readers, Western digits and `\,` thousands as in the other
Arabic editions; Kestria and the dalen in Latin script, Python and data keys in left-to-right boxes. The sampled
passages keep every value.

## Build and gates

- `build/one_economics_book_3_university_year_1_ar.pdf`: 362 pp (English 396). Errors 0, undefined 0, overfull hbox 0,
  missing characters 0. Two `\vbox` overflows of 2–3 pt in the index columns of the last two pages (nothing clipped,
  checked on the page). TeX Live 2026.
- `tools/check_translation.sh bachelor-1 ar`: PASSED.
- `pdfsweep.py` (reference: `fr`): 7 English word types, dataset titles in source lines and the credits.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Arabic text inside `\babelsublr` with a source title | 4 | `\babelsublr{Penn World Table 11.0 (المتغيرات rgdpna, pop)}` → title and variables in their own `\babelsublr` |
| Display too wide with full Arabic labels | 1 | the deflator identities of ch. 1 (128 pt), short labels in the display |
| English citations and organisation names | ~10 | `sw/arcite.py`; *OECD* → *منظمة التعاون الاقتصادي والتنمية* |
| Wide solution paragraphs | 2 | `\sloppy` |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
