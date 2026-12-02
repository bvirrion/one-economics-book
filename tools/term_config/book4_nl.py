"""Book 4 -- nl. Curation only; the rules live in tools/termlink/.

The nl pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 4 --lang nl --unwrap --apply
  python3 tools/link_defined_terms.py --book 4 --lang nl --apply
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
STOP = {'Steun', 'compleet', 'complete', 'drager', 'geloofwaardig', 'geloofwaardige', 'haalbaar', 'haalbare', 'steun', 'type', 'typen', 'types', 'volledig', 'volledige', 'waarde', 'waarden'}  # from book4_en.py STOP + nl census, 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
