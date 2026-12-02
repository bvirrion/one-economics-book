"""Book 3 -- hi. Curation only; the rules live in tools/termlink/.

The hi pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 3 --lang hi --unwrap --apply
  python3 tools/link_defined_terms.py --book 3 --lang hi --apply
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
STOP = {"अनुकूली", "अवशिष्ट", "अवशिष्टों", "आकार", "आकारों", "उत्तल", "एकदिष्ट", "जनसंख्या", "जनसंख्याएँ", "तटस्थ", "तर्कसंगत", "पैरामीटर", "पैरामीटरों", "प्रवाह", "प्रवाहों", "बाध्यकारी", "भागीदारी", "शक्ति", "शक्तियाँ", "सामान्य", "स्टॉक", "स्टॉकों", "स्थानीय", "स्थिर", "स्थिरता", "स्थिरताएँ"}  # drafted from book3_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
