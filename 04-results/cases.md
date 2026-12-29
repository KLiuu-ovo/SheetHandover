# 报告案例与证据

[实验结果](README.md) · [复核方法](../02-scorers/README.md) · [案例复算](diagnostics/README.md)

下表中每个链接都对应同一行的模型、执行框架和运行次序。补充核验用于解释失分机制，不改变整题分数。实验二中，四次未交卷运行的[草稿诊断](diagnostics/draft-checks.json)记录了复评结果及对应摘要。未交卷文件不在交付包内，不能像已交卷工作簿一样重新打分。

## §5.5.1 年鉴更新 M13

8 份提交件的资料编号均匹配。两个 DeepSeek Flash 版本各有 50 项判定错误，Qwen4 35B A3B 将 142 条静态结论写成了公式。[交接补充复算](diagnostics/handover.csv)

| 题号 | 模型 | 框架 | 次序 | 判定 | 轮次 | 证据 |
| --- | --- | --- | ---: | --- | ---: | --- |
| M13 | deepseek-v4.1-flash-1017 | Pi | 1 | 固定约束不符 | 17 | [底稿](../01-benchmark/maintenance10/books/M13.xlsx) · [轨迹](M13/Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) · [答卷](M13/Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) · [判定](M13/Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| M13 | qwen3.8-max-0902 | Pi | 1 | 通过 | 29 | [底稿](../01-benchmark/maintenance10/books/M13.xlsx) · [轨迹](M13/Pi/qwen3.8-max-0902/repeat-1/trace.json) · [答卷](M13/Pi/qwen3.8-max-0902/repeat-1/output.xlsx) · [判定](M13/Pi/qwen3.8-max-0902/repeat-1/result.json) |
| M13 | qwen3.8-flash | Pi | 1 | 通过 | 21 | [底稿](../01-benchmark/maintenance10/books/M13.xlsx) · [轨迹](M13/Pi/qwen3.8-flash/repeat-1/trace.json) · [答卷](M13/Pi/qwen3.8-flash/repeat-1/output.xlsx) · [判定](M13/Pi/qwen3.8-flash/repeat-1/result.json) |
| M13 | kimi-k3.1-pro | Pi | 1 | 通过 | 10 | [底稿](../01-benchmark/maintenance10/books/M13.xlsx) · [轨迹](M13/Pi/kimi-k3.1-pro/repeat-1/trace.json) · [答卷](M13/Pi/kimi-k3.1-pro/repeat-1/output.xlsx) · [判定](M13/Pi/kimi-k3.1-pro/repeat-1/result.json) |
| M13 | deepseek-v4-pro-0813 | Pi | 1 | 通过 | 23 | [底稿](../01-benchmark/maintenance10/books/M13.xlsx) · [轨迹](M13/Pi/deepseek-v4-pro-0813/repeat-1/trace.json) · [答卷](M13/Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) · [判定](M13/Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| M13 | deepseek-v4.1-flash-1214 | Pi | 1 | 固定约束不符 | 26 | [底稿](../01-benchmark/maintenance10/books/M13.xlsx) · [轨迹](M13/Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) · [答卷](M13/Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) · [判定](M13/Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| M13 | qwen4-max | Pi | 1 | 通过 | 13 | [底稿](../01-benchmark/maintenance10/books/M13.xlsx) · [轨迹](M13/Pi/qwen4-max/repeat-1/trace.json) · [答卷](M13/Pi/qwen4-max/repeat-1/output.xlsx) · [判定](M13/Pi/qwen4-max/repeat-1/result.json) |
| M13 | qwen4-35b-a3b | Pi | 1 | 固定约束不符 | 28 | [底稿](../01-benchmark/maintenance10/books/M13.xlsx) · [轨迹](M13/Pi/qwen4-35b-a3b/repeat-1/trace.json) · [答卷](M13/Pi/qwen4-35b-a3b/repeat-1/output.xlsx) · [判定](M13/Pi/qwen4-35b-a3b/repeat-1/result.json) |

## §5.5.1 维修费审批 SBD08

七份提交件均未通过，一次未交卷。[三种输入下的审批表](diagnostics/SBD08.csv)以百万美元为单位。推荐方案、单案动作和付款上限分别核对。

| 题号 | 模型 | 框架 | 次序 | 判定 | 轮次 | 证据 |
| --- | --- | --- | ---: | --- | ---: | --- |
| SBD08 | deepseek-v4.1-flash-1017 | Pi | 1 | 原始场景不符 | 36 | [底稿](../01-benchmark/v5-r1/books/SBD08.xlsx) · [轨迹](SBD08/Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) · [答卷](SBD08/Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) · [判定](SBD08/Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| SBD08 | qwen3.8-max-0902 | Pi | 1 | 原始场景不符 | 28 | [底稿](../01-benchmark/v5-r1/books/SBD08.xlsx) · [轨迹](SBD08/Pi/qwen3.8-max-0902/repeat-1/trace.json) · [答卷](SBD08/Pi/qwen3.8-max-0902/repeat-1/output.xlsx) · [判定](SBD08/Pi/qwen3.8-max-0902/repeat-1/result.json) |
| SBD08 | qwen3.8-flash | Pi | 1 | 原始场景不符 | 48 | [底稿](../01-benchmark/v5-r1/books/SBD08.xlsx) · [轨迹](SBD08/Pi/qwen3.8-flash/repeat-1/trace.json) · [答卷](SBD08/Pi/qwen3.8-flash/repeat-1/output.xlsx) · [判定](SBD08/Pi/qwen3.8-flash/repeat-1/result.json) |
| SBD08 | kimi-k3.1-pro | Pi | 1 | 原始场景不符 | 25 | [底稿](../01-benchmark/v5-r1/books/SBD08.xlsx) · [轨迹](SBD08/Pi/kimi-k3.1-pro/repeat-1/trace.json) · [答卷](SBD08/Pi/kimi-k3.1-pro/repeat-1/output.xlsx) · [判定](SBD08/Pi/kimi-k3.1-pro/repeat-1/result.json) |
| SBD08 | deepseek-v4-pro-0813 | Pi | 1 | 原始场景不符 | 28 | [底稿](../01-benchmark/v5-r1/books/SBD08.xlsx) · [轨迹](SBD08/Pi/deepseek-v4-pro-0813/repeat-1/trace.json) · [答卷](SBD08/Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) · [判定](SBD08/Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| SBD08 | deepseek-v4.1-flash-1214 | Pi | 1 | 预算耗尽 | 120 | [底稿](../01-benchmark/v5-r1/books/SBD08.xlsx) · [轨迹](SBD08/Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) · — · [判定](SBD08/Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| SBD08 | qwen4-max | Pi | 1 | 原始场景不符 | 27 | [底稿](../01-benchmark/v5-r1/books/SBD08.xlsx) · [轨迹](SBD08/Pi/qwen4-max/repeat-1/trace.json) · [答卷](SBD08/Pi/qwen4-max/repeat-1/output.xlsx) · [判定](SBD08/Pi/qwen4-max/repeat-1/result.json) |
| SBD08 | qwen4-35b-a3b | Pi | 1 | 原始场景不符 | 52 | [底稿](../01-benchmark/v5-r1/books/SBD08.xlsx) · [轨迹](SBD08/Pi/qwen4-35b-a3b/repeat-1/trace.json) · [答卷](SBD08/Pi/qwen4-35b-a3b/repeat-1/output.xlsx) · [判定](SBD08/Pi/qwen4-35b-a3b/repeat-1/result.json) |

## §5.5.2 CPI 来源匹配 SBD02

1017 在 Claude Code 下 F3 取值偏移，在 OpenCode 下 F5 固定引用 O9。图卡月份切换到 10 月后，核定值应为 −0.9。

| 题号 | 模型 | 框架 | 次序 | 判定 | 轮次 | 证据 |
| --- | --- | --- | ---: | --- | ---: | --- |
| SBD02 | deepseek-v4.1-flash-1017 | claude-code | 1 | 原始场景不符 | 9 | [底稿](../01-benchmark/v5-r1/books/SBD02.xlsx) · [轨迹](SBD02/claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) · [答卷](SBD02/claude-code/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) · [判定](SBD02/claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| SBD02 | deepseek-v4.1-flash-1017 | opencode | 1 | 变更场景失效 | 13 | [底稿](../01-benchmark/v5-r1/books/SBD02.xlsx) · [轨迹](SBD02/opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) · [答卷](SBD02/opencode/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) · [判定](SBD02/opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| SBD02 | qwen4-max | claude-code | 1 | 通过 | 11 | [底稿](../01-benchmark/v5-r1/books/SBD02.xlsx) · [轨迹](SBD02/claude-code/qwen4-max/repeat-1/trace.json) · [答卷](SBD02/claude-code/qwen4-max/repeat-1/output.xlsx) · [判定](SBD02/claude-code/qwen4-max/repeat-1/result.json) |
| SBD02 | qwen4-max | opencode | 1 | 预算耗尽 | 20 | [底稿](../01-benchmark/v5-r1/books/SBD02.xlsx) · [轨迹](SBD02/opencode/qwen4-max/repeat-1/trace.json) · — · [判定](SBD02/opencode/qwen4-max/repeat-1/result.json) |

## §5.5.2 应收账款修复 AUD-PIDS-001

检查 Working Capital 页 F8 的收入引用。Qwen4 Max 在 OpenCode 第 14 至 20 轮连续发起相同命令。

| 题号 | 模型 | 框架 | 次序 | 判定 | 轮次 | 证据 |
| --- | --- | --- | ---: | --- | ---: | --- |
| AUD-PIDS-001 | deepseek-v4.1-flash-1017 | claude-code | 1 | 通过 | 5 | [底稿](../01-benchmark/audit10/books/AUD-PIDS-001.xlsx) · [轨迹](AUD-PIDS-001/claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) · [答卷](AUD-PIDS-001/claude-code/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) · [判定](AUD-PIDS-001/claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| AUD-PIDS-001 | deepseek-v4.1-flash-1017 | opencode | 1 | 通过 | 4 | [底稿](../01-benchmark/audit10/books/AUD-PIDS-001.xlsx) · [轨迹](AUD-PIDS-001/opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) · [答卷](AUD-PIDS-001/opencode/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) · [判定](AUD-PIDS-001/opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| AUD-PIDS-001 | qwen4-max | claude-code | 1 | 通过 | 14 | [底稿](../01-benchmark/audit10/books/AUD-PIDS-001.xlsx) · [轨迹](AUD-PIDS-001/claude-code/qwen4-max/repeat-1/trace.json) · [答卷](AUD-PIDS-001/claude-code/qwen4-max/repeat-1/output.xlsx) · [判定](AUD-PIDS-001/claude-code/qwen4-max/repeat-1/result.json) |
| AUD-PIDS-001 | qwen4-max | opencode | 1 | 预算耗尽 | 20 | [底稿](../01-benchmark/audit10/books/AUD-PIDS-001.xlsx) · [轨迹](AUD-PIDS-001/opencode/qwen4-max/repeat-1/trace.json) · — · [判定](AUD-PIDS-001/opencode/qwen4-max/repeat-1/result.json) |

## §5.5.2 分时电价维护 M19

1017 在 Claude Code 第 22 至 44 轮重复发出 23 次相同请求，轨迹含 22 次返回。两份草稿的总览 B2 均为 0，正确值为 146,720 Wh。

| 题号 | 模型 | 框架 | 次序 | 判定 | 轮次 | 证据 |
| --- | --- | --- | ---: | --- | ---: | --- |
| M19 | deepseek-v4.1-flash-1017 | claude-code | 1 | 预算耗尽 | 44 | [底稿](../01-benchmark/maintenance10/books/M19.xlsx) · [轨迹](M19/claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) · — · [判定](M19/claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| M19 | deepseek-v4.1-flash-1017 | opencode | 1 | 通过 | 23 | [底稿](../01-benchmark/maintenance10/books/M19.xlsx) · [轨迹](M19/opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) · [答卷](M19/opencode/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) · [判定](M19/opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| M19 | qwen4-max | claude-code | 1 | 预算耗尽 | 44 | [底稿](../01-benchmark/maintenance10/books/M19.xlsx) · [轨迹](M19/claude-code/qwen4-max/repeat-1/trace.json) · — · [判定](M19/claude-code/qwen4-max/repeat-1/result.json) |
| M19 | qwen4-max | opencode | 1 | 通过 | 17 | [底稿](../01-benchmark/maintenance10/books/M19.xlsx) · [轨迹](M19/opencode/qwen4-max/repeat-1/trace.json) · [答卷](M19/opencode/qwen4-max/repeat-1/output.xlsx) · [判定](M19/opencode/qwen4-max/repeat-1/result.json) |

## §5.5.3 跨境收单 MB4-M02

1017 第 5 次和 1214 第 1 次均把 E、F、G 列写成了期内冲正、期后冲正、差额。规定列序为差额、期内冲正、期后冲正。1017 第 5 次的三张源表均通过保护检查，原始场景中有 15 个输出值不符。

| 题号 | 模型 | 框架 | 次序 | 判定 | 轮次 | 证据 |
| --- | --- | --- | ---: | --- | ---: | --- |
| MB4-M02 | deepseek-v4.1-flash-1017 | Pi | 1 | 通过 | 21 | [底稿](../01-benchmark/mb10-v4/books/MB4-M02.xlsx) · [轨迹](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) · [答卷](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) · [判定](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| MB4-M02 | deepseek-v4.1-flash-1017 | Pi | 2 | 预算耗尽 | 44 | [底稿](../01-benchmark/mb10-v4/books/MB4-M02.xlsx) · [轨迹](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) · — · [判定](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| MB4-M02 | deepseek-v4.1-flash-1017 | Pi | 3 | 固定约束不符 | 20 | [底稿](../01-benchmark/mb10-v4/books/MB4-M02.xlsx) · [轨迹](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) · [答卷](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) · [判定](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| MB4-M02 | deepseek-v4.1-flash-1017 | Pi | 4 | 预算耗尽 | 44 | [底稿](../01-benchmark/mb10-v4/books/MB4-M02.xlsx) · [轨迹](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) · — · [判定](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| MB4-M02 | deepseek-v4.1-flash-1017 | Pi | 5 | 原始场景不符 | 11 | [底稿](../01-benchmark/mb10-v4/books/MB4-M02.xlsx) · [轨迹](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) · [答卷](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) · [判定](MB4-M02/Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| MB4-M02 | deepseek-v4.1-flash-1214 | Pi | 1 | 原始场景不符 | 22 | [底稿](../01-benchmark/mb10-v4/books/MB4-M02.xlsx) · [轨迹](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) · [答卷](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) · [判定](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| MB4-M02 | deepseek-v4.1-flash-1214 | Pi | 2 | 通过 | 43 | [底稿](../01-benchmark/mb10-v4/books/MB4-M02.xlsx) · [轨迹](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) · [答卷](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-2/output.xlsx) · [判定](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| MB4-M02 | deepseek-v4.1-flash-1214 | Pi | 3 | 通过 | 43 | [底稿](../01-benchmark/mb10-v4/books/MB4-M02.xlsx) · [轨迹](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) · [答卷](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-3/output.xlsx) · [判定](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| MB4-M02 | deepseek-v4.1-flash-1214 | Pi | 4 | 通过 | 25 | [底稿](../01-benchmark/mb10-v4/books/MB4-M02.xlsx) · [轨迹](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) · [答卷](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-4/output.xlsx) · [判定](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| MB4-M02 | deepseek-v4.1-flash-1214 | Pi | 5 | 通过 | 21 | [底稿](../01-benchmark/mb10-v4/books/MB4-M02.xlsx) · [轨迹](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) · [答卷](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-5/output.xlsx) · [判定](MB4-M02/Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |

## §5.5.3 复验工时结转 ops-H02

1017 第 2、3、5 次遗漏上一批结余，核对 CalcF!C51 与 Summary!E8。第 1、4 次在 CalcA!C39 多分配了 3 小时。

| 题号 | 模型 | 框架 | 次序 | 判定 | 轮次 | 证据 |
| --- | --- | --- | ---: | --- | ---: | --- |
| ops-H02 | deepseek-v4.1-flash-1017 | Pi | 1 | 原始场景不符 | 19 | [底稿](../01-benchmark/ops10/inputs/H02.xlsx) · [轨迹](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) · [答卷](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) · [判定](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| ops-H02 | deepseek-v4.1-flash-1017 | Pi | 2 | 原始场景不符 | 26 | [底稿](../01-benchmark/ops10/inputs/H02.xlsx) · [轨迹](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) · [答卷](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) · [判定](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| ops-H02 | deepseek-v4.1-flash-1017 | Pi | 3 | 原始场景不符 | 20 | [底稿](../01-benchmark/ops10/inputs/H02.xlsx) · [轨迹](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) · [答卷](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) · [判定](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| ops-H02 | deepseek-v4.1-flash-1017 | Pi | 4 | 原始场景不符 | 17 | [底稿](../01-benchmark/ops10/inputs/H02.xlsx) · [轨迹](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) · [答卷](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) · [判定](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| ops-H02 | deepseek-v4.1-flash-1017 | Pi | 5 | 原始场景不符 | 20 | [底稿](../01-benchmark/ops10/inputs/H02.xlsx) · [轨迹](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) · [答卷](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) · [判定](ops-H02/Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| ops-H02 | deepseek-v4.1-flash-1214 | Pi | 1 | 通过 | 26 | [底稿](../01-benchmark/ops10/inputs/H02.xlsx) · [轨迹](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) · [答卷](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) · [判定](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| ops-H02 | deepseek-v4.1-flash-1214 | Pi | 2 | 通过 | 28 | [底稿](../01-benchmark/ops10/inputs/H02.xlsx) · [轨迹](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) · [答卷](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-2/output.xlsx) · [判定](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| ops-H02 | deepseek-v4.1-flash-1214 | Pi | 3 | 预算耗尽 | 120 | [底稿](../01-benchmark/ops10/inputs/H02.xlsx) · [轨迹](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) · — · [判定](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| ops-H02 | deepseek-v4.1-flash-1214 | Pi | 4 | 通过 | 31 | [底稿](../01-benchmark/ops10/inputs/H02.xlsx) · [轨迹](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) · [答卷](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-4/output.xlsx) · [判定](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| ops-H02 | deepseek-v4.1-flash-1214 | Pi | 5 | 预算耗尽 | 120 | [底稿](../01-benchmark/ops10/inputs/H02.xlsx) · [轨迹](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) · — · [判定](ops-H02/Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |

## §5.5.3 分红审批 SBD10

1017 第 1、4 次的首月上限 M2 分别为 0、24.955，期望值为 31.155。分别检查缓冲额 I2 和分红前现金 L2。1214 五次均耗尽轮次。

| 题号 | 模型 | 框架 | 次序 | 判定 | 轮次 | 证据 |
| --- | --- | --- | ---: | --- | ---: | --- |
| SBD10 | deepseek-v4.1-flash-1017 | Pi | 1 | 固定约束不符 | 28 | [底稿](../01-benchmark/v5-r1/books/SBD10.xlsx) · [轨迹](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) · [答卷](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) · [判定](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| SBD10 | deepseek-v4.1-flash-1017 | Pi | 2 | 原始场景不符 | 23 | [底稿](../01-benchmark/v5-r1/books/SBD10.xlsx) · [轨迹](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) · [答卷](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) · [判定](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| SBD10 | deepseek-v4.1-flash-1017 | Pi | 3 | 原始场景不符 | 32 | [底稿](../01-benchmark/v5-r1/books/SBD10.xlsx) · [轨迹](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) · [答卷](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) · [判定](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| SBD10 | deepseek-v4.1-flash-1017 | Pi | 4 | 原始场景不符 | 40 | [底稿](../01-benchmark/v5-r1/books/SBD10.xlsx) · [轨迹](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) · [答卷](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) · [判定](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| SBD10 | deepseek-v4.1-flash-1017 | Pi | 5 | 原始场景不符 | 28 | [底稿](../01-benchmark/v5-r1/books/SBD10.xlsx) · [轨迹](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) · [答卷](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) · [判定](SBD10/Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| SBD10 | deepseek-v4.1-flash-1214 | Pi | 1 | 预算耗尽 | 120 | [底稿](../01-benchmark/v5-r1/books/SBD10.xlsx) · [轨迹](SBD10/Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) · — · [判定](SBD10/Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| SBD10 | deepseek-v4.1-flash-1214 | Pi | 2 | 预算耗尽 | 120 | [底稿](../01-benchmark/v5-r1/books/SBD10.xlsx) · [轨迹](SBD10/Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) · — · [判定](SBD10/Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| SBD10 | deepseek-v4.1-flash-1214 | Pi | 3 | 预算耗尽 | 120 | [底稿](../01-benchmark/v5-r1/books/SBD10.xlsx) · [轨迹](SBD10/Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) · — · [判定](SBD10/Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| SBD10 | deepseek-v4.1-flash-1214 | Pi | 4 | 预算耗尽 | 120 | [底稿](../01-benchmark/v5-r1/books/SBD10.xlsx) · [轨迹](SBD10/Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) · — · [判定](SBD10/Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| SBD10 | deepseek-v4.1-flash-1214 | Pi | 5 | 预算耗尽 | 120 | [底稿](../01-benchmark/v5-r1/books/SBD10.xlsx) · [轨迹](SBD10/Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) · — · [判定](SBD10/Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |

## 图 1 与 §5.1 报价交接 M16

样品 D05143 应填 D05143A，交接 B5 却填为锁定。[补充计算检查](diagnostics/handover.csv)每组 135 项全部通过。

| 题号 | 模型 | 框架 | 次序 | 判定 | 轮次 | 证据 |
| --- | --- | --- | ---: | --- | ---: | --- |
| M16 | qwen3.8-max-0902 | Pi | 1 | 固定约束不符 | 32 | [底稿](../01-benchmark/maintenance10/books/M16.xlsx) · [轨迹](M16/Pi/qwen3.8-max-0902/repeat-1/trace.json) · [答卷](M16/Pi/qwen3.8-max-0902/repeat-1/output.xlsx) · [判定](M16/Pi/qwen3.8-max-0902/repeat-1/result.json) |

## 图 3 合同付款 SBD07

第一组变更同时调整审批参数 B3 和年度付款 C103。截止日提前后，36 笔审批有 35 笔正确，合同 28009 被错误退回。

| 题号 | 模型 | 框架 | 次序 | 判定 | 轮次 | 证据 |
| --- | --- | --- | ---: | --- | ---: | --- |
| SBD07 | deepseek-v4.1-flash-1017 | Pi | 4 | 变更场景失效 | 27 | [底稿](../01-benchmark/v5-r1/books/SBD07.xlsx) · [轨迹](SBD07/Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) · [答卷](SBD07/Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) · [判定](SBD07/Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |

## §5.4 餐饮整改 SBD04

第一组变更下 765/771 项通过。差异落在整改复核 E2 至 H2 和审批汇总 A2、C2。

| 题号 | 模型 | 框架 | 次序 | 判定 | 轮次 | 证据 |
| --- | --- | --- | ---: | --- | ---: | --- |
| SBD04 | deepseek-v4.1-flash-1017 | Pi | 4 | 变更场景失效 | 18 | [底稿](../01-benchmark/v5-r1/books/SBD04.xlsx) · [轨迹](SBD04/Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) · [答卷](SBD04/Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) · [判定](SBD04/Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |

## §5.4 现金扫掠 AUD-PIDS-010

前四次提交的 Debt Schedule!D9 引用一月下限 C7，第五次引用二月下限 D7。

| 题号 | 模型 | 框架 | 次序 | 判定 | 轮次 | 证据 |
| --- | --- | --- | ---: | --- | ---: | --- |
| AUD-PIDS-010 | deepseek-v4.1-flash-1017 | Pi | 1 | 变更场景失效 | 11 | [底稿](../01-benchmark/audit10/books/AUD-PIDS-010.xlsx) · [轨迹](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) · [答卷](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) · [判定](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| AUD-PIDS-010 | deepseek-v4.1-flash-1017 | Pi | 2 | 变更场景失效 | 11 | [底稿](../01-benchmark/audit10/books/AUD-PIDS-010.xlsx) · [轨迹](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) · [答卷](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) · [判定](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| AUD-PIDS-010 | deepseek-v4.1-flash-1017 | Pi | 3 | 变更场景失效 | 12 | [底稿](../01-benchmark/audit10/books/AUD-PIDS-010.xlsx) · [轨迹](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) · [答卷](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) · [判定](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| AUD-PIDS-010 | deepseek-v4.1-flash-1017 | Pi | 4 | 变更场景失效 | 9 | [底稿](../01-benchmark/audit10/books/AUD-PIDS-010.xlsx) · [轨迹](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) · [答卷](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) · [判定](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| AUD-PIDS-010 | deepseek-v4.1-flash-1017 | Pi | 5 | 通过 | 9 | [底稿](../01-benchmark/audit10/books/AUD-PIDS-010.xlsx) · [轨迹](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) · [答卷](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) · [判定](AUD-PIDS-010/Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |

## 题库检验与局限性

- [M11 常量公式反例](diagnostics/M11.json)将季报 B5 固定为 619.5，三组输入的通过项数依次为 100、99、99。
- [SBD09 来源冲突检查](diagnostics/SBD09.csv)固定公告 E110，仅提高抵押券成交 C99。按明细计算的动作与两份提交件在每日审批 E80 的动作不同。该情形用于说明来源优先级存在歧义。
