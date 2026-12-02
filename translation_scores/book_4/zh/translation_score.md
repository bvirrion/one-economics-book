# Translation score: One Economics Book 4, Simplified Chinese (`zh`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Simplified Chinese (`zh`), mainland textbook register |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: one flag, on running text (p. 342), not a figure |
| **Date** | 2026-12-01 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 501 calls (translation, retries over five passes, a redo, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 501 calls, **$5.46 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of University Year 2; glossary `sources/GLOSSARY_BOOK_4_ZH.md` |

## Verdict

Plain, correct university Chinese (埃奇沃思盒, 提供曲线, 阶段博弈, 最后贷款人). Cited authors keep their Latin
spelling with their accents (Salanié, Gächter, Demirgüç-Kunt, Hortaçsu); author lists use 、 and 与.

## Build and gates

- `build/one_economics_book_4_university_year_2_zh.pdf`: 409 pp (English 455). Errors 0, undefined 0, overfull 0,
  missing characters 0. XeLaTeX, TeX Live 2026, Fandol fonts, pinyin index.
- `tools/check_translation.sh bachelor-2 zh`: PASSED; term links `--check` clean; `gates.sh` OK.
- `pdfsweep.py` (reference: `fr`): only *CAPM* is left.

## Defects found and fixed

| Class | Count | Example |
|---|---:|---|
| Section out of line | 1 | ch. 11: a duplicated `\begin{proof}`, an English line kept and the Exercises heading twice; rebuilt by hand after a redo |
| Display math changed | 1 | `\text{an affine function of }\theta`: reworded around θ to keep the math |
| Author lists with English *and* | 35 | `sw/zhcite.py` |
| Mixed brackets and ASCII commas | 5 | (不进入，默许) → （不进入，默许）; a `\foreach` label |
| English left | 3 | *statsmodels randhie dataset*; figure labels of the penalty-kick and inspection games |
| Accent written half in LaTeX | 2 | Demirgü\c{c} → Demirgüç; Horta\c{c}su → Hortaçsu |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
