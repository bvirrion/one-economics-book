"""Book 2 -- id. Curation only; the rules live in tools/termlink/.

The id pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 2 --lang id --unwrap --apply
  python3 tools/link_defined_terms.py --book 2 --lang id --apply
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
STOP = {"Bagian", "Gagasan", "Gagasan-gagasan", "Ide", "Ide-ide", "Normal", "Pangsa", "Penawaran jangka panjang", "Penawaran jangka pendek", "Saham", "bagian", "bagian-bagian", "berkelanjutan", "biasanya", "cadangan", "cadangan-cadangan", "depresiasi", "dijangkarkan", "dominan", "ekspansi", "gagasan", "gagasan-gagasan", "ide", "ide-ide", "inferior", "investasi", "jangka panjang", "jangka pendek", "keberlanjutan", "kelestarian", "lestari", "menjangkar", "normal", "pangsa", "pembebanan", "pemuatan", "penapisan", "penawaran jangka panjang", "penawaran jangka pendek", "pencegahan", "penggabungan", "pengumpulan", "penyaringan", "penyusutan", "perluasan", "saham", "saham-saham", "secara normal", "spekulasi", "strategi", "strategi-strategi", "terjangkar"}  # drafted from book2_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
