"""Book 4 -- hi. Curation only; the rules live in tools/termlink/.

The hi pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 4 --lang hi --unwrap --apply
  python3 tools/link_defined_terms.py --book 4 --lang hi --apply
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
STOP = {"किस्म", "किस्में", "पूरा", "पूरी", "पूरे", "पूर्ण", "पूर्ण करना", "प्रकार", "प्रकारों", "मान", "मूल्य", "मूल्यों", "विश्वसनीय", "समर्थन", "समर्थन करता है", "समर्थन करती है", "समर्थन करते हैं", "समर्थन करना", "सहायता", "साध्य"}  # drafted from book4_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
