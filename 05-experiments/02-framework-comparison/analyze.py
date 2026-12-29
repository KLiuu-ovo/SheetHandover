"""复算 §5.2 的配对统计。每个模型按题号连接两个客户端。"""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_index import SUITES, TABLES, read

rows = read(TABLES / (SUITES[1] + '.csv'))
for model in sorted({r['model'] for r in rows}):
    a, b = [{r['id']:r for r in rows if r['model']==model and r['harness']==h} for h in ('claude-code','opencode')]
    if set(a)!=set(b) or len(a)!=50:
        raise ValueError(model)
    counts = Counter(a[k]['score']+b[k]['score'] for k in a)
    common = [k for k in a if a[k]['submitted']==b[k]['submitted']=='1']
    print(model, '双方通过',counts['11'],'仅 Claude Code',counts['10'],'仅 OpenCode',counts['01'],'均未通过',counts['00'])
    for subset in [a,common,set(a)-set(common)]:
        print(len(subset), '题，Claude Code 与 OpenCode 各通过',*[sum(int(d[k]['score']) for k in subset) for d in (a,b)])
