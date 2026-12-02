# Translation score: One Economics Book 2, Simplified Chinese (`zh`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 2, grades 10–12 (`grade-10`, `grade-11`, `grade-12`) |
| **Language** | Simplified Chinese (`zh`), mainland textbook register |
| **Overall score** | **88 / 100**, sampled: 21 passages (seed 1, seven per year), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 0 overlapping words |
| **Date** | 2026-12-01 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 283 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 283 calls, **$2.66 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of grades 10–12; glossaries `sources/GLOSSARY_BOOK_2_ZH.md` |

## Verdict

Plain, correct mainland textbook Chinese for readers aged 15 to 18. Millions and billions in 万 and 亿, every one checked
against English (`sw/wanyi.py`); the check caught one real tenfold error (29.3 thousand million written 293 亿, now
2930 亿). Cited authors, datasets, Brenland, Kestria and the dalen stay in Latin letters; game strategies keep the
English labels Top/Bottom/Left/Right that the payoff matrices print.

## Build and gates

- `build/one_economics_book_2_high_school_zh.pdf`: 381 pp (English 416). Errors 0, undefined 0, overfull 0, missing
  characters 0. XeLaTeX, TeX Live 2026, Fandol fonts, pinyin index.
- `tools/check_translation.sh grade-1{0,1,2} zh`: PASSED; term links `--check` clean; `gates.sh` OK.
- `pdfsweep.py` (reference: `fr`): only the game-strategy labels and OPEC/OECD are left.

## Defects found and fixed

| Class | Count | Example |
|---|---:|---|
| 万/亿 conversion wrong by ten | 2 | 293 亿 / 277 亿 → 2930 亿 / 2770 亿 |
| Author list with English *and* | 13 | *Card, Chetty and Weber 2007* → *Card、Chetty 与 Weber 2007* (new `sw/zhcite.py`, applied to every zh year) |
| Full-width comma ending a pgfplotstable `column name=` | 5 | `column name=失业率，fixed` printed "fixed" as a header |
| Glyph missing in Fandol | 4 | 鳀 (anchovy) → 凤尾鱼 |
| English structural names | 8 | *Contents* on every part page, the date on the title page: `\contentsname`, `\today` in `styles/lang/zh.tex` |
| Leftover English terms | 4 | *Current/Financial account* → 经常账户/金融账户; *pengő* → 潘戈 |

## Not done

- Not read in full; 21 sampled passages, the figure lint and the pdfsweep list.
