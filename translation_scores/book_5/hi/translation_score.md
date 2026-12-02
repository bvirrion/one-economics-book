# Translation score: One Economics Book 5, Hindi (`hi`)

| Field | Value |
|-------|--------|
| **Book** | One Economics Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Hindi (`hi`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (162), no flag |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 471 calls (translation, retries and repairs); glossary, hand-finished sections and coordinator `claude-opus-5-5` (Opus 5.5, the main session, no subagents) |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); one canon defect fixed here (below). |
| **Tokens** | 471 calls, **$4.51 at list price**. Coordinator: shared, see `sources/TRANSLATION_BOOKS_1-5_ML.md`. |
| **Scope** | 36 chapters + solutions (72 files); glossary `sources/GLOSSARY_BOOK_5_HI.md`; term config `tools/term_config/book5_hi.py` |

## Verdict

Correct university Hindi for the econometrics and applied fields (*समानीत रूप*, *त्रि-अंतर आकलनकर्ता*, *विस्तारी सीमांत*,
*मा.त्रु.* for a standard error), danda sentence ends, math and code identical to English. Evidence grades are *श्रेणी*,
never a school grade. Kestria, Brenland and the dalen keep their Latin names, also where English makes an adjective
(*Kestria की कीमतें*).

## Build and gates

- `build/one_economics_book_5_university_year_3_hi.pdf`: 457 pp (English 470). Errors 0, undefined 0, overfull 0,
  missing characters 0. XeLaTeX, TeX Live 2026.
- `tools/check_translation.sh bachelor-3 hi`: PASSED, including the Devanagari prose gate and the code twin.
- Linker `--check`: every file matches. Links hi 1,155.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| **English canon**: prose inside a `% figdata` comment, never printed | 1 (+1 in Book 2) | ch. 35 *Carbon dioxide, whose damage falls on everyone and is …*; moved before the comment in all seven languages |
| Dot thousands | 7 | *6.000* → `6\,000` |
| Latin full stop after a caption's `)` | 5 | *…डॉलर में).* → *)।* |
| Danda inside an abbreviation | 9 heads | *मा.त्रु।* → *मा.त्रु.* (the gate now knows the abbreviation) |
| A solution line lost (printed `---`) | 1 | solutions ch. 9, exercise 1 |
| Duplicated sentence or line tail | 2 | ch. 18 (with a stray `\noindent`), ch. 8 |
| English left | 5 | *release 6*, *Kestrian*, *Brenlandic* |
| Overfull | 2 | Ricardian proof `\sloppy`; gravity table heads *जीडीपी$_o$* |

## Not done

- Not read in full; the sampled passages and the figure lint.
- Citations keep Latin author lists joined by *and*, as in the other Hindi books; data credits keep their English titles.
