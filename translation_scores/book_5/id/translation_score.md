# Translation score: One Economics Book 5, Indonesian (`id`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Indonesian (`id`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure, 0 flags |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 516 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 516 calls, **$3.74 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 36 chapters + solutions (72 files); glossary `sources/GLOSSARY_BOOK_5_ID.md`; term config `tools/term_config/book5_id.py` |

## Verdict

Correct, plain Indonesian for a third university year: applied econometrics, trade, open-economy macro, public, labour,
industrial organisation and development (*galat baku terklaster*, *regresi diskontinuitas*, *selisih dalam selisih*,
*nilai tukar bayangan*, *kredit pendapatan yang diperoleh*). Evidence tags read *tingkat~N* (the scale of ch. 6), never
a school grade.

## Build and gates

- `build/one_economics_book_5_university_year_3_id.pdf`: 503 pp (English 470). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-3 id`: PASSED; `tools/gates.sh bachelor-3`: OK.
- Linker `--check`: every file matches. Links id 1,294, en 1,044.
- Figure lint: 0 flags.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Chart labels copied from the French map | 9 charts | ch. 26 printed *Contrôles choisis par les données (adolescents, États-Unis)*; the shared `datlabels_id.map` held 119 French values (fixed there and in Books 2–4) |
| Section rejected three times | 1 | ch. 32 section 3 merged lines on every try; translated by hand |
| Evidence tag read as a school grade | 3 | *kelas~2* → *tingkat~2*, two of them where `\emph{Grade` ends a line and the sweep missed it |
| Inconsistent names of the other books | 40+ | *Buku Tahun 2*, *jilid Tahun 1*, *volume tahun ke-2* → *buku tahun kedua*; *buku kelas~10--12* |
| Overfull table head | 1 | *galat baku (klaster)* → *g.b. (klaster)*, the abbreviation defined in the sentence before |

## Not done

- Not read in full; 20 sampled passages and the figure lint.
