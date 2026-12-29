# Benchmark 题库 · 50 道工作簿任务

[回到运行指南与总成绩](../README.md) · [整簿协议](../03-pi-agent/README.md) · [数据来源](PROVENANCE.md)

本目录共 5 组 50 题，含 14 道简单题、19 道中等题、17 道困难题。Ops10、V5-R1 和 Maintenance10 各有 3 易、4 中、3 难，MB10 v4 为 3 易、3 中、4 难，Audit10 为 2 易、4 中、4 难。

每题提供一个 XLSX。V5-R1 中 SBD05、SBD08、SBD10 各另附一份材料。Maintenance10 的 M11–M20 把新增数据放在每本工作簿末尾的「增量」页，无需单独的 CSV。

| 题组与说明 | 机器可读题单 | 面向读者的题面 | 工作簿 |
| --- | --- | --- | --- |
| [Ops10 · 运营模板补全](ops10/README.md) | [ops10/tasks.jsonl](ops10/tasks.jsonl) | [题目与来源](ops10/tasks-and-sources.md) | [ops10/inputs](ops10/inputs) |
| [V5-R1 · 业务决策与放行](v5-r1/README.md) | [v5-r1/tasks.jsonl](v5-r1/tasks.jsonl) | [完整题面](v5-r1/tasks.md) | [v5-r1/books](v5-r1/books) |
| [MB10 v4 · 财务模型构建](mb10-v4/README.md) | [mb10-v4/tasks.jsonl](mb10-v4/tasks.jsonl) | [完整题面](mb10-v4/tasks.md) | [mb10-v4/books](mb10-v4/books) |
| [Audit10 · 财务模型审计修复](audit10/README.md) | [audit10/tasks.jsonl](audit10/tasks.jsonl) | [完整题面](audit10/tasks.md) | [audit10/books](audit10/books) |
| [Maintenance10 · 更新与维护](maintenance10/README.md) | [maintenance10/tasks.jsonl](maintenance10/tasks.jsonl) | [白话说明、完整题面与来源](maintenance10/tasks.md) | [maintenance10/books](maintenance10/books) |

**运行 MB10 v4** 时使用 [A 批](mb10-v4/tasks-A.jsonl) 和 [B 批](mb10-v4/tasks-B.jsonl) 各一次。每批 5 题，两批互不重叠。总表用于统一检索，请勿再运行一次。详见[分批说明](mb10-v4/tasks.md#分批运行)。

机器题单中的相对路径以各题单所在目录为准。所有随题 XLSX、CSV 和 Markdown 附件保留冻结字节。完整性清单见 [SHA256SUMS](SHA256SUMS)。来源和适用条件见 [PROVENANCE.md](PROVENANCE.md)。

运行入口及统一预算见 [工作簿评测规范](../03-pi-agent/README.md)。
五组题单均只向模型提供公开任务和声明的附件。公开的 [score.py](../02-scorers/score.py) 和 [scoring/](../02-scorers/scoring)
用于提交后的离线验收，运行时沙箱只读取题单声明的附件。

## 离线评分

[评分器说明](../02-scorers/README.md)汇总验收规则、场景与复算命令。查看[逐题结果](../04-results/README.md)。

## 数据格式与检查

[任务索引](tasks.csv)按附表 A1 给出题号、类型、难度、输入表数、非空单元格数、公式数、场景数和底稿路径。每个题组的 `tasks.jsonl` 为 UTF-8 JSON Lines，一行一题。`id` 是题号，`prompt` 是完整题面，`difficulty` 和 `capability` 是难度与任务类别，`resources.workbook` 给出底稿、随题文件和可写范围，`deliverable` 规定交付格式。路径相对于题单目录。附件映射的键是智能体看到的文件名，值为磁盘上的相对路径。

从仓库根目录执行 `python3 -B verify.py` 核对题目、资源摘要和 50 个逐题索引，无需模型或第三方库。查看[评分器环境与命令](../02-scorers/README.md)可复算工作簿。五组题共 357 张输入表、948,327 个非空单元格和 11,633 个公式，累计 264 个场景。
