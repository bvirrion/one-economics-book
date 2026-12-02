"""Book 3 -- nl. Curation only; the rules live in tools/termlink/.

The nl pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 3 --lang nl --unwrap --apply
  python3 tools/link_defined_terms.py --book 3 --lang nl --apply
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
STOP = {'adaptief', 'adaptieve', 'bevolking', 'bindend', 'bindende', 'convex', 'convexe', 'deelname', 'grootte', 'lokaal', 'lokale', 'monotone', 'monotoon', 'neutraal', 'neutrale', 'normaal', 'normale', 'omvang', 'parameter', 'parameters', 'participatie', 'populatie', 'rationeel', 'rationele', 'residu', 'residuen', 'stabiel', 'stabiele', 'stabiliteit', 'stromen', 'stroom', 'vermogen', 'voorraad', 'voorraden'}  # from book3_en.py STOP + nl census, 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
