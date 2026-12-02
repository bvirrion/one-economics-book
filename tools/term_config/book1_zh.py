"""Book 1 -- zh. Curation only; the rules live in tools/termlink/.

The zh pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 1 --lang zh --unwrap --apply
  python3 tools/link_defined_terms.py --book 1 --lang zh --apply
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
# Drafted from book1_en.py by stop_draft.py (2026-12-02), plus Chinese-only two-sense words from the link census.
STOP = {'兑换', '交换', '份额', '分享', '股份', '交易', '股票', '共享'}
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
