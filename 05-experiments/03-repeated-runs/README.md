# 实验三 · 五次独立运行

[逐题证据](../../04-results/README.md) · [逐题数据](../../04-results/tables/03-repeated-runs.csv) · [案例](../../04-results/cases.md)

每题运行五次，均从新会话和初始工作簿开始。每个版本共 250 次，首次运行也计入实验一。任务覆盖率统计至少一次通过的题目，稳定通过率统计五次全部通过的题目。

| DeepSeek V4.1 Flash | 交卷 | 通过 | 至少一次通过 | 五次均通过 | 环境故障 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1017 | 219/250 | 133/250 | 37/50 | 16/50 | 9 |
| 1214 | 204/250 | 137/250 | 39/50 | 15/50 | 0 |

按图 4 的判定顺序，1017 版失分中有 17 次固定约束不符、60 次原始场景不符、9 次变更场景失效、22 次预算耗尽、9 次环境故障。每次运行只计入一个环节。

## 复现

在仓库根目录运行 `python3 -B 05-experiments/03-repeated-runs/analyze.py`，按版本和难度输出通过数、覆盖题数、稳定通过题数、同题分歧对数与失分环节。只需 Python 标准库。

重新采集时先完成[实验一](../01-pi-baseline/README.md)中两个版本的首跑。按[运行说明](../README.md)准备环境后执行下列命令，分别创建第 2 至第 5 次的独立计划。每次均从初始文件开始。

```bash
for version in 1017 1214; do
  for n in 2 3 4 5; do
    .venv/bin/python -B 05-experiments/03-repeated-runs/run.py \
      --model "deepseek-v4.1-flash-$version" --repeat "$n" \
      --out "outputs/exp3-$version-$n"
  done
done
```

真实采集需添加 `--action run`，使用新的输出路径。五次结果按模型和题号合并，对同一题的五次判定计数。该入口只接受第 2 至第 5 次，避免重复采集第 1 次。
