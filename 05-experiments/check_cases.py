"""从已交工作簿重做报告中的交接、付款上限、来源冲突与常量公式检验。"""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import math
import runpy
import sys

from openpyxl import load_workbook
from build_index import ROOT, RESULTS, TABLES, SUITES, read

sys.path.insert(0, str(ROOT / '02-scorers'))
sys.path.insert(0, str(ROOT / '03-pi-agent'))
from scoring import maintenance as mt, v5_r1 as decision
from scoring.workbook import run_recalc, change, sha
from workflow_harness import image_id

DATA = RESULTS / 'diagnostics'
PI = read(TABLES / (SUITES[0] + '.csv'))
NATIVE = read(TABLES / (SUITES[1] + '.csv'))


def check(got, expected, label):
    if str(got) == str(expected):
        return
    try:
        if math.isclose(float(got), float(expected), rel_tol=1e-8, abs_tol=1e-7):
            return
    except (TypeError, ValueError):
        pass
    raise ValueError((label, got, expected))


def copy_for_test(row, target, edits, number=None):
    fn = ROOT / row['answer']
    check(sha(fn), row['artifact_sha256'], fn)
    wb = load_workbook(fn, keep_links=False)
    if number is None:
        for key, value in edits.items():
            sheet, address = key.split('!')
            wb[sheet][address] = value
    else:
        change(wb, edits)
        decision.prepare_recalc(wb)
        decision.rules.normalize_for_recalc(wb, number, ROOT / row['input'])
    wb.save(target)
    wb.close()


def reproduce(folder, image):
    src, dest = folder / 'in', folder / 'out'
    src.mkdir()
    dest.mkdir()
    dest.chmod(0o777)
    todo, maintenance, road, repo = set(), {}, {}, {}
    for i, row in enumerate(PI):
        task, model = row['id'], row['model']
        if not row['answer']:
            continue
        if (task == 'M13' and row['score'] == '0') or (task == 'M16' and model == 'qwen3.8-max-0902'):
            book = load_workbook(ROOT / row['input'], read_only=True)
            source = {s.title:list(s.values) for s in book}
            book.close()
            constants, _ = mt.expected(task, source, {})
            book = load_workbook(ROOT / row['answer'])
            wrong = 0
            for key, ref in constants.items():
                sheet, address = key.split('!')
                cell = book[sheet][address]
                wrong += int(cell.data_type in ('f','e') or not mt.matches(cell.value, ref))
            book.close()
            for j, edit in enumerate([{}, *mt.SCENARIOS[task]]):
                name = f'hand{i}'
                copy_for_test(row, src / f'{name}-{j}.xlsx', edit)
                todo.add((name, j))
                maintenance[task, model, j] = (name, wrong, mt.expected(task, source, edit)[1])
        if task == 'SBD08':
            original = ROOT / row['input']
            edits = [{}, decision.probes(8)[0], decision.rules.road_source_probe(original)]
            for j, edit in enumerate(edits):
                name = f'road{i}'
                copy_for_test(row, src / f'{name}-{j}.xlsx', edit, 8)
                todo.add((name, j))
                road[model, j] = name
    wb = load_workbook(original)
    change(wb, edits[2])
    decision.prepare_recalc(wb)
    wb.save(src / 'reference-2.xlsx')
    wb.close()
    todo.add(('reference', 2))
    for i, row in enumerate(PI + NATIVE):
        if row['id'] != 'SBD09' or row['score'] != '1':
            continue
        for j, edit in enumerate([{}, {'抵押券成交':{'C99':451978000000}}]):
            name = f'repo{i}'
            copy_for_test(row, src / f'{name}-{j}.xlsx', edit, 9)
            todo.add((name, j))
            ref = decision.results(9, ROOT / row['input'], {}, edit)['每日审批'][80,5]
            repo[row['model'], row['harness'], j] = (name, ref)

    run_recalc(folder, todo, image, folder / 'cases.log')
    for r in read(DATA / 'handover.csv'):
        j = int(r['场景'])
        name, wrong, targets = maintenance.pop((r['题号'], r['模型'], j))
        stats = mt.compare(dest / f'{name}-{j}.xlsx', targets)
        for actual, field in [(stats['checked'],'检查'), (stats['passed'],'通过'), (wrong,'静态不符数')]:
            check(actual, r[field], (name, j, field))
    print('M13、M16　四份工作簿的静态字段与 12 组计算检查一致。')
    for j, desc in enumerate(['原申请', '降至10万美元', '只更正账目']):
        ref = decision.results(8, dest/'reference-2.xlsx' if j==2 else original, {},
                               edits[j] if j!=2 else {})['方案审批']
        for r in read(DATA / 'SBD08.csv'):
            if r['输入'] != desc:
                continue
            name = road.pop((r['模型'], j))
            wb = load_workbook(dest / f'{name}-{j}.xlsx', data_only=True)
            for key, want, got in [((5,2),'应选','实选'), ((2,6),'A应批','A实批'), ((3,6),'B应批','B实批'),
                                    ((2,5),'A上限应为','A上限实际'), ((3,5),'B上限应为','B上限实际')]:
                check(ref[key], r[want], (name, j, want))
                check(wb['方案审批'].cell(*key).value, r[got], (name, j, got))
            wb.close()
    print('SBD08　21 组推荐、单案审批和上限一致。')
    for r in read(DATA / 'SBD09.csv'):
        j = int(r['是否补充变更'])
        name, ref = repo.pop((r['模型'], r['框架'], j))
        wb = load_workbook(dest / f'{name}-{j}.xlsx', data_only=True)
        check(ref, r['审批E80参考'], name)
        for sheet, cell, key in [('每日审批','E80','审批E80实际'), ('抵押券成交','C99','明细C99'), ('操作公告','E110','公告E110')]:
            check(wb[sheet][cell].value, r[key], name)
        wb.close()
    if maintenance or road or repo:
        raise ValueError('案例清单不完整')
    print('SBD09　公告不变、成交明细单独调高时，两份答卷均继续放行。')


def fixed_formula(folder, image):
    row, = [r for r in PI if r['id']=='M11' and r['model']=='qwen3.8-max-0902']
    wb = load_workbook(ROOT / row['answer'])
    wb['季报']['B5'] = '=619.5'
    book = folder / 'constant.xlsx'
    wb.save(book)
    wb.close()
    tasks = runpy.run_path(str(ROOT/'02-scorers/score.py'))['published_tasks']()
    actual = mt.grade({'M11':book}, {k:t for k,(_,t) in tasks.items()}, image, folder/'M11.log')
    if actual != json.loads((DATA/'M11.json').read_bytes()):
        raise ValueError('M11 反例与记录不符')
    print('M11　常量公式在三个场景下分别通过 100、99、99 项。')


if __name__ == '__main__':
    image = image_id()
    with TemporaryDirectory() as d:
        reproduce(Path(d), image)
        fixed_formula(Path(d), image)
