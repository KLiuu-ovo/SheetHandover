# 2-08　ops-H01　促销分摊

[全部题号](../README.md) · [上一题](../ops-M04/README.md) · [下一题](../ops-H02/README.md) · [初始工作簿](../../01-benchmark/ops10/inputs/H01.xlsx) · [题单](../../01-benchmark/ops10/tasks.jsonl)

补全 · 困难 · 12 张输入表 · 3 个验收场景

<details><summary>展开题面</summary>

```text
区域联合促销按比例分摊。仅指定地区的生鲜与杂货计入核准货值。按超过起点的部分乘补贴率得到理论补贴。批次合计超过预算时所有客户按理论补贴等比例缩减，否则全付。合计为零时实付为零。 按 A 至 E 的批次顺序，在各 Calc 表按同后缀 Raw 表的同行数据行号计算，按 Policy 中的批次编号取参数。行列顺序固定。Summary 每批 B、C、D 列分别汇总该批明细对应列。仅用可重算公式补齐允许区域，除指定取整外保留完整精度，保留原数据、公式和版式，交付 filled.xlsx。可分批写入。
```

</details>

Pi 单次通过 8/8，原生框架通过 4/4。五次运行中，1017 通过 5/5，1214 通过 5/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 通过 | 13 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 通过 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 通过 | 11 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 通过 | 28 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 通过 | 24 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-flash/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 通过 | 15 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 通过 | 28 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | [XLSX](Pi/qwen4-35b-a3b/repeat-1/output.xlsx) | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 通过 | 10 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 通过 | 11 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](claude-code/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 通过 | 12 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](opencode/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 通过 | 11 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | [XLSX](claude-code/qwen4-max/repeat-1/output.xlsx) | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 通过 | 11 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | [XLSX](opencode/qwen4-max/repeat-1/output.xlsx) | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 通过 | 15 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 通过 | 17 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 通过 | 13 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 通过 | 119 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 通过 | 24 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 通过 | 21 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 通过 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 通过 | 23 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
