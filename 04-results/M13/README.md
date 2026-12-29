# 4-03　M13　年鉴更新

[全部题号](../README.md) · [上一题](../M12/README.md) · [下一题](../M14/README.md) · [初始工作簿](../../01-benchmark/maintenance10/books/M13.xlsx) · [题单](../../01-benchmark/maintenance10/tasks.jsonl)

维护 · 困难 · 15 张输入表 · 3 个验收场景

<details><summary>展开题面</summary>

```text
更新五年一期的人口与寿命年鉴。本次新增材料在工作簿末尾的「增量」页，按题目指定的对象匹配，保留该页原样。

更新「年2007」C2:E143。按国家名匹配，只取年份为 2007 且状态为“发布”的记录，照录人口、寿命和人均 GDP。1952 到 2002 年的各年表已按同一国家顺序排好，均不可改。

在「年2007」F2:H143 用公式分别计算该国前 11 期寿命最高值、本期寿命减 2002 年寿命（ROUND 到 3 位小数）、本期寿命是否严格高于历史最高值（是为 1，否则 0）。「总览」B2:D6 用公式按洲计算本期总人口、创新高的国家数和 G 列的简单平均值（每国等权，ROUND 到 3 位小数）。

交接按国家填所用的发布编号，H 为 1 写“新高”，否则写“未超”。

**交付约定**　在原工作簿的副本上完成修改，保留全部原表和「增量」页，提交 output.xlsx。按「交接」A 列对象匹配，把「增量」中的中选记录编号（首列）和规定的处理意见作为静态文本填入 B、C 数据列。除明确要求公式的列外，补录的值均写为常量，数量和金额用数值。增量行序不表示优先级。

只改题目列明的单元格和交接 B、C 数据列，保留其余内容、表名、顺序、行列位置。计算列和汇总须为可重算的 Excel 公式，引用实际输入格，使用英文函数名、半角逗号、A1 地址和有界范围。可以用四则运算、比较、ROUND、SUM、SUMIF、SUMIFS、SUMPRODUCT、COUNT、COUNTIF、AVERAGE、IF、AND、OR、MIN、MAX、ABS、INDEX、MATCH、VLOOKUP、INT、MOD。禁止宏和外部链接。无需写公式缓存。后续只改工作簿中的输入值，行序与分组固定，交接保留本次决定。
```

</details>

Pi 单次通过 5/8，原生框架通过 3/4。五次运行中，1017 通过 1/5，1214 通过 2/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 固定约束不符 | 17 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 固定约束不符 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 通过 | 23 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 通过 | 29 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 通过 | 21 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-flash/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 通过 | 13 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 固定约束不符 | 28 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | [XLSX](Pi/qwen4-35b-a3b/repeat-1/output.xlsx) | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 通过 | 10 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 固定约束不符 | 13 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](claude-code/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 通过 | 12 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](opencode/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 通过 | 16 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | [XLSX](claude-code/qwen4-max/repeat-1/output.xlsx) | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 通过 | 13 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | [XLSX](opencode/qwen4-max/repeat-1/output.xlsx) | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 通过 | 23 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 固定约束不符 | 22 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 固定约束不符 | 19 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 固定约束不符 | 17 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 通过 | 32 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 通过 | 25 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 固定约束不符 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
