"""Book 1 -- ar. Curation only; the rules live in tools/termlink/.

The ar pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 1 --lang ar --unwrap --apply
  python3 tools/link_defined_terms.py --book 1 --lang ar --apply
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
STOP = {'التبادل', 'والعمل', 'المبادلات', 'سهم', 'الحصص', 'السهم', 'أسهم', 'المبادلة', 'الحصة', 'تبادل', 'حصة', 'العمل', 'التبادلات', 'حصص', 'مبادلة', 'تبادلات', 'مبادلات', 'الأسهم'}  # + two-sense words from the per-target link census (2026-12-02)
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
