# Translation score: One Economics Book 1, Arabic (`ar`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 1, grades 6–9 (`grade-6` … `grade-9`) |
| **Language** | Arabic (`ar`), Modern Standard Arabic, right to left |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1; 5 per year), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 0 overlapping words; the lamp chart read on the page |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 190 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 190 calls, **$1.76 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of four years; glossary `sources/GLOSSARY_BOOK_1_AR.md`; term config `tools/term_config/book1_ar.py` |

## Verdict

Clear Modern Standard Arabic for readers aged 11 to 15, imperative in exercises (*احسب*, *تحقّق*), Arabic-Indic letters
for item labels (*(أ)*, *(ب)*), Western digits as in the other Arabic editions of the family. Kestria, Brenland, Brenmoor
and the dalen stay in Latin script; amounts keep "number dalen" in a left-to-right box. Numbers are often written as words
(*ثلاث ساعات*, *السنوات العشر*); the sampled passages keep every value.

## Build and gates

- `build/one_economics_book_1_middle_school_ar.pdf`: 268 pp (English 280). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> ar`: PASSED for grades 6–9.
- `pdfsweep.py` (reference: `fr`): 4 English word types, all dataset names in the data credits.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Invented names transliterated | 65 | *برينلاند*, *كيستريا* → Brenland, Kestria (also 4 in grade 6 and Year 1) |
| Stray `=` at the head of a line | 14 | grade 7 ch. 6: `=  \item` stopped the build (`sw/eqhead.py`, now run on every edition) |
| Line break inside an extra group in a TikZ node | 2 | grade 9 ch. 2: `{{\foreignlanguage…\\…}}` → plain Arabic with `\\` |
| Chart labels read from English CSV | 1 chart | grade 6 lamp chart: explicit Arabic nodes, as in hi/id/pt |
| English citations and indicator lists in `\babelsublr` | 8 | *Diamond, McQuade and Qian (2019)* → *Diamond وMcQuade وQian (2019)* |
| English left in prose or tables | 5 | *Table 1.6*, *release 6*, *(dalens per kilogram)*, *Nadia/Omar* in a figure |
| Lost year | 1 | grade 7 ch. 5 *In the summer of 2010* |
| Overfull boxed amounts | 2 | two solutions set `\sloppy` |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
- *dalen* and *dalens* are both used after numbers in the left-to-right boxes (the English plural kept as a name).
