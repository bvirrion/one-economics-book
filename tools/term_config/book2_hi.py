"""Book 2 -- hi. Curation only; the rules live in tools/termlink/.

The hi pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 2 --lang hi --unwrap --apply
  python3 tools/link_defined_terms.py --book 2 --lang hi --apply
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
STOP = {'रणनीतियाँ', 'स्थिरीकृत', 'भार', 'छंटनी', 'सामान्यतः', 'निवेश', 'सट्टेबाज़ी', 'मूल्यह्रास', 'हिस्से', 'भंडार', 'निम्न', 'हिस्सा', 'सततता', 'सामान्य', 'प्रतिफल', 'समूहन', 'दीर्घकाल', 'रणनीति', 'सतत', 'रोकथाम', 'आरक्षित निधि', 'दीर्घकालिक पूर्ति', 'स्थिर', 'अल्पकालिक पूर्ति', 'विचार', 'निकृष्ट', 'शेयर', 'विस्तार', 'अल्पकाल', 'प्रमुख'}  # + two-sense words from the per-target link census (2026-12-02)
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
