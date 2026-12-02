"""Book 2 -- pt. Curation only; the rules live in tools/termlink/.

The pt pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 2 --lang pt --unwrap --apply
  python3 tools/link_defined_terms.py --book 2 --lang pt --apply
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
STOP = {"Ação", "Ideias", "Normal", "Oferta de curto prazo", "Oferta de longo prazo", "agrupamento", "agrupamentos", "ancorada", "ancoradas", "ancorado", "ancorados", "ação", "ações", "carregamento", "carregamentos", "curto prazo", "depreciação", "dominante", "dominantes", "especulação", "especulações", "estratégia", "estratégias", "expansão", "expansões", "ideia", "ideias", "inferior", "inferiores", "investimento", "investimentos", "longo prazo", "normais", "normal", "normalmente", "oferta de curto prazo", "oferta de longo prazo", "prevenção", "reservas", "sustentabilidade", "sustentáveis", "sustentável", "triagem"}  # drafted from book2_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
