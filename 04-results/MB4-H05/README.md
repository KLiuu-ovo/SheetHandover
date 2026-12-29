# 1-07　MB4-H05　保本报价

[全部题号](../README.md) · [上一题](../MB4-M07/README.md) · [下一题](../MB4-H07/README.md) · [初始工作簿](../../01-benchmark/mb10-v4/books/MB4-H05.xlsx) · [题单](../../01-benchmark/mb10-v4/tasks.jsonl)

建模 · 困难 · 4 张输入表 · 16 个验收场景

<details><summary>展开题面</summary>

```text
工厂要为每张询价单建立保本报价。按 Orders 行序每单一行。每单为独立报价情景，工时额度不与其他单共享。Lots 是客户分收货点提交的原始要货批次。Revisions 为截止报价时已确认的变更单，正数追加、负数取消。按询价单号将原始件数与所有变更的带符号件数相加，得到该单最终要交付的合格件数。两个台账按单号各自归集，不能按行配对。Capacity 每单一行，按单号关联，表中排列不代表优先级。次品率和抽佣率均按表中实际百分比取值。按次品率倒推预计投产件数，允许小数。次品无残值。每个投产件均耗用表列工时和基础变动成本。工时先用闲置部分，闲置只免额外代价。剩余需求可以连续分配给加班、挤占甲和挤占乙，三种来源各有工时上限。额外成本分别为加班溢价、放弃的甲贡献和放弃的乙贡献，均为每小时单价。选择满足工时需求且额外成本最低的分配。仅当单位代价相同时，依次优先加班、甲、乙。工时总量一定足够。列出各来源实际用量。增量总成本为全部投产的基础变动成本、额外工时代价及每单一次制版费之和，不含佣金。仅合格件收款，渠道按含佣销售额抽佣。令扣佣后收入恰好覆盖增量总成本，求每个合格件的含佣保本单价。

数据字典（第 4 行为表头，百分比按实际小数存放）
Orders 第 5 至 16 行，B 列为询价单号，C 列为次品率（%），D 列为工时（小时/投产件），E 列为基础成本（元/投产件），F 列为闲置上限（小时），G 列为制版费（元），H 列为抽佣率（%）。
Lots 第 5 至 272 行，B 列为收货批次，C 列为询价单号，D 列为原始需求（件）。
Revisions 第 5 至 103 行，B 列为变更单号，C 列为询价单号，D 列为增减量（件）。
Capacity 第 5 至 16 行，B 列为询价单号，C 列为加班上限（小时），D 列为加班溢价（元/小时），E 列为甲上限（小时），F 列为甲贡献（元/小时），G 列为乙上限（小时），H 列为乙贡献（元/小时）。

在原簿中新建 Model 作为报表，原工作表名称、原数据及其位置保持不变，原表中不得增加内容。交付 output.xlsx。Model!B4:L16 为对接区，从 B4 向右依次使用表头“询价单号”“交付（件）”“投产（件）”“需求（小时）”“用闲置（小时）”“用加班（小时）”“挤占甲（小时）”“挤占乙（小时）”“额外工时代价（元）”“增量总成本（元）”“保本单价（元/件）”。从 B5 开始按以上口径输出 12 行，最后一行是第 16 行。首列为行标识，除固定合计文字外须随源表顺序和标识联动。其余各列均须使用能随源表更新的工作簿公式，保留完整精度。可自行设计其他计算区或新增辅助工作表。用 LibreOffice 复算，不使用宏、外部链接或联网函数。复核时保持原表结构及有效业务条件，可调整明细、顺序与参数。按题定顺序核对标识，数值允许绝对误差 0.00001 或相对误差 1e-8。
```

</details>

Pi 单次通过 4/8，原生框架通过 2/4。五次运行中，1017 通过 0/5，1214 通过 0/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 预算耗尽 | 120 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 原始场景不符 | 37 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 通过 | 13 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 通过 | 24 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 预算耗尽 | 115 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | — | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 原始场景不符 | 119 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 通过 | 42 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | [XLSX](Pi/qwen4-35b-a3b/repeat-1/output.xlsx) | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 通过 | 36 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 原始场景不符 | 13 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](claude-code/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 原始场景不符 | 16 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](opencode/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 通过 | 59 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | [XLSX](claude-code/qwen4-max/repeat-1/output.xlsx) | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 通过 | 14 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | [XLSX](opencode/qwen4-max/repeat-1/output.xlsx) | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 原始场景不符 | 15 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 原始场景不符 | 88 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 原始场景不符 | 23 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 原始场景不符 | 19 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 原始场景不符 | 34 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 原始场景不符 | 25 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 预算耗尽 | 13 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | — | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 原始场景不符 | 22 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
