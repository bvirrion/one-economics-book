# Translation score: One Economics Book 5, Simplified Chinese (`zh`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Simplified Chinese (`zh`), mainland textbook register |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 0 overlapping words |
| **Date** | 2026-12-01 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 482 calls (translation, retries over five passes, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 482 calls, **$4.15 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of University Year 3; glossary `sources/GLOSSARY_BOOK_5_ZH.md` |

## Verdict

Plain, correct university Chinese. Econometric terms follow Chinese usage (工具变量, 双重差分, 断点回归; logit, probit
and Hessian 矩阵 in Latin letters, as Chinese texts write them). Economists take their usual Chinese names (卢卡斯之谜,
柯布-道格拉斯); cited authors, datasets and series codes stay Latin.

## Build and gates

- `build/one_economics_book_5_university_year_3_zh.pdf`: 419 pp (English 470). Errors 0, undefined 0, overfull 0,
  missing characters 0. XeLaTeX, TeX Live 2026, Fandol fonts, pinyin index.
- `tools/check_translation.sh bachelor-3 zh`: PASSED; term links `--check` clean; `gates.sh` OK.
- `pdfsweep.py` (reference: `fr`): only *Hessian* and the GDP$_o$/GDP$_d$ table headers are left.

## Defects found and fixed

| Class | Count | Example |
|---|---:|---|
| 万/亿 conversion wrong by ten | 2 | 358 million → 3580 万 (now 3.58 亿); 0.05 billion → 0.05 亿 (now 0.5 亿) |
| Authors transliterated | 5 | 若尔达、夏里克与泰勒 → Jordà、Schularick 与 Taylor; 詹森 → Jensen |
| Line printed twice | 1 | a solution sentence repeated on the next line (new `sw/duptail.py`; also found 5 more in zh and 3 in nl/ar) |
| Display math changed | 1 | `\mathrm{ERP}` → `\text{有效保护率}`, restored |
| English left | 6 | *35.5 thousand workers*, *BACI flows*, *release 6*, *Wahba's NSW files*; table headers *Good*, *Model*, *Variable* |
| Overfull table | 1 | gravity estimates: 国内生产总值$_o$ headers → GDP$_o$ |
| Unit phrases | 4 | 以 10 亿 dalen 为单位 → 以十亿 dalen 为单位 (now in `sw/zhnames.py`) |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
