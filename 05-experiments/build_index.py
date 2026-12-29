"""根据三个逐题表和题库清单生成按附录题号排列的索引。默认只读核验。"""
import argparse
from collections import defaultdict
import csv
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / '01-benchmark'
RESULTS = ROOT / '04-results'
TABLES = RESULTS / 'tables'
SUITES = ['01-pi-baseline', '02-framework-comparison', '03-repeated-runs']
MODELS = ['deepseek-v4.1-flash-1017', 'deepseek-v4.1-flash-1214', 'deepseek-v4-pro-0813',
          'qwen3.8-max-0902', 'qwen3.8-flash', 'qwen4-max', 'qwen4-35b-a3b', 'kimi-k3.1-pro']


def read(p):
    with p.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def relative(p, folder):
    return Path(os.path.relpath(p, folder)).as_posix()


def check_or_write(p, lines, write):
    rendered = '\n'.join(lines).strip() + '\n'
    if write:
        p.write_text(rendered, encoding='utf-8')
    elif rendered != p.read_text(encoding='utf-8'):
        raise ValueError(f'逐题索引和结果不一致 {p}')


def detail(title, rows, folder, shared=False):
    lines = ['## ' + title, '', '| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |',
             '| --- | --- | --- | --- | ---: | --- | --- | --- |']
    for row in sorted(rows, key=lambda r: (MODELS.index(r['model']), r['harness'], int(r['repeat']))):
        def link(key, label):
            if not row[key]:
                return '—'
            return '[' + label + '](' + relative(ROOT / row[key], folder) + ')'
        label = '第 ' + row['repeat'] + ' 次'
        if shared and row['model'] in MODELS[:2]:
            label += '（实验一、三共用）'
        cells = [row['model'], row['harness'], label, row['category'], row['turns'],
                 link('trace', '轨迹'), link('answer', 'XLSX'), link('grading', '明细')]
        lines.append('| ' + ' | '.join(cells) + ' |')
    return lines + ['']


def main(write=False):
    order = read(BANK / 'tasks.csv')
    maps = [defaultdict(list) for _ in SUITES]
    for name, lookup in zip(SUITES, maps):
        for row in read(TABLES / (name + '.csv')):
            lookup[row['id']].append(row)
    if len(order) != 50 or len({r['编号'] for r in order}) != 50:
        raise ValueError('题库索引应含 50 个不同题号')
    index = ['# 逐题结果与 Agent 轨迹', '',
             '[报告案例](cases.md) · [分组统计](tables/report-summary.csv) · [实验一](tables/01-pi-baseline.csv) · [实验二](tables/02-framework-comparison.csv) · [实验三](tables/03-repeated-runs.csv)', '',
             '[字段与文件说明](tables/README.md) · [复算环境](../02-scorers/README.md) · [三组实验代码](../05-experiments/README.md)', '',
             '在项目根目录使用 Python 3.10+ 运行 `python3 -B verify.py` 即可核对本页全部计数。每题目录按框架、模型和运行次序组织。', '',
             '题号按报告附表 A1 排列。点击题号，查看该题的题面、输入和 20 次独立运行。实验一包含 8 个 Pi 模型，实验二包含两个模型在两套原生框架下的 4 次运行。实验三中，两个版本各自的首跑与实验一共用，另有 8 次独立运行。', '',
             '下表各列为通过数。1017 和 1214 两列计入各自全部五次运行。', '',
             '| 附表 | 题号 | 任务 | 题型 | 难度 | Pi 单次 | 原生框架 | 1017 | 1214 |',
             '| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |']
    for i, item in enumerate(order):
        k = item['编号']
        folder = RESULTS / k
        one, two, three = [lookup[k] for lookup in maps]
        repeated = [r for r in three if r['repeat'] != '1']
        if [len(one), len(two), len(three), len(repeated)] != [8, 4, 10, 8]:
            raise ValueError(k)
        counts = [sum(int(r['score']) for r in group) for group in [one, two]]
        counts.extend(sum(int(r['score']) for r in three if r['model'] == m) for m in MODELS[:2])
        rates = [f'{x}/{y}' for x, y in zip(counts, (8, 4, 5, 5))]
        index.append('| ' + ' | '.join([item['索引'], f'[{k}]({k}/README.md)', item['任务'],
                     item['题型'], item['难度'], *rates]) + ' |')
        navigation = ['[全部题号](../README.md)']
        for pos, label in ((i - 1, '上一题'), (i + 1, '下一题')):
            if 0 <= pos < len(order):
                navigation.append(f"[{label}](../{order[pos]['编号']}/README.md)")
        manifest = BANK / one[0]['suite'] / 'tasks.jsonl'
        task, = [t for t in map(json.loads, manifest.read_text(encoding='utf-8').splitlines()) if t['id'] == k]
        work = task['resources']['workbook']
        src = manifest.parent / work['xlsx']
        if item['来源'] != one[0]['input'] or ROOT / item['来源'] != src:
            raise ValueError(k + ' 输入路径')
        navigation += ['[初始工作簿](' + relative(src, folder) + ')', '[题单](' + relative(manifest, folder) + ')']
        for label, file in work.get('files', {}).items():
            navigation.append('[' + label + '](' + relative(manifest.parent / file, folder) + ')')
        body = [f"# {item['索引']}　{k}　{item['任务']}", '', ' · '.join(navigation), '',
                f"{item['题型']} · {item['难度']} · {item['输入表']} 张输入表 · {item['场景']} 个验收场景", '',
                '<details><summary>展开题面</summary>', '', '```text', task['prompt'], '```', '', '</details>', '',
                f'Pi 单次通过 {rates[0]}，原生框架通过 {rates[1]}。五次运行中，1017 通过 {rates[2]}，1214 通过 {rates[3]}。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。', '']
        body += detail('实验一　Pi 单次运行', one, folder, True)
        body += detail('实验二　Claude Code 与 OpenCode', two, folder)
        body += detail('实验三　Pi 第 2 至 5 次运行', repeated, folder)
        check_or_write(folder / 'README.md', body, write)
    check_or_write(RESULTS / 'README.md', index, write)
    print('50 份逐题索引与三张结果表一致。')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    main(parser.parse_args().write)
