"""Book 2 -- zh. Curation only; the rules live in tools/termlink/.

The zh pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 2 --lang zh --unwrap --apply
  python3 tools/link_defined_terms.py --book 2 --lang zh --apply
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
# Drafted from book2_en.py by stop_draft.py (2026-12-02), plus Chinese-only two-sense words from the link census.
STOP = {'锚定的', '正常', '理念', '想法', '正常的', '储备金', '占主导地位的', '低档品', '劣等', '劣等品', '观点', '通常', '可持续', '贬值', '锚定', '长期供给', '防范', '正常地', '可持续的', '加载费用', '思想', '可持续性', '扩张', '折旧', '收益', '风险分摊', '投资', '投机', '甄别', '主导的', '低档', '策略', '附加费用', '一般来说', '混同均衡', '预防', '短期', '筛选', '扩大', '份额', '股份', '常态', '防止', '长期', '市场份额', '准备金', '战略', '股票', '短期供给', '主导', '汇集', '储备'}
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
