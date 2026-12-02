# Translation score: One Economics Book 4, Dutch (`nl`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Dutch (`nl`) |
| **Overall score** | **88 / 100**, sampled: 20 passages, seed 1, not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure seen on a contact sheet |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 475 calls (translation, retries, repairs, `twinfix`, table map); glossary drafted by `claude-haiku-5-5` from the French glossary and reviewed by the coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | **475 calls, $3.28 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 34 chapters + solutions (68 files); glossary `sources/GLOSSARY_BOOK_4_NL.md`; term config `tools/term_config/book4_nl.py` (STOP from the English list) |

## Verdict

Correct, readable university Dutch. The 20 sampled passages held no meaning error; the sign comparisons in the
unit-root passage (ch. 34) were checked against the English and are right. Code, listings and outputs stay English.
Formulas keep the English symbols (*MR*, *PC*, *IS*), as in French.

## Build and gates

- `build/one_economics_book_4_university_year_2_nl.pdf`: 493 pp (English 455). Errors 0, undefined 0, overfull 0,
  missing characters 0, `.fls` 68 / 68. TeX Live 2026.
- `tools/check_translation.sh bachelor-2 nl`: PASSED (code twin included); `tools/gates.sh` green.
- Links: nl 1,491, en 1,440. Figure lint: 0 overlapping labels; 24 contact sheets read (the econometrics sheets
  18-23, mostly listings, sampled).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Section truncated by Haiku (15 passes) | 1 | ch. 08 section 4, rerun alone with one worker |
| English TikZ `label=` text | 2 | *Proposer*/*Responder* -> *Voorsteller*/*Respondent* (ch. 12; also French); now `sw/labelwords.py` |
| English legend entries | 1 | ch. 16 `\legend{Waarde lichte gebruiker, ...}` |
| Lines left identical to English | many | `twinfix.py` |
| Wrong relative pronoun / plural | 3 | *wier* (ch. 01), *Jaren* (ch. 23) |
| Overfull boxes (not tables) | 2 | legend shortened; one solution reworded |
| Closed compounds | several | *langetermijn-*, *kortetermijn-* (`sw/nl_terms.py`) |

## Not done

- Not read in full; only the 20 sampled passages and every figure.

## Fixed after closing

- 2026-11-29 (pt run): the bank-run timeline (ch. 29) labelled its dates *date 0, 1, 2* in English; now *tijdstip*. Rebuilt 0/0/0.
- 2026-11-29 (pt run): University Year N volumes were named like school grades (*leerjaar~N*), which a reader takes for grade N; `draft/pilot-ml/sw/volyear.py` rewrote every line whose English says *Year N* (*jaar~N*); literal years of an example and real grade references were left. Rebuilt 0/0/0.
