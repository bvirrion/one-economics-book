# Translation score: One Economics Book 5, French (`fr`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 5, University Year 3 (`bachelor-3`) |
| **Language** | French (`fr`) |
| **Overall score** | **88 / 100**, sampled: 20 passages, seed 1, not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure on a contact sheet, lint 0 |
| **Date** | 2026-11-26 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 403 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the ten economics and computer-science books, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 403 calls, prompt 2,106K + cache read 1,738K, output 5,718K (thinking 4,628K): **$3.30 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_FR.md` |
| **Scope** | 36 chapters + solutions (72 files); glossary `sources/GLOSSARY_BOOK_5_FR.md`; term config `tools/term_config/book5_fr.py` (STOP: seuil) |
| **Code** | Every `\omcode` listing and `\omoutput` output is the English tested file, byte for byte (user decision, 2026-11-26); captions are French |

## Verdict

Clear university French over applied econometrics, trade, money, public economics and labour; the evidence chapters
keep their study names, numbers and ledger comments. The sample showed definitions opening on a bare term
(*\emph{Biais de publication} est …*, 17 in this book, now with their article), three *X and Y* author pairs in chart
sources (now *et*), and English-borrowed econometric terms kept on purpose (*compliers*, *always-takers*), as French
econometrics writes them. No sense error in the sample.

## Build and gates

- `build/one_economics_book_5_university_year_3_fr.pdf`: 499 pp (English 470). Errors 0, undefined 0, overfull 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-3 fr`: PASSED; English `tools/gates.sh bachelor-3` green.
- Linker `--check`: every file matches. Links fr 1,395, en 1,044; *seuil* (206 links against 87) went to STOP.
- Figure lint: 0 overlapping labels in 170 figure clusters.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Chart labels printed from CSVs | 103 labels | countries, industries, studies (*Card-Krueger, données d'enquête*) |
| A CSV key list translated (`columns={quantité,…}`, build error) | 1 | restored to `quantity,window,all,without` |
| `\foreach` and node labels left in English | 6 | goods on the Ricardo chain, the four researcher choices |
| Lines kept in English beside their translation | 2 | a balance-sheet solution, a working-paper source |
| `\$2` damaged by the currency sweep in a node | 1 | `16 chemins~:\\$2 \times …$` |
| Definitions without an article | 17 | `def_article.py` |
| Overfull boxes (wide French table headers) | 3 | `\shortstack` headers, a narrower panel |

## Post-close fix (2026-11-29, during the nl run)

Ten charts (ch. 11, 15, 18, 24–30) printed English labels from their CSVs: `datlabels.py` had refused those files over
the empty label `{}`. Fixed with explicit French labels; rebuilt 499 pp, 0/0/0, `check_translation.sh bachelor-3 fr`
PASSED. The score stands.

- **Post-close fix (2026-11-29):** English cells printed by CSV tables (`\pgfplotstabletypeset`) now carry French `string replace` pairs (`draft/pilot-ml/sw/tabfix.py`, map `draft/pilot-ml/tables_fr.map`, written by the coordinator `claude-opus-5-5`). Rebuilt 0/0/0.

## Fixed after closing (2026-11-29, Spanish run)

- **Evidence grades read as school grades.** The debate boxes tag each study with a grade on the evidence scale of ch. 6
  (*Grade 2*); this edition had rendered all 49 tags as a school grade (*année~2*). Now *niveau~2*, the word of its own definition, by
  `draft/pilot-ml/sw/evgrade.py`. Rebuilt 0/0/0.

## Fixed after closing

- 2026-11-29 (pt run): University Year N volumes were named like school grades (*l'année~N*), which a reader takes for grade N; `draft/pilot-ml/sw/volyear.py` rewrote every line whose English says *Year N* (*le volume de deuxième année*); literal years of an example and real grade references were left. Rebuilt 0/0/0.
