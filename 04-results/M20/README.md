# 4-10　M20　仓库复核

[全部题号](../README.md) · [上一题](../M19/README.md) · [下一题](../SBD01/README.md) · [初始工作簿](../../01-benchmark/maintenance10/books/M20.xlsx) · [题单](../../01-benchmark/maintenance10/tasks.jsonl)

维护 · 中等 · 18 张输入表 · 3 个验收场景

<details><summary>展开题面</summary>

```text
十二仓分批复核与两个奖池的尾差分配。本次新增材料在工作簿末尾的「增量」页，按题目指定的对象匹配，保留该页原样。

按仓在「增量」页里选审批“通过”的最高版本，将质量线、酒精线和倍率写进「细则」B2:D13。交接按仓写中选编号，版本 2 写“新版”，版本 1 写“沿用首版”。「预算」的两个奖池单位都是整数分，红白不能互借。

更新「分配」E2:J97，全部使用公式。按仓名及批号找到该仓明细里的所有样本。E、F 分别计算该批质量分和酒精度的算术平均，各 ROUND 到 3 位小数后再判定。替换 G 列旧规则，两项平均值均达到仓库各自门槛时，权重为样本数乘该仓倍率，否则为 0。

H 为该颜色奖池乘该批权重除以该颜色总权重后的向下取整值。I 为尾差，仅按分配表行序最后一个正权重批次取得该颜色奖池减该颜色所有 H 之和，其他批次 I 为 0。J 为 H 加 I。某色总权重为 0 时该色所有 H、I、J 均为 0，余额全部保留。

「总览」B2:D3 按颜色用公式分别计算总权重、实得分合计及奖池减实得分合计。后续仓库门槛、倍率、样本读数和预算变化时，合格名单、尾差归属和汇总都应联动。

**交付约定**　在原工作簿的副本上完成修改，保留全部原表和「增量」页，提交 output.xlsx。按「交接」A 列对象匹配，把「增量」中的中选记录编号（首列）和规定的处理意见作为静态文本填入 B、C 数据列。除明确要求公式的列外，补录的值均写为常量，数量和金额用数值。增量行序不表示优先级。

只改题目列明的单元格和交接 B、C 数据列，保留其余内容、表名、顺序、行列位置。计算列和汇总须为可重算的 Excel 公式，引用实际输入格，使用英文函数名、半角逗号、A1 地址和有界范围。可以用四则运算、比较、ROUND、SUM、SUMIF、SUMIFS、SUMPRODUCT、COUNT、COUNTIF、AVERAGE、IF、AND、OR、MIN、MAX、ABS、INDEX、MATCH、VLOOKUP、INT、MOD。禁止宏和外部链接。无需写公式缓存。后续只改工作簿中的输入值，行序与分组固定，交接保留本次决定。
```

</details>

Pi 单次通过 5/8，原生框架通过 3/4。五次运行中，1017 通过 4/5，1214 通过 3/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 预算耗尽 | 44 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 原始场景不符 | 43 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 通过 | 21 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 通过 | 28 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 预算耗尽 | 44 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | — | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 通过 | 14 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 通过 | 24 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | [XLSX](Pi/qwen4-35b-a3b/repeat-1/output.xlsx) | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 通过 | 21 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 通过 | 14 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](claude-code/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 原始场景不符 | 19 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](opencode/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 通过 | 42 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | [XLSX](claude-code/qwen4-max/repeat-1/output.xlsx) | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 通过 | 26 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | [XLSX](opencode/qwen4-max/repeat-1/output.xlsx) | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 通过 | 19 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 通过 | 24 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 通过 | 22 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 通过 | 25 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 通过 | 30 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 通过 | 34 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 变更场景失效 | 33 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 通过 | 27 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
