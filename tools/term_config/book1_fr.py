"""Book 1 -- fr. Curation only; the rules live in tools/termlink/.

The French pilot edition (2026-11-26). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated by the edition's coordinator from this edition's own harvest, with the frequency census against the
English twin (translation_instruction.md, "Term linking"); seeded from book1_en.py's STOP. Regenerate with:
  python3 tools/link_defined_terms.py --book 1 --lang fr --unwrap --apply
  python3 tools/link_defined_terms.py --book 1 --lang fr --apply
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
STOP = {"part", "Part", "parts", "échange", "Échange", "échanges", "travail", "Travail"}  # seeded from book1_en.py (share, exchange); travail: French "work" in general (labour, 3 links in English, 25 in French)
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
