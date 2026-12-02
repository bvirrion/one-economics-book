# Translation score: One Economics Book 3, Simplified Chinese (`zh`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Simplified Chinese (`zh`), mainland textbook register |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 0 overlapping words |
| **Date** | 2026-12-01 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 465 calls (translation, retries over four passes, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 465 calls, **$4.03 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of University Year 1; glossary `sources/GLOSSARY_BOOK_3_ZH.md` |

## Verdict

Plain, correct mainland textbook Chinese. Millions and billions are written in 万 and 亿 as the series card asks
(379,562 million → 3\,795.62 亿); all 87 such numbers were checked against English (`draft/pilot-ml/sw/wanyi.py`).
Decades read 20 世纪 90 年代. Cited authors, datasets (Penn World Table, Jordà–Schularick–Taylor Macrohistory
Database), Brenland, Kestria and the dalen stay in Latin letters; providers take their Chinese names (世界银行).

## Build and gates

- `build/one_economics_book_3_university_year_1_zh.pdf`: 359 pp (English 396). Errors 0, undefined 0, overfull 0,
  missing characters 0. XeLaTeX, TeX Live 2026, Fandol fonts, pinyin index (upmendex).
- `tools/check_translation.sh bachelor-1 zh`: PASSED; term links `--check` clean; `gates.sh` OK.
- `pdfsweep.py` (reference: `fr`): no English left in the text (three hits are PDF anchor names).

## Defects found and fixed

| Class | Count | Example |
|---|---:|---|
| Invented names transliterated | 28 | 布伦兰, 布伦穆尔, 克斯特里亚, 达伦 → Brenland, Brenmoor, Kestria, dalen (new `sw/zhnames.py`, in `year.sh`) |
| Name sweep inside a dataset name | 8 | *Jordà--Schularick--Taylor* → *…--泰勒*: restored, and `zh_sweeps.py` now leaves Latin name chains alone |
| English line left after the Chinese | 4 | *dalens a year.*, *larger.*, *constraints bind.*, a whole solution line |
| Thousands comma inside math turned into a dot | 2 | `$11,749.6\%$` → `$11.749.6\%$` |
| Box name left in English | 1 | *measure 框* → “如何测量”框 |
| Overfull | 1 | a pooled-proportion solution: the zh entries now use a 6em emergency stretch |
| Credits | 1 | *Datasets bundled with statsmodels* (also fixed in `hi` and `ar`) |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
