"""复算 §5.3 的覆盖率、稳定通过率、配对分歧与图 4 失分环节。"""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_index import MODELS, SUITES, TABLES, read

rows = read(TABLES / (SUITES[2] + '.csv'))
for model in MODELS[:2]:
    for level in ('全部','easy','medium','hard'):
        subset=[r for r in rows if r['model']==model and level in ('全部',r['difficulty'])]
        totals=Counter()
        for r in subset:
            totals[r['id']] += int(r['score'])
        if len(subset)!=5*len(totals):
            raise ValueError(model)
        print(model, level, '通过',sum(totals.values()),'至少一次',sum(n>0 for n in totals.values()),
              '五次全过',sum(n==5 for n in totals.values()),'同题两两分歧',sum(n*(5-n) for n in totals.values()))
        print(dict(Counter(r['category'] for r in subset)))
