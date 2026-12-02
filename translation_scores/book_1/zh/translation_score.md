# Translation score: One Economics Book 1, Simplified Chinese (`zh`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 1, grades 6–9 (`grade-6` … `grade-9`) |
| **Language** | Simplified Chinese (`zh`), mainland textbook register |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1, five per year), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 0 overlapping words |
| **Date** | 2026-12-01 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 212 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 212 calls, **$1.65 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of grades 6–9; glossary `sources/GLOSSARY_BOOK_1_ZH.md` |

## Verdict

Plain, correct Chinese for readers aged 11 to 15. Money amounts in 万 and 亿 were checked against English
(`sw/wanyi.py`); providers take their Chinese names (世界银行, 欧盟统计局), datasets and cited authors stay Latin, and
so do Brenland, Kestria and the dalen.

## Build and gates

- `build/one_economics_book_1_middle_school_zh.pdf`: 266 pp (English 280). Errors 0, undefined 0, overfull 0, missing
  characters 0. XeLaTeX, TeX Live 2026, Fandol fonts, pinyin index.
- `tools/check_translation.sh grade-{6,7,8,9} zh`: PASSED; term links `--check` clean; `gates.sh` OK.
- `pdfsweep.py` (reference: `fr`): 0 English-only words.

## Defects found and fixed

| Class | Count | Example |
|---|---:|---|
| `\legend` entries joined by ，/、 | 5 | one legend entry the width of the page: two overfull charts, three wrong legends; new `sw/zhlegend.py`, and the zh gate no longer flags a legend's ASCII commas (it had pushed Haiku toward full-width ones) |
| Chart labels read from the CSV | 1 | the lighting chart printed *candle*, *kerosene lamp*: explicit Chinese nodes, as in `fr` |
| Author list with English *and*; year after an ASCII comma | 9 | *Arkes and Blumer, 1985* → *Arkes 与 Blumer，1985* |
| Name inside a dataset name | 1 | *Jordà--Schularick--泰勒* → *…--Taylor* |
| Full stop inside display math | 1 | `\times 100。` → `\times 100.` (math is copied unchanged) |
| Punctuation | 12 | full-width colons and brackets; *每千克.* |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
