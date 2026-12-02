"""Book 2 -- ar. Curation only; the rules live in tools/termlink/.

The ar pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 2 --lang ar --unwrap --apply
  python3 tools/link_defined_terms.py --book 2 --lang ar --apply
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
STOP = {"أدنى", "أسهم", "أفكار", "احتياطي", "احتياطيات", "استثمارات", "استراتيجيات", "استراتيجية", "اعتيادي", "الأجل الطويل", "الأجل القصير", "الإهلاك", "الاستثمار", "الاستدامة", "الاستهلاك", "التجميع", "التحميل", "التوسع", "العرض في الأجل الطويل", "العرض في الأجل القصير", "الفرز", "المضاربة", "الوقاية", "توسعات", "حصة", "حصص", "دنيا", "رديء", "سائد", "سهم", "طبيعي", "عادةً", "عادي", "فكرة", "مثبت", "مثبتة", "مستدام", "مستدامة", "مضاربات", "مهيمن", "نصيب"}  # drafted from book2_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
