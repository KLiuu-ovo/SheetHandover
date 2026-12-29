# 4-06　M16　采购报价交接

[全部题号](../README.md) · [上一题](../M15/README.md) · [下一题](../M17/README.md) · [初始工作簿](../../01-benchmark/maintenance10/books/M16.xlsx) · [题单](../../01-benchmark/maintenance10/tasks.jsonl)

维护 · 中等 · 9 张输入表 · 3 个验收场景

<details><summary>展开题面</summary>

```text
五张切工报价表的改价与锁单。本次新增材料在工作簿末尾的「增量」页，按题目指定的对象匹配，保留该页原样。

按样品号在五张切工表查找报价。每个样品先从“通过”的记录里取最高版次。G 为“已锁”时只做交接，不能改动价格或净额。仅对“可改”且有新报价的样品，把所选单价写到 H，替换 I 的旧公式。

I 必须引用「折让」对应切工的条款。单价达到门槛取大额折扣，否则取普通折扣。净额为单价 ×（1 − 折扣），逐行 ROUND 到 2 位小数。「总览」B2:D6 按切工用公式计算该表全部样品的单价合计、净额合计以及两者之差（差额 ROUND 到 2 位小数）。已锁行也参与汇总。

交接写最终通过的报价编号。对已锁样品填“锁定”，其余填“改价”。

**交付约定**　在原工作簿的副本上完成修改，保留全部原表和「增量」页，提交 output.xlsx。按「交接」A 列对象匹配，把「增量」中的中选记录编号（首列）和规定的处理意见作为静态文本填入 B、C 数据列。除明确要求公式的列外，补录的值均写为常量，数量和金额用数值。增量行序不表示优先级。

只改题目列明的单元格和交接 B、C 数据列，保留其余内容、表名、顺序、行列位置。计算列和汇总须为可重算的 Excel 公式，引用实际输入格，使用英文函数名、半角逗号、A1 地址和有界范围。可以用四则运算、比较、ROUND、SUM、SUMIF、SUMIFS、SUMPRODUCT、COUNT、COUNTIF、AVERAGE、IF、AND、OR、MIN、MAX、ABS、INDEX、MATCH、VLOOKUP、INT、MOD。禁止宏和外部链接。无需写公式缓存。后续只改工作簿中的输入值，行序与分组固定，交接保留本次决定。

公开可写范围只限定外边界，其中仍须按题面逐行区分允许更改与必须保留的记录。
```

</details>

Pi 单次通过 5/8，原生框架通过 2/4。五次运行中，1017 通过 1/5，1214 通过 2/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 预算耗尽 | 44 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 通过 | 42 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 通过 | 32 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 固定约束不符 | 32 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 通过 | 24 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-flash/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 通过 | 12 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 预算耗尽 | 44 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | — | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 通过 | 13 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 变更场景失效 | 27 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](claude-code/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 预算耗尽 | 44 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 通过 | 15 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | [XLSX](claude-code/qwen4-max/repeat-1/output.xlsx) | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 通过 | 18 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | [XLSX](opencode/qwen4-max/repeat-1/output.xlsx) | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 预算耗尽 | 44 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 变更场景失效 | 25 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 预算耗尽 | 44 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 通过 | 37 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 预算耗尽 | 44 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 通过 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 预算耗尽 | 44 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 预算耗尽 | 27 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
