"""复算 §5.1 和表 4。"""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_index import MODELS, SUITES, TABLES, read

rows = read(TABLES / (SUITES[0] + '.csv'))
for col, groups in [('model', MODELS), ('suite', sorted({r['suite'] for r in rows})), ('difficulty', ['easy','medium','hard'])]:
    for group in groups:
        subset = [r for r in rows if r[col] == group]
        print(f"{group}　通过 {sum(int(r['score']) for r in subset)}/{len(subset)}", dict(Counter(r['category'] for r in subset)))
print('合计', dict(Counter(r['category'] for r in rows)))
