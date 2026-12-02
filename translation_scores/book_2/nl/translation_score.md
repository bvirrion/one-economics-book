# Translation score: One Economics Book 2, Dutch (`nl`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 2, grades 10–12 (`grade-10` … `grade-12`) |
| **Language** | Dutch (`nl`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (7/7/6), seed 1, not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure seen on a contact sheet |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 325 calls (translation, retries, repairs, `twinfix`); glossary drafted by `claude-haiku-5-5` from the French glossary and reviewed by the coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | grade-10 120 calls $0.89, grade-11 102 calls $0.80, grade-12 103 calls $0.69: **325 calls, $2.38 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 41 chapters + solutions (79 files); glossary `sources/GLOSSARY_BOOK_2_NL.md`; term config `tools/term_config/book2_nl.py` (STOP from the English list: *korte/lange termijn*, *investeringen*, *aandeel*, …; DROP *overheidsuitgaven*) |

## Verdict

Correct, readable Dutch for upper-secondary readers. The sample held three defects, all fixed: the currency in the
singular (*per dal*, *per daal*: now *dalen*, swept book-wide), a sentence that lost "has mean" (*dus het gemiddelde is
μ*), and *verslag* for "the record". Terms follow Dutch textbooks: *productiemogelijkhedencurve* (not *-frontier*),
*freerider*, *indexcijfer*; figure abbreviations *MK*, *GTK*, *GVK*, *MO*, while formulas keep the English symbols, as
in every edition of the series.

## Build and gates

- `build/one_economics_book_2_high_school_nl.pdf`: 457 pp (English 416). Errors 0, undefined 0, overfull 0, missing
  characters 0, `.fls` 24 / 24. TeX Live 2026.
- `tools/check_translation.sh <year> nl`: PASSED for grades 10–12 (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches the config. Links: nl 2,174, en 1,947. The first close had empty STOP lists
  (a port error: `mkterm.py` did not carry the English STOP over) and 2,339 links, 79 of them *korte/lange termijn* →
  *fixed input*; all five Dutch STOP sets were rebuilt from the English ones.
- `pdfsweep.py`: Dutch words, names, dataset titles. Figure lint: 0 overlapping labels; five contact sheets read.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Currency forms (*dalens*, *kests*, *kesten*, *per dal*) | ~130 lines, Books 1–2 | `nl_terms.py`, in `sweeps_nl.sh` |
| Term choice | ~110 lines | *productiemogelijkhedenfrontier* → *-curve*, *free rider* → *freerider* |
| Wrong-sense / excess links | 165 links | STOP rebuilt from English; DROP *overheidsuitgaven* |
| Labels clipped or overlapping | 4 | *lange termijn, −300 + 20p* on two lines; *herzien* |
| English left in figures | 5 | MR/ATC/MC on one figure (also in fr), GVC, `\foreach` *sellers/buyers*, symbolic quintile axis |
| Untranslated titles | 4 | *Unexpected inflation*, *Fisher effect*, *Exercises*, *Free rider* |
| Overfull | 2 | header stack in a `pgfplotstable`; a shorter `\text{}` word in display math (spacing must stay identical) |
| Meaning (NUMDIFF, sample) | 3 | *By 1 point* → *Per procentpunt* (wrong) → *Met 1 procentpunt* |

## Not done

- Not read in full; only the 20 sampled passages and every figure.
