"""Pi 单题运行与按组采集。实验三的首跑直接引用实验一。"""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import runpy
import subprocess
import sys

from build_index import BANK, MODELS, ROOT, SUITES, TABLES, read

PI = ROOT / '03-pi-agent'
CONFIG = Path(__file__).resolve().parent / SUITES[0] / 'configs'
SCORER = ROOT / '02-scorers/score.py'


def make_batches(tasks, names):
    batches = defaultdict(list)
    for case, (suite, pair) in tasks.items():
        if names and case not in names:
            continue
        if suite == 'audit10':
            suite += '-a' if int(case[-3:]) <= 5 else '-b'
        batches[suite].append(pair)
    return batches


def execute(number):
    repeats = (1,) if number == 1 else (2, 3, 4, 5)
    models = MODELS if number == 1 else MODELS[:2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model', choices=models, required=True)
    parser.add_argument('--task', nargs='+', choices=[r['编号'] for r in read(BANK / 'tasks.csv')])
    parser.add_argument('--repeat', type=int, choices=repeats, required=number == 3, default=1)
    parser.add_argument('--action', choices=['plan', 'check', 'simulate', 'run'], default='plan',
                        help='默认仅冻结计划。run 会访问付费模型服务。')
    parser.add_argument('--out', type=Path, required=True, help='指定新的输出目录')
    args = parser.parse_args()
    output = args.out.resolve()
    if output == ROOT or (ROOT in output.parents and ROOT / 'outputs' not in output.parents and output != ROOT / 'outputs'):
        parser.error('请写入仓库 outputs 下的新目录或项目外的新目录')
    if output.exists():
        parser.error('输出目录已存在，请为独立运行指定新目录')
    cli = runpy.run_path(str(SCORER))
    import protocol
    import workflow_harness
    cfg = protocol.read(CONFIG / (args.model + '.json'))
    groups = make_batches(cli['published_tasks'](), args.task)
    expected = {r['id']:r['task_hash'] for r in read(TABLES / (SUITES[number-1]+'.csv'))
                if r['model'] == args.model and int(r['repeat']) == args.repeat}
    output.mkdir(parents=True)
    for name, pairs in groups.items():
        dest = output / args.model / f'repeat-{args.repeat}' / name
        dest.mkdir(parents=True)
        plan = workflow_harness.build(pairs, cfg, team=args.model == MODELS[0])
        for t in plan['tasks']:
            if t['task_hash'] != expected[t['id']]:
                raise ValueError(f"题面、输入或预算不符 {t['id']}")
        print(name, [t['id'] for t in plan['tasks']], flush=True)
        protocol.write(dest/'plan.json', plan)
    if args.action == 'plan':
        return
    for file in sorted(output.glob('*/*/*/plan.json')):
        cmd = [sys.executable, '-B', str(PI/'harness.py'), args.action, '--plan', str(file)]
        if args.action != 'check':
            cmd.extend(['--trace', '--out', str(file.parent)])
        subprocess.run(cmd, cwd=PI, check=True)
        if args.action == 'run':
            run, = file.parent.glob('live-*')
            subprocess.run([sys.executable, '-B', str(SCORER), '--run', str(run),
                            '--out', str(file.parent / 'grades')], cwd=ROOT, check=True)
