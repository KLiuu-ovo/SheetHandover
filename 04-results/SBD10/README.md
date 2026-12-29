# 5-10　SBD10　地产分红

[全部题号](../README.md) · [上一题](../SBD09/README.md) · [初始工作簿](../../01-benchmark/v5-r1/books/SBD10.xlsx) · [题单](../../01-benchmark/v5-r1/tasks.jsonl) · [审批条款.csv](../../01-benchmark/v5-r1/books/SBD10-dividend-terms.csv)

决策 · 困难 · 8 张输入表 · 3 个验收场景

<details><summary>展开题面</summary>

```text
地产项目财务委员会对原模型的分红申请进行独立放行。原簿月度现金流页为已批准底稿的源值快照。用原簿月度现金流的实际活动区间 2025 年 12 月至 2028 年 12 月，不改原模型。经营支付由购地、审批、硬成本、软成本和土地收益分配的月度现金额合计。用当月实际现金收入（房款、其他收入、停车位）、融资入账及带符号还款滚动现金，另与原月度融资后净现金行对勾。原模型已有股东注资、分配或终期返还不作为本试算的现金流。原计划当月两类股东分配之和为正，才产生本轮独立的固定额申请，否则无申请。

用两个路径逐月分别滚动现金。正常路径按原定收款。延后路径每月仅把参数比例的房款收入移到下月，停车位及其他收入、各类支出和融资保持原进度。期初现金同取条款。缓冲由固定现金底线加之后指定月份内全部经营支付及合同还款现金额构成，不用未来收款抵销缓冲。放行上限等于分红前余额减缓冲，最低为零。当月有申请且上限覆盖申请全额则 release 并扣除申请；否则 hold 且当月不补发、不顺延。无申请的月份动作 none。各路径各自扣除支付并滚动余额。最后一个月之后没有本期覆盖内的已承诺支出。

「审批输入」A1:B6 录入条款参数，B2–B6 按文件顺序。新增「分红月度审批」A2:V38 按月写月份 YYYYMMDD、运营支出合计、原定现金收款、融资入账、还款（带符号）、重建融资后净现金、与底稿差额、原计划两类分红合计、覆盖缓冲、本月申请额、原进度总收款、原进度分红前现金、原进度最大可放行、原进度已批准分红、原进度分红后余额、原进度动作、收款延后总收款、收款延后分红前现金、收款延后最大可放行、收款延后已批准分红、收款延后分红后余额、收款延后动作。「季度交接」A2:G14 按日历季度汇总（2025 年第四季度只有 12 月），写月末标签、原进度放行合计、延后放行合计、原进度最低月末余额、延后最低月末余额、原进度期末余额、延后期末余额。金额沿用底稿百万单位；月份以源月日期 YYYYMMDD 数字表示。要求结果按输入联动，保留原表，交付 output.xlsx。
```

</details>

Pi 单次通过 2/8，原生框架通过 0/4。五次运行中，1017 通过 0/5，1214 通过 0/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 固定约束不符 | 28 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 预算耗尽 | 48 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | — | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 通过 | 28 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 固定约束不符 | 50 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-flash/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 原始场景不符 | 65 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 原始场景不符 | 44 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | [XLSX](Pi/qwen4-35b-a3b/repeat-1/output.xlsx) | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 通过 | 19 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 预算耗尽 | 120 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 预算耗尽 | 120 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 预算耗尽 | 90 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | — | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 预算耗尽 | 120 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | — | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 原始场景不符 | 23 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 原始场景不符 | 32 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 原始场景不符 | 40 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 原始场景不符 | 28 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
