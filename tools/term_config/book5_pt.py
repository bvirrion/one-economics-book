"""Book 5 -- pt. Curation only; the rules live in tools/termlink/.

The pt pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 5 --lang pt --unwrap --apply
  python3 tools/link_defined_terms.py --book 5 --lang pt --apply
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
STOP = {"Cutoff", "Instituições", "Institutions", "Reprodução", "Reproduções", "armadilha da pobreza", "armadilhas da pobreza", "cutoff", "efeito de escala", "efeitos de escala", "instituições", "institutions", "monotonicidade", "monotonicidades", "monotonicity", "ponto de corte", "pontos de corte", "poverty trap", "reproduction", "reprodução", "reproduções", "scale effect"}  # drafted from book5_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
