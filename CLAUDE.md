# CLAUDE.md — one-economics-book

Five LaTeX books: grades 6–9, grades 10–12, and University Years 1–3. 172 chapters, English first. The outline of record is
`OUTLINE.md`, approved 2026-11-20. The editorial line is in `../economics_series.md`, the conventions in `CONTRIBUTING.md`,
and the family style in `../book_style.md`.

- **State (2026-11-21): all five English books are written and closed "verified and read".** There are 172 chapters and
  2,017 pp: Book 1, grades 6–9, 280 pp; Book 2, grades 10–12, 416 pp; Books 3–5, University Years 1–3, 396, 455 and 470 pp.
  Every book is 0/0/0, with its gates, figdata tests and `test_code.sh` green. They were written 2026-11-20/21 under
  `sources/BATCH_BOOKS_1-5.md`: one Opus 5.5 writer per book, all five at once, then one fresh Opus reader per book. The
  readers found 32/114/136/49/85 defects, all fixed. The data comes from 20 approved datasets from 14 providers (USGS was dropped: no file
  with a macro or binary part). Nothing is committed.
- **French editions (2026-11-26), pilot method**: all five books in `fr` (`*_fr.tex`, `parts/<year>/fr/`), made in one run
  with the CS series: Haiku 5.5 per section, the main session as the only coordinator, no subagents. Pilot tier, 88 each,
  293/457/408/481/499 pp, 0/0/0 and gate-green (`tools/check_translation.sh <year> fr`); uncommitted, not in the HTML
  reader. Run file `sources/TRANSLATION_BOOKS_1-5_FR.md` (usage, sweeps in `draft/pilot-fr/sw/`, lessons); scores in
  `translation_scores/book_N/fr/`. Kestria, Brenland and the dalen keep their names (*la Kestria*).
- **Dutch editions (2026-11-29), pilot method**: all five books in `nl`, the first language of a seven-language run with
  the CS series (nl, es, pt, id, hi, ar, zh; run file `sources/TRANSLATION_BOOKS_1-5_ML.md`, one coordinator, no
  subagents, Haiku 5.5 per section). Pilot tier, 88 each, 287/457/418/493/503 pp, 0/0/0 and gate-green; 2,072 calls,
  about $13 of Haiku list price; uncommitted, not in the HTML reader. Scores in `translation_scores/book_N/nl/`. Figure
  labels of cost curves use the text's symbols (ATC, MC, …), checked by `draft/pilot-ml/sw/costlabels.py`.
- **Spanish editions (2026-11-29), pilot method**: all five books in `es`, second language of the same run. Pilot tier, 88
  each, 289/453/419/491/502 pp, 0/0/0 and gate-green; 1,523 calls, about $11 of Haiku list price; uncommitted, not in
  the HTML reader. Register impersonal (*Calcúlese*), never *tú* or *usted* (`draft/pilot-ml/sw/tuforms.py`); grade N is
  *año~N*, so University Year volumes are *volumen del segundo año*. Book 5's evidence tags (*Grade 2*, ch. 6's scale) are
  *grado* / *niveau* / *graad*, not a school grade (`sw/evgrade.py`; fixed in `fr` and `nl` too).
- **Brazilian Portuguese editions (2026-11-29/30), pilot method**: all five books in `pt`, third language of the same run.
  Pilot tier, 88 each, 288/449/412/482/496 pp, 0/0/0 and gate-green; 1,915 calls, about $11 of Haiku list price;
  uncommitted, not in the HTML reader. Impersonal course text, *você* in exercises, never *tu*; contractions checked across
  line breaks (`draft/pilot-ml/sw/ptcontract.py`, report only: *de os motoristas alcançarem* is correct); grade N is
  *ano~N*, so University Year volumes are *volume do segundo ano* (`sw/volyear.py`).
- **Indonesian editions (2026-11-30), pilot method**: all five books in `id`, fourth language of the same run. Pilot tier,
  88 each, 295/466/415/493/503 pp, 0/0/0 and gate-green; 1,768 calls, about $13 of Haiku list price; uncommitted, not in
  the HTML reader. Decimal point and `\,` thousands, as the id card says; Year 2 ch. 10's tick labels had come out
  French (a datlabels leak), fixed.
- **Hindi editions (2026-11-30), pilot method**: all five books in `hi`, fifth language of the same run. Pilot tier, 88
  each, 275/409/382/446/457 pp, 0/0/0 and gate-green; 2,177 calls, about $20 of Haiku list price; uncommitted, not in the
  HTML reader. XeLaTeX with the bundled Noto fonts (`assets/fonts/`); Kestria, Brenland and the dalen stay in Latin
  script; formal register (*कीजिए*); `tools/check_hindi_prose.py` is shared byte-for-byte with the CS repo.
- **Arabic editions (2026-11-30), pilot method**: all five books in `ar`, sixth language of the same run. Pilot tier, 88
  each, 268/389/362/416/432 pp, 0/0/0 and gate-green; 1,340 calls, about $15 of Haiku list price; uncommitted, not in the
  HTML reader. LuaTeX with the bundled Noto Naskh font; Kestria, Brenland and the dalen stay in Latin script (*و Kestria*);
  author lists in citations in Arabic script, dataset titles Latin. `draft/pilot-ml/sw/arwaw.py` joins a و stranded at a
  line end (it prints detached), and `sw/legendcount.py` checks every `\legend` has as many entries as English.
- **Simplified Chinese editions (2026-12-01), pilot method**: all five books in `zh`, seventh and last language of the
  same run. Pilot tier, 88 each, 266/381/359/409/419 pp, 0/0/0 and gate-green; 1,943 calls, about $18 of Haiku list
  price; uncommitted, not in the HTML reader. XeLaTeX + xeCJK with TeX Live's Fandol fonts, pinyin index; Kestria,
  Brenland and the dalen stay Latin; large numbers in 万/亿 (check every tenfold step); `tools/check_chinese_prose.py`
  is shared byte-for-byte with the CS repo. **The seven-language run is complete (70 editions, 18 % → 70 % of a week
  across one pause); run file `sources/TRANSLATION_BOOKS_1-5_ML.md`.** Open: Book 3 `ar` keeps 2 invisible overfull
  vboxes (1.8/2.9 pt) on its last index page after the STOP re-link.
- **Closing standard: "verified and read"** (user, 2026-11-20). The writer re-checks its solutions, the main session
  verifies the book, and then a fresh Opus reader reads the whole book and recomputes every solution. The reader starts only
  once the writer is idle.
- **Build** with TeX Live 2026 only: `PATH=~/texlive/2026/bin/x86_64-linux:$PATH latexmk <entry>.tex`.
- **Data:** only the approved sources in `sources/data_ledger.md` ("Approved datasets"). `tools/fetch_data.py` fetches them
  (official hosts only; macros, executables and unsafe archives are rejected) and `tools/derive_data.py` reduces them to
  `data/derived/`. Chart scripts read them through `figdata/lib/econdata.py` only. **No other download without the user's
  yes.**
- **Charts:** every chart is pgfplots over a CSV written by a tested script in `figdata/<year>/NN-slug/`; run
  `tools/figdata.sh <year>`. Invented data come from Brenland and Kestria (`code/shared/country/`, frozen).
- **Code (Years 1–3 only):** `\omcode` / `\omoutput` from `code/<year>/NN-slug/`; `tools/capture_output.py` is the only
  writer of outputs; check with `tools/test_code.sh <year>`.
- **Gates:** `tools/gates.sh <year>` covers prose (it bans schools of thought, the history of thought and prescriptive
  titles), boxes and charts, calibration, the ledger and code references. Then `tools/gates.sh --log <N>`.
- **CI and releases:** `.github/workflows/release.yml` (added 2026-11-21) runs on a `v*` tag and on a manual run. One
  `code` job per directory of `code/` runs `OCS_TESTS=fast tools/test_code.sh <year>` with Python 3.12 (outputs are not
  rerun there); one `build` job per edition builds with texlive-full and checks the log 0/0/0. On a tag, when all are
  green, the `release` job publishes the PDFs, each versioned and under its plain name. A manual run never releases.
  `data/derived/` is not in git, so CI runs no figdata test, and without that directory `conftest.py` reports a test that
  fails on econdata's "missing" message as skipped. A new edition is registered in `matrix.edition` only.
- **Weekly limit:** the file `sources/PAUSE` stops the writers. For this run it is created at **97 %** of the week (user,
  2026-11-20).
- **Never** commit; download a dataset without approval; name a curriculum or a university in print; print anything
  personal; mention a school of economic thought.
