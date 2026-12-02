# Translation score: One Economics Book 2, French (`fr`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 2, grades 10–12 (`grade-10` … `grade-12`) |
| **Language** | French (`fr`) |
| **Overall score** | **88 / 100**, sampled: 21 passages (7 per year), seed 1, not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure on a contact sheet, lint 0 |
| **Date** | 2026-11-26 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 303 calls (translation, retries and repairs; grade 12's last rejected section re-run once); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the ten economics and computer-science books, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | grade-10 91 calls $0.87, grade-11 88 calls $0.76, grade-12 123 calls $0.88: **302 calls, $2.51 at list price** (plus one re-run call). Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_FR.md` |
| **Scope** | 40 chapters + solutions (80 files); glossary `sources/GLOSSARY_BOOK_2_FR.md`; term config `tools/term_config/book2_fr.py` (STOP seeded from `book2_en.py`, plus *gain(s)*) |

## Verdict

Clear textbook French for readers aged 15 to 18; models, records and debate boxes keep their structure, and the game
tables, the Ricardo model and the macro chapters read naturally. The sample showed small drifts (*drap* and *tissu*
for cloth, now *tissu* throughout; *capacités* for ability), one clumsy figure label (*membres de la mutualisation*)
and a few heavy turns (*Dans les 155 pays*). No sense error in the sample.

## Build and gates

- `build/one_economics_book_2_high_school_fr.pdf`: 457 pp (English 416). Errors 0, undefined 0, overfull 0, nullfont 0,
  missing characters 0, invalid-in-math 0, zero-height 0, `.fls` 24 / 24. TeX Live 2026.
- `tools/check_translation.sh <year> fr`: PASSED for grades 10–12; English `tools/gates.sh` green.
- Linker `--check`: every file matches. Links: fr 2,209, en 1,947; *gain(s)* (payoff) linked 99 times against 52 and
  went to STOP; the other over-frequent targets are right-sense (*long terme*, *mutualisation*).
- Figure lint: 0 overlapping labels in 65 figure clusters.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Chart labels printed from CSVs | 7 statements | countries, digital services, fiscal-multiplier studies |
| `symbolic x coords` / `\foreach` labels in English | 3 charts | cartel types, demand/supply panel titles, *sellers/buyers* |
| `$f''(L)$` turned into a guillemet by `quotes_fr.py` | 1 | the sweep now masks math |
| `\section{Exercises}`, a table header (*year*) left in English | 2 | |
| Overfull boxes from longer French | 3 | a payoff table, a pgfplotstable, an axis label |
| Term drift | 30 lines | *drap* → *tissu* |
| vous | 1 | *votre réponse* |

- **Post-close fix (2026-11-29):** English cells printed by CSV tables (`\pgfplotstabletypeset`) now carry French `string replace` pairs (`draft/pilot-ml/sw/tabfix.py`, map `draft/pilot-ml/tables_fr.map`, written by the coordinator `claude-opus-5-5`). Rebuilt 0/0/0.
