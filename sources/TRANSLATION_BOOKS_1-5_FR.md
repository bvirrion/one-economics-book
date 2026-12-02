# French pilot editions — One Economics Book 1–5 and One Computer Science Book 1–5

Started 2026-11-26, one run for both series, by the pilot method (`../pilot_translation_instruction.md`). This file
holds the run's usage table, decisions and open defects; `../one-computer-science-book/sources/TRANSLATION_BOOKS_1-5_FR.md`
points here. One `sources/TRANSLATION_BOOK_N_FR.md` per book in each repo.

| | |
|---|---|
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section; glossary and coordinator `claude-opus-5-5` (Opus 5.5) |
| Coordinator | The main session alone; no subagents of any kind |
| Haiku | At most three `run.py` at once, `--workers 3` (9 calls in flight); queue `draft/pilot-fr/queue.py` reading `queue.list` |
| Pause rule (user, 2026-11-26) | Pause and report at **+25 points** of the weekly plan from the run's start; `sources/PAUSE` at 90 % still applies |
| Code (user, 2026-11-26) | Listings, comments and captured outputs stay English, byte-identical; only captions, prose and figures are French |

## Usage readings (`claude -p /usage --tools ''`, all models, current week)

| When | Week used |
|---|---:|
| Run start, 2026-11-26 11:27 (resets 2026-11-27 19:00) | 64 % |
| Economics grades 6–8 installed, 12:11 | 65 % |
| Economics Book 1 closed, 12:29 | 66 % |
| Economics Book 3 closed, 15:20 | 69 % |
| Economics Books 2–5 built, CS grades 1–8, 10 and typing gate-green, 15:54 | 70 % |
| All five economics books re-closed 0/0/0 after the last sweeps, 16:20 | 71 % |
| Economics 1–5 final (orphan, pronoun and TikZ sweeps), CS Book 1 closed, CS Years 1 and 3 gate-green, 18:34 | 73 % |
| CS Books 1–5 closed 0/0/0 (run end), 20:05 | 74 % |

## Decisions

- **Solution header**: the family prints `\omsolutionof~\cref{…}`, which made "Solution de Exercice 3.1" in earlier French
  editions; these editions print "Solution~: Exercice 3.1" (`styles/lang/fr.tex`).
- **Thousands**: both English canons write `1,000` (about 1,000 in prose and 1,000 in math per series). French reads the
  comma as a decimal, so French writes `1\,000`: Haiku in prose (series card), a sweep after install inside math; the twin
  gate treats the two forms as one number. The English is left as it is.
- Glossaries: `sources/GLOSSARY_BOOK_N_FR.md`, all `00` lines (multi-year books repeat chapter numbers), merged per book by
  `draft/pilot-fr/merge_glossary.py` (a `[sense]` note moves to the French side, since `glossary.py split` matches the
  English forms).
- Typing drills, passages and key caps (`\omdrill`, `\ompassage`, `\key`, `\omkeyboard*`) are locked by the `code` census
  like `\omcode`/`\omcodes`/`\omoutput` (`tools/id_apply.py`).

## Port (step 1), both repos

`tools/id_apply.py` (from One Quant Book, code census extended), `tools/check_translation.sh`, `tools/check_latin_prose.py`,
`tools/check_code_twin.py` (gate 12), `styles/lang/fr.tex`, ten `*_fr.tex` entries (`\emergencystretch` 2em),
`frontmatter/*.fr.tex` (Haiku, one call per page, installed by `draft/pilot-fr/install_frontmatter.py`),
`tools/term_config/book{1..5}_fr.py` + `lang_fr.py`, `fr` in `tools/termlink/books.py`, series cards
`../pilot_translation/langs/series/one-{economics,computer-science}-book.fr.md`. Economics Book 3 French built 0/0/0 with
English fallbacks (scratch build, 1 min 52).

## Trial (step 2)

Economics Year 1 ch. 32 (simple regression; 5 listings, 4 outputs, 3 charts): 2 files, 0 rejected, 5 min; probe 15 pp,
0 errors / 0 overfull / 0 missing characters; figure lint 0; read against English: natural French, code untouched. One
drift pinned: *ability* → *aptitude* (Haiku wrote *capacité*).

Computer science grade 8 ch. 4 (searching and sorting): one section rejected three times (a line left in English).
The reply had moved a clause to the next line and written *votre propre tri*: both series cards now forbid vous/tu
and moving words between numbered lines. `\code{…}` (18,846 in CS, 170 in economics; `\texttt{\detokenize{}}`) was not
locked: it is now in the census (`TEXTTT` pattern), the prose gate mask, the link masks and both cards. Re-run: 0
rejected, 28 s; probe 15 pp, all zeros.

## Queue (step 4)

Economics: all ten years queued 2026-11-26 11:49. Computer science: appended after its glossaries.

## Post-install sweeps (step 6)

`draft/pilot-fr/sweeps_all.sh <year> <rundir>` (from the repo root) runs the generic quant French fixers, copied to
`draft/pilot-fr/sw/` (paths made cwd-relative, quant-only drift removed), plus new ones:
- `series_terms.py`: glossary changes made after a year was translated (*times-ten scale* was first *échelle
  logarithmique (×10)*, which read badly in axis labels and added a stray 10 to NUMDIFF; now *échelle par puissances
  de dix*, index keys too), Roman centuries (`XIXe siècle` → `XIX\up{e}~siècle`), TeX accents → UTF-8 (`Jord\`a`,
  gate 6), provider names in French in chart sources (Banque mondiale, OCDE, FMI, with their article after *d'après*).
- `thousands_fr.py`: comma thousands → `\,` on the French side only, where the English twin line has the same token.
- `vous_report.py`: vous/tu lines (report; fixed by hand).
- Chart labels printed from figdata CSVs: `../pilot_translation/datlabels.py` learned to read `.csv`; the economics map is
  `draft/pilot-fr/datlabels_fr.map`. A `nodes near coords` rewrite adds lines (Book 1 grade 8 ch. 1: +10), so the
  line-paired reports of that file are noisy. `symbolic x coords` axes printed English keys (7 in economics, 6 in CS):
  an `xticklabels={…}` is added by hand.
- Gate fixes: `check_latin_prose.py` needs `check_hindi_prose.py` (copied); the dots gate skips comments and
  `xtickten=`/`ytickten=` (economics tick keys); the twin gate normalises thousands separators.
- Release matrices: the ten `_fr` editions are registered in both `.github/workflows/release.yml`.

## Closed books

| Book | Pages (en) | Score | Haiku calls | List price | Closed |
|---|---|---:|---:|---:|---|
| Economics 1 (grades 6–9) | 293 (280) | 88 | 248 | $1.52 | 12:29, 0/0/0, gates green, `translation_scores/book_1/fr/` |
| Economics 2 (grades 10–12) | 457 (416) | 88 | 303 | $2.51 | 16:11, 0/0/0, gates green, `translation_scores/book_2/fr/` |
| Economics 3 (University Year 1) | 408 (396) | 88 | 341 | $2.36 | 16:13, 0/0/0, gates green, `translation_scores/book_3/fr/` |
| Economics 4 (University Year 2) | 481 (455) | 88 | 367 | $3.28 | 16:17, 0/0/0, gates green, `translation_scores/book_4/fr/` |
| Economics 5 (University Year 3) | 499 (470) | 88 | 403 | $3.30 | 16:20, 0/0/0, gates green, `translation_scores/book_5/fr/` |
| CS 1 (grades 1–9, typing) | 411 (398) | 88 | 472 | $2.30 | 19:55, 0/0/0, gates green, `../one-computer-science-book/translation_scores/book_1/fr/` |
| CS 2 (grades 10–12) | 541 (523) | 88 | 614 | $4.00 | 19:37, 0/0/0, gates green |
| CS 3 (University Year 1) | 543 (523) | 88 | 428 | $3.56 | 19:59, 0/0/0, gates green |
| CS 4 (University Year 2) | 677 (646) | 88 | 549 | $4.88 | 20:05, 0/0/0, gates green |
| CS 5 (University Year 3) | 624 (583) | 88 | 361 | $3.59 | 19:51, 0/0/0, gates green |
| **Ten books** | **4,934 (4,690)** | | **4,086** | **$31.30** | Run 11:27–20:05; weekly plan 64 % → 74 % (+10 points of the +25 allowed) |

Later lessons (2026-11-26, afternoon), each a sweep in `draft/pilot-fr/sw/` (run by `sweeps_all.sh`) or a gate rule,
run back over every installed year:
- **Typography inside code.** `typo_apply.py` did not mask `\code{}`, so `for i in range(4):` became `range(4)~:` in
  CS grades 6–8; it now masks `\code`, `\omdrill`, `\menu`, `\key`, `\omoutput`; `code_restore.py` undoes the
  damage (watch `) !=`: the space was eaten, fixed by hand). `xcolor_bang.py`: `ocRed~!80` in forest trees.
  `tikz_colon.py`: `label={above~:Entrant}` broke a forest tree (`Extra \else`).
- **Linker over pgfplotstable keys.** `type` linked inside `column type=` and `écart-type` and killed the Book 4
  build: STOP lists now carry the census's worst offenders (Book 3 stock/flux/stable/équilibre/multiplicateur,
  Book 4 type/valeur/seuil, Book 5 seuil). Run `linkcensus.py` before the first build of every book.
- **Translated column keys.** Haiku translated `columns={quantity,window,...}` (a CSV key list): build error.
- **Definitions without an article.** `\emph{Capital humain} est ...` copies English: `def_article.py` adds
  *Le/La/L'/Les* from a gender table (64 lines); `elision_emph.py` fixes `La \emph{élasticité}`.
- **Kestria takes the article** (*la Kestria*); a line-start rule broke continuations (`de la\nKestria`), so the
  sweep only fires after a sentence end.
- **CS figure lists.** The draw census makes Haiku copy every `\foreach` list byte for byte, so label lists stay
  English: translated by hand per year; lists of program data (file names, CSV rows, quiz answers, tracebacks) are
  listed in `tools/foreach_code_lists.txt` and stay English like the code. Typing drills and timed passages stay
  English (their character counts and key checks are tied to the text); key caps (`\key`) stay English.
- **Gate fixes** (both repos): pgfplotstable option lines, forest keys and tree lines, `\mathrm{after}` subscripts,
  `\omoutput` paths, `\code` spans and `\texorpdfstring` are not prose; typewriter, file-name and snake_case nodes
  are code; a year with no solutions (typing) no longer fails on the missing directory; the census brace regex
  handles `\texttt{\{}`.

Evening lessons (2026-11-26, CS books and a last pass over economics), each run back over every installed year:
- **Short English orphans.** `check_orphan_lines.py` needs more words than *place back.* or *it.*: a line of 1-4
  English words left after a translated line that already ends its sentence. `sw/short_orphans.py` finds them and
  now runs in `close_book.sh`; it found 6, five of them in economics books already closed at 0/0/0.
- **Infinitive instructions with a hung pronoun** (*Corriger-la*, *Vérifier-le*): `sw/inf_pronoun.py` writes
  *La corriger*, *L'exécuter* (18 lines in CS, 8 in economics).
- **`~;` after TikZ statements** in circuit pictures (`{}~;`, 59 lines): `sw/tikz_semicolon.py`, line-wise on drawing
  statements only (prose in a node keeps its `~;`).
- **A thousands sweep inside a figure list.** `{720,329,436,...}` (a radix-sort key list on a continuation line, no
  `\foreach` on it) became `720\,329\,436`: one key instead of seven, and the CS Book 3 build died on
  `No shape named n2-4`. `thousands_fr.py` now skips `N/{digit` lines.
- **An economics-only sweep in CS code.** `source_vars.py` turned `\texttt{Node(key)}` into `Node(variable key)` in 22
  CS lines (the code-twin gate caught it); it now needs a space before the parenthesis.
- **Program data in figures stays English**, like the code: a binary search tree of the town's book titles (sorted
  alphabetically, as the printed output shows; Haiku had translated the titles, which breaks the order), knapsack goods
  printed by the listing, DB column names, C statements, shell pipelines. `tools/foreach_code_lists.txt` lists them
  (about 230 prefixes); the twin gate's node, text and duplicate-line checks honour it.
- **Link census per CS book before the build.** Generic words linked far beyond English: *clés* (186 against 62),
  *objet*, *mot*, *motif*, *ordre*, *tête*, *temporaire*, *distance*; wrong senses too: *déplacer* (a disk head) to
  "copy and move files", disk *pages* to virtual-memory paging, *longueur* to "path", the town's *bibliothèque* to
  "software library". All went to STOP (each stays linked in its own chapter).
- **French widens figures and tables**: `\resizebox{\linewidth}{!}` for two comparison tables, `p{}` columns, a wider
  dialog button, a legend chart narrowed to 0.6\linewidth, labels wrapped or shortened (*lire id*).
- **fixsec / checker** (`pilot_translation/common.py`): `visible()` drops `\ttfamily` code blocks, matrix rows, TikZ
  tree syntax (`child {`, `edge from parent`), node names and coordinates, and code typed in a node with `\\\ \ `
  indentation; the math census masks `\code`/`\texttt`, whose `$` broke the pairing.

Book 1 lessons, applied to every later book: run `datlabels.py` **after** the sweeps (its node lines shift the
line-paired reports); `imperative_ez.py` (vous-imperatives at any sentence start) joined `sweeps_all.sh`; the source
line prints `Source~:` (`\omnameSource` ends in a no-break space in `fr.tex`).

## Open defects

- None blocking. The Brenmoor place names stay English by the series card (*la Town Hall*); a French reader may want them
  translated, which would need the code's data to change too (user decision).
