"""Book 2 -- nl. Curation only; the rules live in tools/termlink/.

The nl pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 2 --lang nl --unwrap --apply
  python3 tools/link_defined_terms.py --book 2 --lang nl --apply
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
STOP = {'Aandeel', 'Idee', 'Ideeën', 'Investering', 'Investeringen', 'Korte termijn', 'Kortetermijnaanbod', 'Lange termijn', 'Langetermijnaanbod', 'Normaal', 'Normale', 'Strategie', 'Strategieën', 'aanbod op korte termijn', 'aanbod op lange termijn', 'aandeel', 'aandelen', 'depreciatie', 'dominant', 'dominante', 'duurzaam', 'duurzaamheid', 'duurzame', 'expansie', 'idee', 'ideeën', 'inferieur', 'inferieure', 'investering', 'investeringen', 'korte termijn', 'kortetermijnaanbod', 'lange termijn', 'langetermijnaanbod', 'normaal', 'normale', 'opslag', 'overheidsuitgaven', 'pooling', 'preventie', 'reserves', 'screening', 'speculatie', 'strategie', 'strategieën', 'verankerd', 'verankerde', 'waardevermindering'}  # from book2_en.py STOP + nl census, 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = {"overheidsuitgaven"}  # harvested from the investment definition (2026-11-29)
DERIVED = {}
