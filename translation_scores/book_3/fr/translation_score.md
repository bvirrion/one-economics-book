# Translation score: One Economics Book 3, French (`fr`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 3, University Year 1 (`bachelor-1`) |
| **Language** | French (`fr`) |
| **Overall score** | **88 / 100**, sampled: 20 passages, seed 1, not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure on a contact sheet, lint 0 |
| **Date** | 2026-11-26 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 341 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the ten economics and computer-science books, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 341 calls, prompt 1,811K + cache read 1,388K, output 3,966K (thinking 3,068K): **$2.36 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_FR.md` |
| **Scope** | 32 chapters + solutions (64 files); glossary `sources/GLOSSARY_BOOK_3_FR.md`; term config `tools/term_config/book3_fr.py` |
| **Code** | Every `\omcode` listing and `\omoutput` output is the English tested file, byte for byte (user decision, 2026-11-26); captions are French |

## Verdict

Clear university French; the optimisation, consumer-theory, macro and econometrics chapters read naturally, and the
models' frames (*hypothèses / prédictions / tests / limites*) keep their structure. The sample showed a few small slips,
now fixed (*bien mesurée* for a masculine ratio, *la seuil*), one bare *Kestria* where Books 1–2 write *la Kestria*,
and the usual hyphen drift (*écart type* and *écart-type*). No sense error in the sample.

## Build and gates

- `build/one_economics_book_3_university_year_1_fr.pdf`: 408 pp (English 396). Errors 0, undefined 0, overfull 0,
  nullfont 0, missing characters 0, invalid-in-math 0, zero-height 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-1 fr`: PASSED; English `tools/gates.sh bachelor-1` green.
- Linker `--check`: every file matches. Links fr 1,587, en 1,409. *stock/flux* (100 links against 29), *stable*,
  *équilibre* (linked to Stackelberg) and *multiplicateur* went to STOP.
- Figure lint: 0 overlapping labels. English words left in the PDF are code (listings and captured outputs).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Chart labels printed from CSVs | 9 statements | ISO codes, quarters (*2019-T4*), *Pérou*, *Singapour* |
| `symbolic y coords` printed in English | 1 chart | growth accounting: `yticklabels` added |
| Box titles left in English | 2 | *Tangency condition*, *Efficiency of competitive equilibrium* |
| A line kept in English beside its translation | 1 | *supply earns a rent.* |
| Dataset codes alone on a line | 7 lines | `(variables rgdpna, pop)` |
| TeX accent escapes | 2 | `l'H\^opital` → *l'Hôpital* |
| vous / ... | 2 | *votre réponse*, *vos réponses...* |
| Overfull boxes from longer French | 2 | an opening-chart legend, an axis note |

- **Post-close fix (2026-11-29):** English cells printed by CSV tables (`\pgfplotstabletypeset`) now carry French `string replace` pairs (`draft/pilot-ml/sw/tabfix.py`, map `draft/pilot-ml/tables_fr.map`, written by the coordinator `claude-opus-5-5`). Rebuilt 0/0/0.

## Fixed after closing

- 2026-11-29 (pt run): University Year N volumes were named like school grades (*l'année~N*), which a reader takes for grade N; `draft/pilot-ml/sw/volyear.py` rewrote every line whose English says *Year N* (*le volume de deuxième année*); literal years of an example and real grade references were left. Rebuilt 0/0/0.
