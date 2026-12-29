# 1-10　MB4-H10　申赎与报酬

[全部题号](../README.md) · [上一题](../MB4-H09/README.md) · [下一题](../ops-E01/README.md) · [初始工作簿](../../01-benchmark/mb10-v4/books/MB4-H10.xlsx) · [题单](../../01-benchmark/mb10-v4/tasks.jsonl)

建模 · 困难 · 4 张输入表 · 16 个验收场景

<details><summary>展开题面</summary>

```text
按 Marks 原行序每个结算单一行。结算单按期排列，每期固定依次为 F-A、F-B、F-C，各产品独立核算。金额单位万元，份额单位万份，每份价格单位元。Funds 提供每只产品首期计费份额、首期期初每份高水位和全程适用的业绩报酬率。各期用计费前资产总额除以计费份额得到每份费前净值。仅超出期初每份高水位的部分按本产品费率乘全体计费份额收取业绩报酬，从资产扣除后算每份费后净值。期末每份高水位取期初水位与费后净值中较大者，沿用至下期。报酬率按表中实际百分比取值。按结算单号独立归集 Subscriptions 的申购款和 Redemptions 的赎回份额。某类流水缺失即该类当期为零。报酬计提后才办理申赎。申购金额按本期费后净值折成新增份额，赎回按表中份额直接扣减，按同一费后净值支付赎回款。申赎不改变每份净值或高水位。输出申赎后期末份额与资产，期末份额作为该产品下期计费份额。各期费前总资产已包含以往申赎的影响，不重复增减，也不含本期申赎。累计报酬从首期起按产品单独累计，无其他费用或分红。

数据字典（第 4 行为表头，百分比按实际小数存放）
Funds 第 5 至 7 行，B 列为产品，C 列为首期计费（万份），D 列为初始水位（元/份），E 列为报酬率（%）。
Marks 第 5 至 22 行，B 列为结算单号，C 列为产品，D 列为费前资产（万元）。
Subscriptions 第 5 至 211 行，B 列为申购流水号，C 列为结算单号，D 列为申购款（万元）。
Redemptions 第 5 至 175 行，B 列为赎回流水号，C 列为结算单号，D 列为赎回量（万份）。

在原簿中新建 Model 作为报表，原工作表名称、原数据及其位置保持不变，原表中不得增加内容。交付 output.xlsx。Model!B4:M22 为对接区，从 B4 向右依次使用表头“结算单号”“计费（万份）”“期初水位（元/份）”“费前净值（元/份）”“报酬（万元）”“费后净值（元/份）”“期末水位（元/份）”“新增（万份）”“赎回（万份）”“期末份额（万份）”“期末资产（万元）”“累计报酬（万元）”。从 B5 开始按以上口径输出 18 行，最后一行是第 22 行。首列为行标识，除固定合计文字外须随源表顺序和标识联动。其余各列均须使用能随源表更新的工作簿公式，保留完整精度。可自行设计其他计算区或新增辅助工作表。用 LibreOffice 复算，不使用宏、外部链接或联网函数。复核时保持原表结构及有效业务条件，可调整明细、顺序与参数。按题定顺序核对标识，数值允许绝对误差 0.00001 或相对误差 1e-8。
```

</details>

Pi 单次通过 5/8，原生框架通过 1/4。五次运行中，1017 通过 0/5，1214 通过 0/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 原始场景不符 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 原始场景不符 | 26 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 通过 | 14 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 通过 | 20 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 通过 | 28 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-flash/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 通过 | 25 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 预算耗尽 | 120 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | — | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 通过 | 14 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 原始场景不符 | 12 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](claude-code/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 预算耗尽 | 120 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 通过 | 13 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | [XLSX](claude-code/qwen4-max/repeat-1/output.xlsx) | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 预算耗尽 | 120 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | — | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 固定约束不符 | 37 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 原始场景不符 | 32 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 原始场景不符 | 25 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
