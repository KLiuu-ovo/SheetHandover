# 3-08　AUD-PIDS-008　流量、存量和平均余额口径

[全部题号](../README.md) · [上一题](../AUD-PIDS-007/README.md) · [下一题](../AUD-PIDS-009/README.md) · [初始工作簿](../../01-benchmark/audit10/books/AUD-PIDS-008.xlsx) · [题单](../../01-benchmark/audit10/tasks.jsonl)

审计 · 困难 · 4 张输入表 · 3 个验收场景

<details><summary>展开题面</summary>

```text
你正在审计一份已经填满的财务模型。FY2028E 年度报表的流量、期末存量和信用指标公式存在异常，部分当前数值可能因抵销或巧合仍看似合理：坏账费用应汇总全年，应收、存货、应付和递延收入应取年末余额，而周转指标应使用季度平均应收。请区分三类口径并追溯其独立根因。

请沿工作表之间的公式依赖查找根因，并只修复导致异常的根因公式。要求：
1. 不得用硬编码数字替代公式。
2. 不得修改业务假设、历史数值或正确的原始数据。
3. 不得通过改写下游合计、现金余额或检查行来掩盖源头错误。
4. 保持工作表名称、顺序、布局、格式和非相关公式不变。
5. 完成后提交原工作簿的修改副本。
```

</details>

Pi 单次通过 8/8，原生框架通过 3/4。五次运行中，1017 通过 4/5，1214 通过 5/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 通过 | 10 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 通过 | 21 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 通过 | 12 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 通过 | 21 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 通过 | 21 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-flash/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 通过 | 11 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 通过 | 14 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | [XLSX](Pi/qwen4-35b-a3b/repeat-1/output.xlsx) | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 通过 | 8 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 通过 | 6 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](claude-code/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 原始场景不符 | 7 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](opencode/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 通过 | 9 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | [XLSX](claude-code/qwen4-max/repeat-1/output.xlsx) | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 通过 | 7 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | [XLSX](opencode/qwen4-max/repeat-1/output.xlsx) | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 通过 | 11 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 通过 | 12 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 固定约束不符 | 19 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 通过 | 12 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 通过 | 23 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 通过 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 通过 | 23 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 通过 | 24 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
