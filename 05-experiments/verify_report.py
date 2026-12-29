"""从逐题表复算分组和配对结果。默认检查，--write 导出汇总，均不调用模型。"""
import argparse
import csv
import io
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "04-results/tables"
CHECK = BASE


def read_csv(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def require(ok, context):
    if not ok:
        raise ValueError(context)


def export(rows, write):
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    data = out.getvalue().encode("utf-8-sig")
    p = CHECK / "report-summary.csv"
    if write:
        p.write_bytes(data)
    require(data == p.read_bytes(), p)


def main(write=False):
    one = read_csv(BASE / "01-pi-baseline.csv")
    two = read_csv(BASE / "02-framework-comparison.csv")
    three = read_csv(BASE / "03-repeated-runs.csv")
    require([len(one), len(two), len(three)] == [400, 200, 500], "实验范围")
    ids = {r["id"]: (r["suite"], r["difficulty"]) for r in one}
    require(len(ids) == 50, "任务数")
    first = {}
    summary = []
    for exp, records, n in [(1, one, 1), (2, two, 1), (3, three, 5)]:
        groups = defaultdict(list)
        for r in records:
            m, k, h = r['model'], r['id'], r.get('harness', 'Pi')
            groups[m, h].append(r)
            require(k in ids and r['difficulty'] == ids[k][1], (m, k, h))
            score = int(r['score'])
            require(score in (0, 1) and score <= int(r['submitted']), (m, k, h))
            sha = r['artifact_sha256']
            if exp == 1:
                first[m, k] = score, sha or ''
            if exp == 3 and int(r['repeat']) == 1:
                require(first[m, k] == (score, sha or ''), (m, k, '首次运行'))
        require(len(groups) == {1: 8, 2: 4, 3: 2}[exp], exp)
        for (model, harness), group in sorted(groups.items()):
            require(len(group) == 50 * n and len({(r['id'], r.get('repeat')) for r in group}) == len(group), model)
            for part in ('总体','mb10-v4','ops10','audit10','maintenance10','v5-r1','easy','medium','hard'):
                rows = [r for r in group if part == '总体' or part in ids[r['id']]]
                successes = Counter()
                for r in rows:
                    successes[r['id']] += int(r['score'])
                require(len(rows) == n * len(successes) > 0, (model, part))
                summary.append(dict(实验=exp,模型=model,框架=harness,分组=part,任务数=len(successes),
                                    运行次数=len(rows),提交=sum(int(r['submitted']) for r in rows),
                                    通过=sum(successes.values()),环境故障=sum(r['state']=='environment_error' for r in rows),
                                    至少一次通过=sum(v>0 for v in successes.values()) if n==5 else '',
                                    五次均通过=sum(v==5 for v in successes.values()) if n==5 else '',
                                    同题两两分歧=sum(v*(n-v) for v in successes.values()) if n==5 else ''))
        print('实验', exp, '通过', sum(int(r['score']) for r in records), '/',len(records))
    pairs = read_csv(BASE/'paired-statistics.csv')
    scores = {(r['model'],r['harness'],r['id']):r['score'] for r in two}
    require(len(pairs)==2 and {r['model'] for r in pairs}=={r['model'] for r in two}, '配对模型')
    for r in pairs:
        require((r['A'],r['B'])==('claude-code','opencode'), '配对框架')
        counts = Counter(scores[r['model'],r['A'],k]+scores[r['model'],r['B'],k] for k in ids)
        require([counts[k] for k in ('11','10','01','00')]==
                [int(r[k]) for k in ('both_pass','A_only','B_only','neither')], r)
        match = {(s['id'],s['harness']):s for s in two if s['model']==r['model']}
        shared = [k for k in ids if all(match[k,h]['submitted']=='1' for h in (r['A'],r['B']))]
        totals = [sum(int(match[k,h]['score']) for k in shared) for h in (r['A'],r['B'])]
        require([len(shared),*totals] == [int(r[k]) for k in ('shared_submitted','shared_A_pass','shared_B_pass')], r)
    export(summary,write)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    main(parser.parse_args().write)
