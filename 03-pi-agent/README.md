# Pi Agent Harness

[返回首页](../README.md) · [预算与计分](docs/protocol.md) · [模型配置](../05-experiments/01-pi-baseline/configs/)

实验一与实验三使用 Pi Agent Core 1.10.0。每次运行建立独立、无网络的 Linux 工作区。题面引用的文件放在只读的 `/input` 中，编辑稿写入 `/work/output.xlsx`。模型可调用工作簿工具，无法读取评分器私有场景。

| 文件 | 用途 |
| --- | --- |
| [harness.py](harness.py) 和 [workflow_harness.py](workflow_harness.py) | 冻结计划、建立工作区、运行会话、封存工作簿 |
| [config/team-workbook.json](config/team-workbook.json) | 三档预算和交付配置，默认模型为 DeepSeek 1017 |
| [src](src/) | Pi 执行、工具调度、检查与提交 |
| [tests](tests/) | 预算、输入、评分和交付行为测试 |

## 环境与安装

先按[评分器环境说明](../02-scorers/README.md)准备 Python 虚拟环境和工作簿镜像，再安装 Node.js 22.19+ 和 npm。以下命令从仓库根目录运行。

```bash
npm ci --prefix 03-pi-agent --ignore-scripts --no-audit --no-fund
.venv/bin/python -B 05-experiments/01-pi-baseline/run.py --model deepseek-v4.1-flash-1017 --task M13 --action check --out outputs/check-M13
```

`check` 核验计划和运行依赖，不请求模型。将其换成 `simulate` 并指定新的输出目录可用模拟响应检查交付流程。模拟结果不参与论文统计。

## 交付与验收

模型可用 `inspect_workbook`、`read_range` 探查输入，以 `bash` 编辑工作簿，经 `recalculate` 复算副本，再由 `submit` 检查并封存工作簿。Pi 可以在满足复核条件后指定提交工具。模型正常交卷后，[独立评分器](../02-scorers/README.md)按固定约束、原始场景和变更场景检查答卷。

采集命令、输出目录和模型选择见[三组实验说明](../05-experiments/README.md)。无需重新调用模型即可复核[逐题结果](../04-results/README.md)。
