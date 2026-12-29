# 5-08　SBD08　道路项目付款

[全部题号](../README.md) · [上一题](../SBD07/README.md) · [下一题](../SBD09/README.md) · [初始工作簿](../../01-benchmark/v5-r1/books/SBD08.xlsx) · [题单](../../01-benchmark/v5-r1/tasks.jsonl) · [审批条款.md](../../01-benchmark/v5-r1/books/SBD08-approval-terms.md)

决策 · 困难 · 14 张输入表 · 3 个验收场景

<details><summary>展开题面</summary>

```text
你在道路特许经营项目资金委员会复核一笔额外维护工程付款。保留原有运营底稿，追加付款只影响 FY2026–FY2039 的对照测算。依据原簿的年度现金流和偿债覆盖资料，分别取年末现金、用于支付定期贷款的现金、利息和本金支付。用现金口径覆盖率而非会计利润口径。核对现金流和偿债表的债务服务是否衔接。已经计入底稿的维护、储备金及本金利息不能重复扣减。年度没有债务服务时照常核对现金底线，偿债覆盖率留空。

按「审批条款.md」比较 A、B 排期。两案各自要通过基准和延收压力两条年度路径。对 FY2032 执行获批的单年现金偿债门槛，其余有偿债年度执行常规门槛。每案最高允许支出同时受每年的累计现金余额与当年偿债覆盖约束，沿用该案付款比例，且不能改变原底稿的融资假设。按题设优先级推荐方案。

在「审批输入」A1:B6 记录参数名及值，B2 至 B6 依次为工程总支付、最低可用现金、常规现金偿债门槛、FY2032 门槛和延收金额。在 A8:C11 记录方案、财年、付款比例，依次录入 A FY2032、B FY2030、B FY2033 三行。

新增「底稿核对」A1:I1 为财年、原年末现金、现金偿债资金、会计偿债资金、利息、本金、债务服务、现金流债务服务、服务差额，第 2 至 15 行为 FY2026–FY2039。新增「逐年放行」A1:M1 为情景、方案、财年、当年付款、累计付款、期末现金、当年偿债资金、债务服务、现金覆盖率、该年现金底线、该年覆盖底线、现金余量、该年结论。按基准 A、基准 B、压力 A、压力 B 分组，第 2 至 57 行每组内为 FY2026–FY2039。该年结论用 release 或 hold。现金覆盖率及对应覆盖底线在无债务服务年留空。

新增「方案审批」A1:F1 为方案、基准最低年末现金、压力最低年末现金、压力最低现金覆盖率、最高可放行支出、动作，第 2 至 3 行为 A、B。A5:B5 为推荐和 A、B 或 hold。金额为百万美元，结果关联原始底稿和可变审批输入。保留原表，交付 output.xlsx。
```

</details>

Pi 单次通过 0/8，原生框架通过 0/4。五次运行中，1017 通过 0/5，1214 通过 0/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 原始场景不符 | 36 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 原始场景不符 | 28 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 原始场景不符 | 28 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 原始场景不符 | 48 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-flash/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 原始场景不符 | 27 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 原始场景不符 | 52 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | [XLSX](Pi/qwen4-35b-a3b/repeat-1/output.xlsx) | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 原始场景不符 | 25 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 预算耗尽 | 120 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 预算耗尽 | 120 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 原始场景不符 | 32 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | [XLSX](claude-code/qwen4-max/repeat-1/output.xlsx) | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 预算耗尽 | 120 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | — | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 原始场景不符 | 23 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 环境故障 | 35 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 环境故障 | 46 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 原始场景不符 | 28 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 原始场景不符 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 原始场景不符 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 原始场景不符 | 34 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
