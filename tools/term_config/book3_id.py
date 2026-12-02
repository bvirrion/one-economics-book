"""Book 3 -- id. Curation only; the rules live in tools/termlink/.

The id pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 3 --lang id --unwrap --apply
  python3 tools/link_defined_terms.py --book 3 --lang id --apply
"""
_G = r'(?:[^{}]|\{[^{}]*\})'
# Structural masks: code identifiers, listing and output captions' include arguments, chart heads. Not prose in any
# language.
EXTRA_PROTECT = [
    r'\\texttt\{' + _G + r'*\}',
    r'\\code\{' + _G + r'*\}',
    r'\\omcode\{[^{}]*\}\{[^{}]*\}\{[^{}]*\}',
    r'\\omcodes\{[^{}]*\}\{[^{}]*\}',
    r'\\omoutput(?:\[[^\]]*\])?\{[^{}]*\}',
    r'\\begin\{(?:omchart|openingchart)\}\{[^{}]*\}\{[^{}]*\}',
]
AMBIG_POLICY = "drop"
STOP = {"adaptif", "aliran", "aliran-aliran", "arus", "arus-arus", "cembung", "daya", "keikutsertaan", "kekuatan", "kenetralan", "kerasionalan", "kestabilan", "konveks", "kuasa", "lokal", "mengikat", "monoton", "netral", "normal", "parameter", "parameter-parameter", "partisipasi", "penduduk", "pengikat", "pengikatan", "persediaan", "populasi", "populasi-populasi", "rasional", "residu", "residu-residu", "residual", "saham", "saham-saham", "setempat", "stabil", "stabilitas", "stok", "stok-stok", "ukuran", "ukuran-ukuran"}  # drafted from book3_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
