"""Book 3 -- zh. Curation only; the rules live in tools/termlink/.

The zh pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 3 --lang zh --unwrap --apply
  python3 tools/link_defined_terms.py --book 3 --lang zh --apply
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
STOP = {'凸的', '单调的', '参与率', '功率', '权力', '股票', '力量', '总体', '有约束力的', '理性的', '自适应', '流动', '规模', '幂', '单调', '中性的', '正常的', '稳定性', '中立的', '紧的', '有效', '局部的', '稳定的', '流量', '大小', '残差', '存量', '参与', '自适应的', '参数', '剩余', '正态的', '流', '人口'}  # + two-sense words from the per-target link census (2026-12-02)
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
