"""只读核对 SheetHandover 题库、运行证据和论文统计。无需 Git、Docker 或 API。"""
import csv
import sys
import hashlib
import json
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BANK = ROOT / "01-benchmark"
SCORERS = ROOT / "02-scorers"
RESULTS = ROOT / "04-results"
CODE = ROOT / "05-experiments"
sys.path.insert(0, str(CODE))
from acceptance import classify
from build_index import main as verify_index
from verify_report import main as verify_report
DIFFICULTIES = {
    "mb10-v4": (3, 3, 4), "ops10": (3, 4, 3), "audit10": (2, 4, 4),
    "maintenance10": (3, 4, 3), "v5-r1": (3, 4, 3),
}


def require(ok, context):
    if not ok:
        raise ValueError(context)


def path(name, base=ROOT):
    # 按清单定位文件，不依赖 Git 或文件系统枚举时采用的 Unicode 形式。
    p = base / unicodedata.normalize("NFC", name)
    require(p.resolve().is_relative_to(base) and p.is_file(), f"缺少文件或路径越界 {p}")
    return p


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def json_lines(p):
    return [json.loads(line) for line in p.read_bytes().splitlines() if line.strip()]


def check_bank():
    manifest = set()
    for line in (BANK / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split(maxsplit=1)
        p = path(name, BANK)
        require(p not in manifest and sha(p) == digest, f"重复清单项或 SHA-256 不符 {name}")
        manifest.add(p)

    rules = set()
    for line in (SCORERS / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split(maxsplit=1)
        rule = path(name, SCORERS)
        require(rule not in rules and sha(rule) == digest, name)
        rules.add(rule)
    require(len(rules) == 4 and rules == set(SCORERS.rglob("*.json")), "验收数据清单")
    expected = set()
    tasks = {}
    for suite, counts in DIFFICULTIES.items():
        folder = BANK / suite
        index = folder / "tasks.jsonl"
        expected.add(index)
        rows = json_lines(index)
        levels = Counter(t["difficulty"] for t in rows)
        require(levels == dict(zip(("easy", "medium", "hard"), counts)), f"{suite} 难度分布有误")
        for t in rows:
            case = t["id"]
            require(case and case not in tasks and t["prompt"].strip(), f"题面缺失或题号重复 {case}")
            book = t["resources"]["workbook"]
            xlsx = path(book["xlsx"], folder)
            tasks[case] = (suite, t["difficulty"], xlsx)
            expected.add(xlsx)
            expected.update(path(f, folder) for f in book.get("files", {}).values())
        if suite == "mb10-v4":
            batches = [folder / f"tasks-{key}.jsonl" for key in ("A", "B")]
            expected.update(batches)
            a, b = map(json_lines, batches)
            require(len(a) == len(b) == 5 and all(t in a + b for t in rows), "建模 A/B 与总题单不符")
    require(manifest == expected and len(manifest) == 60, f"题库清单覆盖异常 {manifest ^ expected}")
    print(f"题库通过 · {len(manifest)} 个输入文件，4 份评分数据，5 组 {len(tasks)} 题（易 14、中 19、难 17）", flush=True)
    return tasks


def check_configs(runs):
    common = json.loads(path("03-pi-agent/config/team-workbook.json").read_bytes())
    configs = CODE / "01-pi-baseline/configs"
    models = {r["model"] for r in runs.values() if r["harness"] == "Pi"}
    require({p.stem for p in configs.glob("*.json")} == models, "Pi 模型配置")
    for model in models:
        cfg = json.loads((configs / (model + ".json")).read_bytes())
        require(cfg["models"] == [model] and cfg["tiers"] == common["tiers"], model)
        require(cfg["shared"]["temperature"] == (1.0 if model.startswith("kimi-") else 0.2)
                and not cfg["shared"]["enable_thinking"], model)


def check_records(tasks):
    runs, task_hashes, books = {}, {}, set()
    rows = submissions = 0
    for i, exp in enumerate(("01-pi-baseline", "02-framework-comparison", "03-repeated-runs"), 1):
        with (RESULTS / "tables" / (exp + ".csv")).open(encoding="utf-8-sig", newline="") as f:
            records = list(csv.DictReader(f))
        categories = Counter()
        for r in records:
            case, model, harness = r["id"], r["model"], r["harness"]
            suite, level, book = tasks[case]
            require((suite, level, book) == (r["suite"], r["difficulty"], path(r["input"])), case)
            require(harness in ({"opencode", "claude-code"} if i == 2 else {"Pi"}), harness)
            require(1 <= int(r["repeat"]) <= (5 if i == 3 else 1), case)
            ident = harness, model, case, r["repeat"]
            require(task_hashes.setdefault(case, r["task_hash"]) == r["task_hash"], case)
            rows += 1
            categories[r["category"]] += 1
            submissions += int(r["submitted"])
            if ident in runs:
                require(i == 3 and r["repeat"] == "1" and r == runs[ident], f"首跑不一致 {ident}")
                continue
            require(i != 3 or r["repeat"] != "1", f"缺少首跑 {ident}")
            runs[ident] = r
            result, trace = path(r["grading"]), path(r["trace"])
            require(result.with_name("trace.json") == trace and sha(trace) == r["trace_sha256"], trace)
            g = json.loads(result.read_bytes())
            for key in ("id", "model", "harness", "suite", "difficulty", "repeat", "state", "score",
                        "submitted", "category", "artifact_sha256", "trace_sha256", "plan_id", "task_hash"):
                require(str(g[key]) == r[key], f"{result} {key}")
            for key, value in g["metrics"].items():
                require(r[key] == ("" if value is None else str(value)), f"{result} {key}")
            calls = json.loads(trace.read_bytes())["calls"]
            delta = len(calls) - int(r["turns"])
            require(calls and delta in ((0, 1) if r["state"] == "deadline" else (0,)), trace)
            stage = classify(g["state"], g["grading_detail"])
            require(stage == r["category"] and int(stage == "通过") == g["score"], result)
            require(bool(r["answer"]) == bool(r["artifact_sha256"]) == (r["state"] == "submitted")
                    == bool(g["submitted"]), result)
            if r["answer"]:
                digest = sha(path(r["answer"]))
                require(path(r["answer"]) == result.with_name("output.xlsx")
                        and digest == r["artifact_sha256"] == g["grading_detail"].get("artifact_sha256", digest), result)
                books.add((case, digest))
        print(exp, len(records), dict(categories), flush=True)
    require((rows, len(runs), submissions, len(books)) == (1100, 1000, 952, 858), "覆盖范围")
    require({p.name for p in RESULTS.iterdir() if p.is_dir()} == set(tasks) | {"diagnostics", "tables"}, "题号目录")
    for case in tasks:
        subset = [r for r in runs.values() if r["id"] == case]
        require(len(subset) == 20 and (RESULTS / case / "README.md").is_file(), case)
        for r in subset:
            require(path(r["trace"]).is_relative_to(RESULTS / case / r["harness"] / r["model"]), case)
    check_configs(runs)
    for field, filename in (("trace", "trace.json"), ("grading", "result.json"), ("answer", "output.xlsx")):
        expected = {ROOT / r[field] for r in runs.values() if r[field]}
        require(expected == set(RESULTS.rglob(filename)), f"{filename} 文件集合与清单不符")
    checks = json.loads((RESULTS / "diagnostics/draft-checks.json").read_bytes())["records"]
    require(len(checks) == 4, "草稿诊断")
    for check in checks:
        r = runs[check["harness"], check["model"], check["id"], "1"]
        require(r["submitted"] == r["score"] == "0" and check["trace_sha256"] == r["trace_sha256"]
                and check["trace"] == r["trace"], check["id"])
    print("三表共 1,100 条，1,000 次独立运行，952 条交卷，按题号和摘要去重后 858 份答卷。")


if __name__ == "__main__":
    check_records(check_bank())
    verify_report()
    verify_index()
    print("离线核验通过。工作簿公式复算另用 02-scorers/rescore.py。")
