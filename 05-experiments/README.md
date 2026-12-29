# 三组实验代码

[返回首页](../README.md) · [按题号检索](../04-results/README.md) · [分组结果](../04-results/tables/report-summary.csv)

| 实验 | 运行入口 | 统计入口 | 数据范围 |
| --- | --- | --- | --- |
| [一　单次交付](01-pi-baseline/README.md) | [Pi 单次运行](01-pi-baseline/run.py) | [按模型、题型、难度统计](01-pi-baseline/analyze.py) | 8 个模型 × 50 题 |
| [二　同题框架比较](02-framework-comparison/README.md) | [原生客户端](02-framework-comparison/adapter/run.py) | [按模型和题号配对](02-framework-comparison/analyze.py) | 2 个模型 × 2 个框架 × 50 题 |
| [三　重复运行](03-repeated-runs/README.md) | [Pi 独立重复](03-repeated-runs/run.py) | [覆盖率与稳定通过率](03-repeated-runs/analyze.py) | 2 个版本 × 5 次 × 50 题 |

## 从已有结果复现

以下命令在仓库根目录运行，仅需 Python 3.10+ 标准库。输入为 [tables 中的三张逐题表](../04-results/tables/README.md)。每行记录一次实验计数，框架、模型、题号和运行次序共同确定一次独立运行。

```bash
python3 -B 05-experiments/01-pi-baseline/analyze.py
python3 -B 05-experiments/02-framework-comparison/analyze.py
python3 -B 05-experiments/03-repeated-runs/analyze.py
python3 -B verify.py
```

[分组程序](verify_report.py)核对 126 行汇总和框架配对。[逐题索引程序](build_index.py)核对 50 份题号页和总表。[评分器](../02-scorers/README.md)可从工作簿重新得出整题判定。

## 重新运行模型

先按 [Pi 环境](../03-pi-agent/README.md)安装 Python、Node 和工作簿镜像。实验二还需要两套客户端。真实运行需要开通相应模型，在本机设置 `BAILIAN_BASE_URL` 和 `DASHSCOPE_API_KEY`。Pi 使用百炼北京工作空间的兼容接口，地址以 `.cn-beijing.maas.aliyuncs.com/compatible-mode/v1` 结尾。凭据只在本机使用。

实验一和三共用 [Pi 调度程序](pi_runs.py)。默认只生成计划，生成时核对题面、输入和预算摘要。指定 `--action check` 执行环境检查，`--action simulate` 运行离线模拟，`--action run` 才调用付费模型并评分。每次选择新的输出目录。实验二的客户端命令默认会调用模型。

重新采样会产生新的运行轨迹和成绩。核对论文数值时使用已提供的交卷文件和逐题表。

## 案例复核

安装[评分器环境](../02-scorers/README.md)后，执行 `.venv/bin/python -B 05-experiments/check_cases.py`，从工作簿独立重算交接、审批和输入变更案例。对应的输入与检查项见[案例表](../04-results/diagnostics/README.md)。
