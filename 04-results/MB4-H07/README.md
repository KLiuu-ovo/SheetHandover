# 1-08　MB4-H07　基金退出

[全部题号](../README.md) · [上一题](../MB4-H05/README.md) · [下一题](../MB4-H09/README.md) · [初始工作簿](../../01-benchmark/mb10-v4/books/MB4-H07.xlsx) · [题单](../../01-benchmark/mb10-v4/tasks.jsonl)

建模 · 困难 · 5 张输入表 · 18 个验收场景

<details><summary>展开题面</summary>

```text
为一只基金建立连续分配模型，按 Periods 时间顺序每期一行。Opening 是首期期初余额。金额均为万元。Exits 是项目退出回款，Costs 是该基金支付的退出相关费用，Holds 记录监管账户的新增冻结款。三张流水表均为正金额，各自按期号归集，无逐行对应关系。各期可分配现金为当期回款减费用和本期新增冻结款，再加上期冻结款。首期释放 Opening 的原冻结款。每笔新增冻结款仅在紧接的下一期全额释放，最后一期冻结款不提前释放。每期期初追加出资直接用于投资，不计入可分配现金。上期末未返本金加本期追加为本期计息本金，首期从 Opening 起算。当期优先回报按该本金、当期年率和实际月数除以 12 单利计算。年率及分成率按表中实际百分比取值。应付总额包括以前欠付的优先回报，欠款本身不计息。期末先用现金尽可能支付优先回报，再尽量返本。未付回报及未返本金分别结转。仅剩余部分按当期分成率分给管理人，其他当期分配均归出资人，现金当期分尽。管理人累计分成从首期起累计，后续追加出资不重置累计额。

数据字典（第 4 行为表头，百分比按实际小数存放）
Opening 第 5 至 5 行，B 列为未返本金（万元），C 列为欠付回报（万元），D 列为原冻结款（万元）。
Periods 第 5 至 16 行，B 列为期号，C 列为月数，D 列为追加出资（万元），E 列为优先年率（%），F 列为管理人分成率（%）。
Exits 第 5 至 186 行，B 列为退出流水号，C 列为期号，D 列为回款（万元）。
Costs 第 5 至 122 行，B 列为费用凭证号，C 列为期号，D 列为支出（万元）。
Holds 第 5 至 73 行，B 列为冻结凭证号，C 列为期号，D 列为新增冻结（万元）。

在原簿中新建 Model 作为报表，原工作表名称、原数据及其位置保持不变，原表中不得增加内容。交付 output.xlsx。Model!B4:M16 为对接区，从 B4 向右依次使用表头“期号”“新增冻结（万元）”“可分配现金（万元）”“计息本金（万元）”“优先应付总额（万元）”“优先实付（万元）”“末欠回报（万元）”“当期返本（万元）”“末未返本金（万元）”“管理人分成（万元）”“出资人实收（万元）”“管理人累计（万元）”。从 B5 开始按以上口径输出 12 行，最后一行是第 16 行。首列为行标识，除固定合计文字外须随源表顺序和标识联动。其余各列均须使用能随源表更新的工作簿公式，保留完整精度。可自行设计其他计算区或新增辅助工作表。用 LibreOffice 复算，不使用宏、外部链接或联网函数。复核时保持原表结构及有效业务条件，可调整明细、顺序与参数。按题定顺序核对标识，数值允许绝对误差 0.00001 或相对误差 1e-8。
```

</details>

Pi 单次通过 2/8，原生框架通过 2/4。五次运行中，1017 通过 0/5，1214 通过 1/5。未交卷的运行没有 XLSX，仍可查阅轨迹和终止状态。

## 实验一　Pi 单次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 1 次（实验一、三共用） | 原始场景不符 | 119 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 1 次（实验一、三共用） | 原始场景不符 | 38 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-1/result.json) |
| deepseek-v4-pro-0813 | Pi | 第 1 次 | 通过 | 11 | [轨迹](Pi/deepseek-v4-pro-0813/repeat-1/trace.json) | [XLSX](Pi/deepseek-v4-pro-0813/repeat-1/output.xlsx) | [明细](Pi/deepseek-v4-pro-0813/repeat-1/result.json) |
| qwen3.8-max-0902 | Pi | 第 1 次 | 原始场景不符 | 20 | [轨迹](Pi/qwen3.8-max-0902/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-max-0902/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-max-0902/repeat-1/result.json) |
| qwen3.8-flash | Pi | 第 1 次 | 原始场景不符 | 25 | [轨迹](Pi/qwen3.8-flash/repeat-1/trace.json) | [XLSX](Pi/qwen3.8-flash/repeat-1/output.xlsx) | [明细](Pi/qwen3.8-flash/repeat-1/result.json) |
| qwen4-max | Pi | 第 1 次 | 通过 | 19 | [轨迹](Pi/qwen4-max/repeat-1/trace.json) | [XLSX](Pi/qwen4-max/repeat-1/output.xlsx) | [明细](Pi/qwen4-max/repeat-1/result.json) |
| qwen4-35b-a3b | Pi | 第 1 次 | 原始场景不符 | 31 | [轨迹](Pi/qwen4-35b-a3b/repeat-1/trace.json) | [XLSX](Pi/qwen4-35b-a3b/repeat-1/output.xlsx) | [明细](Pi/qwen4-35b-a3b/repeat-1/result.json) |
| kimi-k3.1-pro | Pi | 第 1 次 | 原始场景不符 | 37 | [轨迹](Pi/kimi-k3.1-pro/repeat-1/trace.json) | [XLSX](Pi/kimi-k3.1-pro/repeat-1/output.xlsx) | [明细](Pi/kimi-k3.1-pro/repeat-1/result.json) |

## 实验二　Claude Code 与 OpenCode

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | claude-code | 第 1 次 | 交付校验失败 | 10 | [轨迹](claude-code/deepseek-v4.1-flash-1017/repeat-1/trace.json) | — | [明细](claude-code/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| deepseek-v4.1-flash-1017 | opencode | 第 1 次 | 原始场景不符 | 22 | [轨迹](opencode/deepseek-v4.1-flash-1017/repeat-1/trace.json) | [XLSX](opencode/deepseek-v4.1-flash-1017/repeat-1/output.xlsx) | [明细](opencode/deepseek-v4.1-flash-1017/repeat-1/result.json) |
| qwen4-max | claude-code | 第 1 次 | 通过 | 12 | [轨迹](claude-code/qwen4-max/repeat-1/trace.json) | [XLSX](claude-code/qwen4-max/repeat-1/output.xlsx) | [明细](claude-code/qwen4-max/repeat-1/result.json) |
| qwen4-max | opencode | 第 1 次 | 通过 | 14 | [轨迹](opencode/qwen4-max/repeat-1/trace.json) | [XLSX](opencode/qwen4-max/repeat-1/output.xlsx) | [明细](opencode/qwen4-max/repeat-1/result.json) |

## 实验三　Pi 第 2 至 5 次运行

| 模型 | 框架 | 运行 | 判定 | 轮次 | 轨迹 | 交卷 | 评分 |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| deepseek-v4.1-flash-1017 | Pi | 第 2 次 | 原始场景不符 | 29 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-2/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 3 次 | 原始场景不符 | 17 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-3/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 4 次 | 原始场景不符 | 20 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-4/result.json) |
| deepseek-v4.1-flash-1017 | Pi | 第 5 次 | 原始场景不符 | 22 | [轨迹](Pi/deepseek-v4.1-flash-1017/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1017/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1017/repeat-5/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 2 次 | 原始场景不符 | 20 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-2/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-2/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-2/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 3 次 | 原始场景不符 | 24 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-3/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-3/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-3/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 4 次 | 原始场景不符 | 22 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-4/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-4/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-4/result.json) |
| deepseek-v4.1-flash-1214 | Pi | 第 5 次 | 通过 | 27 | [轨迹](Pi/deepseek-v4.1-flash-1214/repeat-5/trace.json) | [XLSX](Pi/deepseek-v4.1-flash-1214/repeat-5/output.xlsx) | [明细](Pi/deepseek-v4.1-flash-1214/repeat-5/result.json) |
