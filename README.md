# SheetHandover · 面向可交接业务工作簿的表格 Agent 评测

SheetHandover 评测智能体交付的工作簿能否在输入变化后继续使用，并保留下一位经办人需要的记录。50 道题覆盖财务建模、模板补全、审计修复、台账维护和业务决策。每题有一份初始工作簿和一套可执行的验收条件。

## 提交材料

PDF 报告单独提交。下表对应报告的题库、验收、实现、结果与实验方法。

| 入口 | 内容 | 对应报告 |
| --- | --- | --- |
| [01　Benchmark 题库](01-benchmark/README.md) | 50 道题、50 份 XLSX、3 份附件和数据来源 | §3、附表 A1 |
| [02　Benchmark 评分器](02-scorers/README.md) | 评分脚本、验收条件、50 个原始场景和 214 个变更场景 | §3–4 |
| [03　Pi Agent Harness](03-pi-agent/README.md) | 隔离环境、工具接口、预算与交付流程 | §4、附录 B |
| [04　按题号查看结果与轨迹](04-results/README.md) | 每题 20 次独立运行的工具调用、答卷和分项判定 | §5、附表 A1 |
| [05　三组实验代码](05-experiments/README.md) | 模型与框架配置、运行入口、配对与重复统计 | §4–5 |

## 复核论文

在仓库根目录使用 Python 3.10 或更高版本执行下列命令。只需标准库，无需 Docker、网络或模型凭据。

```bash
python3 -B verify.py
```

该命令检查题库与验收文件摘要、轨迹、交卷状态和答卷摘要，重算逐题索引、分组结果及框架配对。需要重新执行工作簿公式时，按[评分器说明](02-scorers/README.md)安装依赖并运行独立复算。

| 实验 | 计入记录 | 交卷 | 通过 |
| --- | ---: | ---: | --- |
| [一　Pi 单次交付](05-experiments/01-pi-baseline/README.md) | 400 | 368 | 273/400，模型间为 52% 至 88% |
| [二　同题框架比较](05-experiments/02-framework-comparison/README.md) | 200 | 161 | Claude Code 与 OpenCode 在 DeepSeek 1017 上为 24 对 22，在 Qwen4 Max 上为 40 对 35 |
| [三　五次独立运行](05-experiments/03-repeated-runs/README.md) | 500 | 423 | DeepSeek 1017 为 133/250，1214 为 137/250 |

实验一与实验三共用 100 次首跑。三表合计 1,100 条记录，实际有 1,000 次独立运行。未交卷计零，保留在分母内。可从[案例分析](04-results/cases.md)查看报告引用的轮次和验收结果，也可以直接打开 [M13 年鉴更新](04-results/M13/README.md)、[SBD02 来源匹配](04-results/SBD02/README.md)和 [MB4-M02 跨境收单](04-results/MB4-M02/README.md)。
