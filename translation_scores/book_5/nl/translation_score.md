# Translation score: One Economics Book 5, Dutch (`nl`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Dutch (`nl`) |
| **Overall score** | **88 / 100**, sampled: 20 passages, seed 1, not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure seen on a contact sheet |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 644 calls (translation, retries, repairs, `twinfix`, table map); glossary drafted by `claude-haiku-5-5` from the French glossary and reviewed by the coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | **644 calls, $3.71 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 36 chapters + solutions (72 files); glossary `sources/GLOSSARY_BOOK_5_NL.md`; term config `tools/term_config/book5_nl.py` (STOP from the English list) |

## Verdict

Correct, readable university Dutch. The 20 sampled passages held one defect, a sentence stub (*Het*) left before a new
sentence (ch. 04), fixed; a scan of every nl and fr file found five more, fixed. Econometric terms follow Dutch
practice: *vaste effecten* (unified from a mix with *fixed effects*), *eventstudie*, *random effects*, *overshooting*,
*compliers*. Code, listings and outputs stay English.

## Build and gates

- `build/one_economics_book_5_university_year_3_nl.pdf`: 503 pp (English 470). Errors 0, undefined 0, overfull 0,
  missing characters 0, `.fls` 72 / 72. TeX Live 2026.
- `tools/check_translation.sh bachelor-3 nl`: PASSED (code twin included); `tools/gates.sh` green.
- Links: nl 1,165, en 1,044. Figure lint: 0 overlapping labels; 19 contact sheets read.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Section truncated by Haiku (5 passes, then a 1-worker retry) | 2 | ch. 09 s4 went through; ch. 15 s5 finished by hand (`fixsec.py`) |
| Mixed term (*fixed effects* / *vaste effecten*) | 47 lines | unified to *vaste effecten*, *eventstudie* |
| English figure text | 6 | *outcome/controls/...*, *grain/timber/...*, *endowment*, *local linear* |
| English line kept beside its translation | 1 | ch. 12 *Brenland's external debt.* |
| Decimal commas | 4 | *0,85* -> *0.85* (ch. 12, 21) |
| Number lost | 1 | solution 15: *2023 (2.97 %)* restored |
| Sentence stub | 1 | ch. 04 *... financiering. Het* |
| Crowded or long labels | 3 | decade ticks stacked; forking-paths labels; *Levens\-standaarden* |

## Not done

- Not read in full; only the 20 sampled passages and every figure.

## Fixed after closing (2026-11-29, Spanish run)

- **Evidence grades read as school grades.** The debate boxes tag each study with a grade on the evidence scale of ch. 6
  (*Grade 2*); this edition had rendered all 49 tags as a school grade (*leerjaar~2*). Now *graad~2*, the word of its own definition, by
  `draft/pilot-ml/sw/evgrade.py`. Rebuilt 0/0/0.

## Fixed after closing

- 2026-11-29 (pt run): University Year N volumes were named like school grades (*leerjaar~N*), which a reader takes for grade N; `draft/pilot-ml/sw/volyear.py` rewrote every line whose English says *Year N* (*jaar~N*); literal years of an example and real grade references were left. Rebuilt 0/0/0.
