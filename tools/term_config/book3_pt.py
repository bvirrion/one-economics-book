"""Book 3 -- pt. Curation only; the rules live in tools/termlink/.

The pt pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 3 --lang pt --unwrap --apply
  python3 tools/link_defined_terms.py --book 3 --lang pt --apply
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
STOP = {"adaptativa", "adaptativas", "adaptativo", "adaptativos", "ação", "ações", "convexa", "convexas", "convexo", "convexos", "estabilidade", "estabilidades", "estoque", "estoques", "estáveis", "estável", "fluxo", "fluxos", "locais", "local", "monotônica", "monotônicas", "monotônico", "monotônicos", "neutra", "neutras", "neutro", "neutros", "normais", "normal", "participação", "participações", "parâmetro", "parâmetros", "poder", "poderes", "população", "populações", "potência", "potências", "racionais", "racional", "residuais", "residual", "resíduo", "resíduos", "tamanho", "tamanhos", "vinculante", "vinculantes"}  # drafted from book3_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
