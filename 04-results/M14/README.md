# 4-04　M14　航班月结

[全部题号](../README.md) · [上一题](../M13/README.md) · [下一题](../M15/README.md) · [初始工作簿](../../01-benchmark/maintenance10/books/M14.xlsx) · [题单](../../01-benchmark/maintenance10/tasks.jsonl)

维护 · 困难 · 17 张输入表 · 3 个验收场景

<details><summary>展开题面</summary>

```text
纽约航班月结与多份合约核对。本次新增材料在工作簿末尾的「增量」页，按题目指定的对象匹配，保留该页原样。

完成一月「航段」的待结批次。只能改 I 列为“待结”的 J:L，禁止重算封账行。按流水从「增量」页中取审核“通过”的最高版次，J 写结论，K 写到达差分（单位分钟，提前为负，撤销写数值 0）。即使免计也要写入真实结论和分钟数。

L 用公式算结算额。先看「豁免」，标“免计”一律为 0，“解除”或不在表中则按合约。承运人有同名「合约XX」页就使用该页，否则用「合约其他」。以承运人和到达机场共同定位条款。撤销直接取撤销额，落地按超出起算分的分钟数乘每分额，最低 0，最高为上限。各合约的数字、J 和 K 后续可能修订，豁免名单和承运航线固定。

「结算」B2:C4 用公式按出发机场算全月结算额和本批待结额。交接按流水写最终通过的编号，意见按“免计”优先，其余照抄“落地”或“撤销”。

**交付约定**　在原工作簿的副本上完成修改，保留全部原表和「增量」页，提交 output.xlsx。按「交接」A 列对象匹配，把「增量」中的中选记录编号（首列）和规定的处理意见作为静态文本填入 B、C 数据列。除明确要求公式的列外，补录的值均写为常量，数量和金额用数值。增量行序不表示优先级。

只改题目列明的单元格和交接 B、C 数据列，保留其余内容、表名、顺序、行列位置。计算列和汇总须为可重算的 Excel 公式，引用实际输入格，使用英文函数名、半角逗号、A1 地址和有界范围。可以用四则运算、比较、ROUND、SUM、SUMIF、SUMIFS、SUMPRODUCT、COUNT、COUNTIF、AVERAGE、IF、AND、OR、MIN、MAX、ABS、INDEX、MATCH、VLOOKUP、INT、MOD。禁止宏和外部链接。无需写公式缓存。后续只改工作簿中的输入值，行序与分组固定，交接保留本次决定。

公开可写范围只限定外边界，其中仍须按题面逐行区分允许更改与必须保留的记录。
```

</details>

Pi 单次通过 5/8，原生框架通过 2/4。五次运行中，1017 通过 0/5，1214 通过 1/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 原始场景不符 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 通过 | 34 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 通过 | 38 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 通过 | 87 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 固定约束不符 | 31 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-flash/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 通过 | 17 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 未提交 | 80 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | — | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 通过 | 11 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 预算耗尽 | 120 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 预算耗尽 | 104 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 通过 | 36 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | [XLSX](claude-code/qwen4-max/repeat-1/output.xlsx) | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 通过 | 26 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | [XLSX](opencode/qwen4-max/repeat-1/output.xlsx) | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 固定约束不符 | 22 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 预算耗尽 | 47 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 固定约束不符 | 29 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 固定约束不符 | 27 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 预算耗尽 | 10 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 预算耗尽 | 15 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
