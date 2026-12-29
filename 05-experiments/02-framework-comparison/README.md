# 实验二 · 同模型、同题的执行框架比较

[逐题证据](../../04-results/README.md) · [逐题数据](../../04-results/tables/02-framework-comparison.csv) · [配对结果](../../04-results/tables/paired-statistics.csv) · [案例与草稿诊断](../../04-results/cases.md)

Claude Code 2.1.112 与 OpenCode 1.19.6 各对两个模型执行 50 题。每对运行共用题面、底稿、预算档位和验收规则。客户端保留各自的原生工具和上下文管理机制。输入按 UTF-8 字节计量，扣除固定系统消息、工具定义与客户端前缀。客户端须正常终止并通过交付校验。

| 模型 | Claude Code | OpenCode | 双方均交卷 | 双方均交卷时各自通过 |
| --- | ---: | ---: | ---: | ---: |
| DeepSeek V4.1 Flash 1017 | 24/50 | 22/50 | 35 | 22 与 20 |
| Qwen4 Max | 40/50 | 35/50 | 36 | 34 与 33 |

前一组净差 2 题均来自共同交卷的任务。后一组净差 5 题中有 4 题来自仅一方交卷的任务。报告 §5.5.2 引用的[四份草稿诊断](../../04-results/diagnostics/draft-checks.json)均未计入通过数。

## 运行环境

[客户端适配器](adapter/run.py)负责工作区与交卷，[网关](adapter/gateway.py)记录请求与预算，[转发程序](adapter/relay.py)连接客户端和网关。离线复核无需安装客户端。重新采集需自行准备 Linux/amd64 的对应版本，在仓库根目录的 `outputs/.runtime/linux/` 下放置 `node/bin/node`、`claude/cli.js` 和 `opencode` 及其依赖。使用 `.venv/bin/python 05-experiments/02-framework-comparison/adapter/run.py --help` 查看参数。真实调用需要服务凭据并会产生费用。

## 复现

在仓库根目录运行 `python3 -B 05-experiments/02-framework-comparison/analyze.py`，核对两模型各 50 对结果、共同交卷子集和其余任务。只需 Python 标准库。

若需重新采集，按[运行说明](../README.md)安装依赖，将 Linux x64 版 Node、Claude Code 2.1.112 的 CLI 及 OpenCode 1.19.6 的可执行文件放在上述路径。客户端在 Linux/amd64 容器内运行。设置凭据后执行下列命令。该命令会调用付费模型。

```bash
.venv/bin/python -B 05-experiments/02-framework-comparison/adapter/run.py \
  --out outputs/exp2 --workers 2 --grade
```

默认运行完整的 200 个组合。单题可加 `--subset SBD02`。输出按客户端、模型和题号记录，`grades` 下存放逐题评分。每对样本均以原始题号配对，任何一方未提交都保留在分母中。

调用前可加 `--no-collect` 检查客户端版本并生成计划。两套客户端均由使用者按各自的发行许可安装。无需客户端、服务密钥或联网即可从仓库中的运行轨迹、XLSX 和评分记录复核报告表格。
