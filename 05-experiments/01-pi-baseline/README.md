# 实验一 · Pi 单次交付

[逐题证据](../../04-results/README.md) · [逐题数据](../../04-results/tables/01-pi-baseline.csv) · [八个模型的配置](configs) · [报告案例](../../04-results/cases.md)

每个模型在每道题上计入一次运行。400 次中有 368 次交卷。15 份违反固定约束，65 份在原始场景出错，另有 15 份在输入变更后失效。273 份通过全部验收。两版 DeepSeek Flash 的首跑与实验三共用文件。

| 模型 | 提交 | 通过 | 通过率 |
| --- | ---: | ---: | ---: |
| [deepseek-v4-pro-0813](configs/deepseek-v4-pro-0813.json) | 44/50 | 40/50 | 80% |
| [deepseek-v4.1-flash-1017](configs/deepseek-v4.1-flash-1017.json) | 42/50 | 26/50 | 52% |
| [deepseek-v4.1-flash-1214](configs/deepseek-v4.1-flash-1214.json) | 44/50 | 29/50 | 58% |
| [kimi-k3.1-pro](configs/kimi-k3.1-pro.json) | 50/50 | 44/50 | 88% |
| [qwen3.8-flash](configs/qwen3.8-flash.json) | 48/50 | 29/50 | 58% |
| [qwen3.8-max-0902](configs/qwen3.8-max-0902.json) | 47/50 | 36/50 | 72% |
| [qwen4-35b-a3b](configs/qwen4-35b-a3b.json) | 44/50 | 29/50 | 58% |
| [qwen4-max](configs/qwen4-max.json) | 49/50 | 40/50 | 80% |

## 复现

在仓库根目录运行 `python3 -B 05-experiments/01-pi-baseline/analyze.py`，按模型、题型和难度核对通过数与失分环节。只需 Python 标准库。

按[运行说明](../README.md)安装环境后，下列命令为一个模型创建 50 题的运行计划。将模型名替换为上表任一配置名即可切换模型。可用 `--task M13 SBD08` 限定题目。

```bash
.venv/bin/python -B 05-experiments/01-pi-baseline/run.py \
  --model deepseek-v4.1-flash-1017 --out outputs/exp1-1017
```

需要真实采集时，在命令末尾加 `--action run` 并更换输出目录。对 8 个配置各运行一次。每个模型按题组生成 7 个计划，其中建模与审计各分两批。运行目录包含计划、逐题轨迹、答卷及 grades 评分结果。保留 1017、1214 的首跑，供实验三共用。
