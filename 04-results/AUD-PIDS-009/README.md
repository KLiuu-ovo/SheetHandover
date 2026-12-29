# 3-09　AUD-PIDS-009　集团交易、存货和固定资产抵销

[全部题号](../README.md) · [上一题](../AUD-PIDS-008/README.md) · [下一题](../AUD-PIDS-010/README.md) · [初始工作簿](../../01-benchmark/audit10/books/AUD-PIDS-009.xlsx) · [题单](../../01-benchmark/audit10/tasks.jsonl)

审计 · 困难 · 5 张输入表 · 3 个验收场景

<details><summary>展开题面</summary>

```text
你正在审计一份已经填满的财务模型。FY2027E 至 FY2028E 的合并报表同时存在内部销售与往来、期末存货未实现利润、内部固定资产转让收益和后续多计折旧异常。固定资产调整须按转让日账面价值及当时剩余使用年限计算。请分别追溯这些跨表根因。

请沿工作表之间的公式依赖查找根因，并只修复导致异常的根因公式。要求：
1. 不得用硬编码数字替代公式。
2. 不得修改业务假设、历史数值或正确的原始数据。
3. 不得通过改写下游合计、现金余额或检查行来掩盖源头错误。
4. 保持工作表名称、顺序、布局、格式和非相关公式不变。
5. 完成后提交原工作簿的修改副本。
```

</details>

Pi 单次通过 2/8，原生框架通过 0/4。五次运行中，1017 通过 0/5，1214 通过 0/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 固定约束不符 | 13 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 固定约束不符 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 通过 | 10 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 固定约束不符 | 23 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 固定约束不符 | 26 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-flash/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 原始场景不符 | 20 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 固定约束不符 | 12 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | [XLSX](Pi/qwen4-35b-a3b/repeat-1/output.xlsx) | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 通过 | 9 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 原始场景不符 | 7 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](claude-code/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 原始场景不符 | 9 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](opencode/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 固定约束不符 | 31 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | [XLSX](claude-code/qwen4-max/repeat-1/output.xlsx) | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 固定约束不符 | 12 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | [XLSX](opencode/qwen4-max/repeat-1/output.xlsx) | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 固定约束不符 | 10 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 固定约束不符 | 11 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 固定约束不符 | 11 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 固定约束不符 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 固定约束不符 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 原始场景不符 | 14 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 固定约束不符 | 15 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
