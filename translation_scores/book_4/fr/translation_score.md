# Translation score: One Economics Book 4, French (`fr`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 4, University Year 2 (`bachelor-2`) |
| **Language** | French (`fr`) |
| **Overall score** | **88 / 100**, sampled: 20 passages, seed 1, not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure on a contact sheet, lint 0 |
| **Date** | 2026-11-26 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 367 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the ten economics and computer-science books, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 367 calls, prompt 2,302K + cache read 1,521K, output 5,607K (thinking 4,397K): **$3.28 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_FR.md` |
| **Scope** | 34 chapters + solutions (68 files); glossary `sources/GLOSSARY_BOOK_4_FR.md`; term config `tools/term_config/book4_fr.py` (STOP: type, valeur, seuil) |
| **Code** | Every `\omcode` listing and `\omoutput` output is the English tested file, byte for byte (user decision, 2026-11-26); captions are French |

## Verdict

Clear university French over game theory, information economics, macro dynamics and econometrics; the proofs keep their
mathematics byte for byte. The sample showed one elision slip (*L'\emph{prime de risque}*), now fixed, and a few
missing articles in long enumerations (*la technologie de chaque entreprise et dotation de chaque ménage*). No sense
error in the sample.

## Build and gates

- `build/one_economics_book_4_university_year_2_fr.pdf`: 481 pp (English 455). Errors 0, undefined 0, overfull 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-2 fr`: PASSED; English `tools/gates.sh bachelor-2` green.
- Linker `--check`: every file matches. Links fr 1,700, en 1,440. The first build died on `type` linked inside
  pgfplotstable keys (`column \omterm{…}{type}={r}`): *type*, *valeur* (312 links against 7) and *seuil* went to STOP.
- Figure lint: 0 overlapping labels in 171 figure clusters.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Chart labels printed from CSVs | 80 labels | ISO codes, study names, *Effet trouble-fête*, *Partenaires~: avec sanction* |
| `\foreach` label lists left in English | 5 figures | game names (*Dilemme du prisonnier*, *Pile ou face*), the Lucas timeline |
| `quotes_fr.py` turned primes into guillemets (`$\ell''$`) | 13 lines | `prime_restore.py`; the sweep now needs an opening quote nearby |
| `~:` inside a forest `label={above:…}` (build error) | 6 | `tikz_colon.py` |
| A line kept in English beside its translation | 1 | *was manipulated, and say what each outcome would show.* |
| Definitions without an article | 14 | `def_article.py` |
| TeX accent escapes | 4 | *Galí*, *Gächter* |
| Box title left in English | 1 | *Folk theorem* → *Théorème folk* |
| Overfull boxes | 2 | a proof (`\sloppy`), a table header |

- **Post-close fix (2026-11-29):** English cells printed by CSV tables (`\pgfplotstabletypeset`) now carry French `string replace` pairs (`draft/pilot-ml/sw/tabfix.py`, map `draft/pilot-ml/tables_fr.map`, written by the coordinator `claude-opus-5-5`). Rebuilt 0/0/0.

## Fixed after closing

- 2026-11-29 (pt run): University Year N volumes were named like school grades (*l'année~N*), which a reader takes for grade N; `draft/pilot-ml/sw/volyear.py` rewrote every line whose English says *Year N* (*le volume de deuxième année*); literal years of an example and real grade references were left. Rebuilt 0/0/0.
