# Translation score: One Economics Book 5, Spanish (`es`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Spanish (`es`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (168), 0 flags |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 355 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 355 calls, **$2.63 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 72 files (course + solutions); glossary `sources/GLOSSARY_BOOK_5_ES.md`; term config `tools/term_config/book5_es.py` |

## Verdict

Correct, dense university Spanish (econometrics, trade, public, labour, growth); the sample held no defect. Spanish keeps
the econometric terms of the field in English where the glossary says so (*complier*, *always-taker*). The run's main
defect was one of sense, and it was in every edition, not only this one: the debate boxes tag each study with an
**evidence grade** (*Grade 2*, on the scale of ch. 6), and all three translations had read it as a school grade (fr
*année~2*, nl *leerjaar~2*, es *año~2*). Now *grado / niveau / graad*, the word each edition's definition uses (new sweep
`evgrade.py`; French and Dutch Book 5 rebuilt).

## Build and gates

- `build/one_economics_book_5_university_year_3_es.pdf`: 502 pp (English 470). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-3 es`: PASSED; `tools/gates.sh` green.
- Linker `--check`: every file matches. Links es 1,294, en 1,044.
- Figure lint: 168 figures, 0 flags; `pdfsweep.py`: only Spanish words in the top list.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Evidence grade read as a school grade | 49 (and 49 in fr, 49 in nl) | `\emph{año~3}` → `\emph{grado~3}` |
| University volume written as a school grade | 69 (Books 3–5) | *volumen del año 1* → *volumen del primer año* (in this edition *año~N* is grade N) |
| Wrong volume | 1 | *Year 2 volume* rendered *primer año* |
| English left in the text | 2 | *debt.*; a solution line of English terms (lead-in *Proporciones:*) |
| Decades in words | 6 | *la década de 1970* |
| Overflow | 7 | table headers (*Part. observada*, *e.e. (conglomerados)*), a tick label |

## Not done

- Not read in full; the sampled passages and the figure lint; contact sheets made, not read.
