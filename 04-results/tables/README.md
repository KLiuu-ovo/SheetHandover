# 结果表格式

[按题号查看](../README.md) · [案例](../cases.md) · [复算方法](../../02-scorers/README.md)

逐题表使用 UTF-8 CSV，首行为字段名。三表结构相同，路径相对于仓库根目录。

| 文件 | 记录 | 统计单位 |
| --- | ---: | --- |
| [实验一](01-pi-baseline.csv) | 400 | 模型与题号 |
| [实验二](02-framework-comparison.csv) | 200 | 模型、原生框架与题号 |
| [实验三](03-repeated-runs.csv) | 500 | 版本、题号与运行次序 |
| [同题配对](paired-statistics.csv) | 2 | 每行一个模型。A 为 Claude Code，B 为 OpenCode |
| [报告汇总](report-summary.csv) | 126 | 每个实验组分总体、五种题型和三档难度 |

- `model`、`harness`、`id`、`repeat` 共同定位运行。实验一与三的 100 条共享记录使用相同路径。1,000 次独立运行中有 866 次交卷，按题号与内容摘要去重后有 858 份工作簿。
- `input` 指向底稿。`trace` 指向 JSON 轨迹，`calls` 按模型轮次排列，一轮可能发起多次工具调用。工具返回通常在下一轮请求中可见。`answer` 指向提交的工作簿，未提交时为空。
- `grading` 指向每次运行的 result.json，其中 `metrics` 记录轮次、工具次数、耗时和用量，`grading_detail` 记录分项检查。未交卷时后者为 null。
- `state` 记录终止状态，`submitted` 表示是否交卷，`score` 是 0 或 1。`category` 将已交卷文件按固定约束、原始场景、变更场景的顺序归入首个失分环节。

在根目录执行 `python3 -B verify.py` 核验所有运行和汇总。可按[实验代码说明](../../05-experiments/README.md)分别生成统计，无需模型服务。
