# Translation score: One Economics Book 1, French (`fr`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 1, grades 6–9 (`grade-6` … `grade-9`) |
| **Language** | French (`fr`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (5 per year), seed 1, not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure seen on a contact sheet |
| **Date** | 2026-11-26 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 248 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the ten economics and computer-science books, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | grade-6 67 calls $0.44, grade-7 63 calls $0.40, grade-8 58 calls $0.38, grade-9 60 calls $0.30: **248 calls, $1.52 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_FR.md` |
| **Scope** | 30 chapters + solutions (60 files); glossary `sources/GLOSSARY_BOOK_1_FR.md`; term config `tools/term_config/book1_fr.py` (STOP: *part*, *échange*, *travail*) |

## Verdict

Plain, correct French for readers aged 11 to 15, in the series register (*on*, exercise stems in the infinitive). The
sample held one defect class, a vous-imperative (*Utilisez le tableau des prunes*), which led to a new sweep
(`imperative_ez.py`, 10 lines in the book), plus a few heavy turns (*Que ne peut pas dire le graphique sur…*). Numbers,
math and Brenland/Kestria/dalen names came through intact.

## Build and gates

- `build/one_economics_book_1_middle_school_fr.pdf`: 293 pp (English 280). Errors 0, undefined 0, overfull 0, nullfont 0,
  missing characters 0, invalid-in-math 0, zero-height 0, `.fls` 14 / 14. TeX Live 2026.
- `tools/check_translation.sh <year> fr`: PASSED for grades 6–9 (gate 12 included); English `tools/gates.sh` green.
- Linker `--check`: every file matches the config. Links: fr 2,804, en 2,749; *travail* (labour) was linked 25 times
  against 3 in English and went to STOP.
- `pdfsweep.py` (reference: quant Book 1 fr) lists names, dataset titles and figure words; it found one English chart
  (lamp labels from a CSV `meta` column, fixed with explicit nodes).
- Figure lint: 0 overlapping labels in 50 figure clusters; contact sheets read.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Glossary term changed after translation | 44 lines | *échelle logarithmique (×10)* → *échelle par puissances de dix* (also index keys, captions) |
| Chart labels printed from CSVs | 9 statements + 1 chart by hand | `yticklabels from table` (countries, sectors, foods), lamp nodes |
| `symbolic x coords` printed English | 1 chart | quintiles: `xticklabels={Plus bas, …}` added |
| English left in figures/titles | 4 | `\foreach` labels (*food: 2.00*, *Demand rises*), definition title *Comparative advantage* |
| vous / votre | 4 lines + 10 imperatives | *Que vous apprend cela* → *Qu'en déduire* |
| Overfull boxes from longer French | 5 | survey table, three wide headers, a legend |
| Provider names / TeX accents in sources | 40 lines | *World Bank* → *Banque mondiale*, `Jord\`a` → *Jordà* |
| Typography (`~:` etc.) | 52 lines | |
