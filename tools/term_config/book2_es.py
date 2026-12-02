"""Book 2 -- es. Curation only; the rules live in tools/termlink/.

The es pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 2 --lang es --unwrap --apply
  python3 tools/link_defined_terms.py --book 2 --lang es --apply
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
STOP = {"Acciones", "Acción", "Cuota", "Cuotas", "Idea", "Ideas", "Normal", "Normales", "Oferta a corto plazo", "Oferta a largo plazo", "Ofertas a corto plazo", "Ofertas a largo plazo", "Participaciones", "Participación", "acciones", "acción", "agrupaciones", "agrupación", "agrupamiento", "agrupamientos", "anclada", "ancladas", "anclado", "anclados", "carga", "cargas", "corto plazo", "cribado", "cribados", "cuota", "cuotas", "depreciaciones", "depreciación", "dominante", "dominantes", "especulaciones", "especulación", "estrategia", "estrategias", "expansiones", "expansión", "idea", "ideas", "inferior", "inferiores", "inversiones", "inversión", "largo plazo", "normal", "normales", "normalmente", "oferta a corto plazo", "oferta a largo plazo", "ofertas a corto plazo", "ofertas a largo plazo", "participaciones", "participación", "prevenciones", "prevención", "recargo", "recargos", "reserva", "reservas", "sostenibilidad", "sostenible", "sostenibles"}  # drafted from book2_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
