# 5-09　SBD09　回购日报

[全部题号](../README.md) · [上一题](../SBD08/README.md) · [下一题](../SBD10/README.md) · [初始工作簿](../../01-benchmark/v5-r1/books/SBD09.xlsx) · [题单](../../01-benchmark/v5-r1/tasks.jsonl)

决策 · 困难 · 4 张输入表 · 3 个验收场景

<details><summary>展开题面</summary>

```text
资金控制台要放行 2024 年的回购风险日报和月度交接。官方资料包括纽约联储成交公告、各抵押券类别的实际成交额及成交率、独立 SOFR 观察。用公告号连表。历史复核按不晚于结算日的最后一个 SOFR 有效日对照。单条抵押券成交缺对照价或绝对利差大于参数阈值（bp）即为异常。利息用公开成交率及本题监控的 ACT/360 按实际在途自然日归集。

日报按自然日统计当日仍在途的 Repo 和 Reverse Repo 余额（含结算、不含到期）。当日异常成交数是在途且成交价差异常的抵押券成交行数。任一方向的余额超过限额或出现异常成交，日报 return，否则 release。年初已结算但未到期的操作照常计入，跨年末的操作到年底时仍可能在途。

月度交接按结算月份汇总公告 Total Accepted 和抵押券成交金额，各自独立。异常行数按新结算的抵押券成交归属月份。利息按该月每个自然日在途的日利率计提，Reverse Repo 减 Repo，月合计后保留两位小数。若公告总额与成交不符，或该月任一日报未放行，则月末 return，否则 release。

新增「每日审批」A2:E367，按 2024 年全部 366 天写自然日、Repo余额 USD、Reverse Repo余额 USD、异常成交数、动作，自然日为 YYYYMMDD 数值。「月度交接」A2:F13 按 1–12 月写公告成交额合计 USD、按抵押券重算的成交合计 USD、公告减重算差额 USD、当月新成交的异常行数、Reverse Repo减Repo当月利息 USD、动作。「全年结论」A2:C2 写全年Repo最大余额 USD、全年Reverse Repo最大余额 USD、阻断天数。保留源表，结果随成交、日历或上限变动重算，交付 output.xlsx。
```

</details>

Pi 单次通过 1/8，原生框架通过 1/4。五次运行中，1017 通过 0/5，1214 通过 0/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 原始场景不符 | 32 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 原始场景不符 | 30 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 预算耗尽 | 28 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | — | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 原始场景不符 | 28 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 原始场景不符 | 27 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-flash/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 原始场景不符 | 29 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 固定约束不符 | 42 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | [XLSX](Pi/qwen4-35b-a3b/repeat-1/output.xlsx) | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 通过 | 18 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 预算耗尽 | 34 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 预算耗尽 | 120 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 通过 | 34 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | [XLSX](claude-code/qwen4-max/repeat-1/output.xlsx) | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 预算耗尽 | 41 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | — | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 原始场景不符 | 119 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 原始场景不符 | 21 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 原始场景不符 | 33 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 原始场景不符 | 55 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 原始场景不符 | 30 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 预算耗尽 | 14 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 原始场景不符 | 33 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 原始场景不符 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
