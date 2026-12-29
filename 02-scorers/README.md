# Benchmark 评分器

[返回首页](../README.md) · [题库](../01-benchmark/README.md) · [逐题结果](../04-results/README.md)

## 验收条件

每题依据工作簿是否满足全部约束计 0 或 1 分。评分器对提交件的独立副本应用场景输入，检查受保护记录、计算结果和决策动作。不同的等价公式可以通过验收。检查项数量不影响任务权重。

| 题组 | 规则和参考数据 | 验收场景 |
| --- | --- | ---: |
| 建模 | [源表保护、公式和报表结构](mb10-v4/score.py) · [逐场景预期结果](mb10-v4/checks.json) | 142 |
| 补全 | [可写范围与模板](scoring/ops10.py) · [业务规则](scoring/ops10_rules.py) | 32 |
| 审计 | [修复目标与根因](audit10/rules.json) · [保护与复算](audit10/grader.py) | 30 |
| 维护 | [交接与计算规则](scoring/maintenance_rules.py) · [变更输入](scoring/maintenance_scenarios.json) | 30 |
| 决策 | [审批动作与场景](scoring/v5_r1.py) · [来源计算](scoring/v5_oracle.py) · [输入参数](scoring/v5_scenarios.json) | 30 |

[统一评分入口](score.py)给新运行的工作簿评分。[复算入口](rescore.py)读取三张逐题表，只将题库与答卷送入评分器，再将计算结果和表中分数比对。未交卷的运行直接计零。

## 安装复算环境

从仓库根目录执行。宿主机使用 Python 3.10+、Docker 和 openpyxl 3.1.5。容器为 Linux/amd64，报告使用 LibreOffice 26.8.1.1。先安装宿主机依赖。

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r 03-pi-agent/requirements-xlsx.txt
```

已有相同镜像时可跳过构建。首次构建需联网，复算不调用模型。

```bash
docker build --platform linux/amd64 -t spreadsheetbench-v2:pinned -f SWE-agent/spreadsheet.Dockerfile \
  'https://github.com/RUCKBReasoning/SpreadsheetBench-2.git#3f71185636520f659f1edf303bd1b4d5451bb46b'
```

### 下载中断时如何复现

实验镜像使用上述提交的本地源码及其 [Dockerfile](https://github.com/RUCKBReasoning/SpreadsheetBench-2/blob/3f71185636520f659f1edf303bd1b4d5451bb46b/SWE-agent/spreadsheet.Dockerfile) 构建。构建时还需从 `downloadarchive.documentfoundation.org` 下载约 209 MiB 的 LibreOffice 安装包并校验 SHA-256。若此步出现 `curl (56)` 或 `unexpected EOF`，说明下载连接中断。可换用能稳定访问该站点的网络重试，保留版本和校验值。

若复核机器下载受限，可在另一台机器完成上述构建，再用 `docker image save -o sheethandover.tar spreadsheetbench-v2:pinned` 导出镜像。将文件传到复核机器后执行 `docker image load -i sheethandover.tar`。如已取得压缩的镜像归档，也可使用 `zstd -dc 镜像文件.tar.zst | docker image load`。仓库不含镜像归档。

无论构建还是导入，复算前均应确认输出为 Linux/amd64 和 LibreOffice 26.8.1.1。使用其他本地标签时，先设置 `PIDS_WORKBOOK_IMAGE` 为该标签。

```bash
image="${PIDS_WORKBOOK_IMAGE:-spreadsheetbench-v2:pinned}"
docker image inspect "$image" --format '{{.Os}}/{{.Architecture}}'
docker run --rm --platform linux/amd64 --network none --entrypoint soffice "$image" --version
```

只核对已有判定和论文统计时，可直接运行 `python3 -B verify.py`，无需 Docker。该命令不重新计算工作簿公式。

## 复算方法

选一条命令执行，输出写入独立目录。第一条复算两个案例的全部模型和运行，第二条覆盖全部 50 题。

```bash
.venv/bin/python -B 02-scorers/rescore.py --task M13 SBD08 --work outputs/cases --jobs 2
.venv/bin/python -B 02-scorers/rescore.py --work outputs/full --jobs 2
```

全量复算应得到 1,100 条记录、952 条交卷、0 条分数差异和 126 行分组结果。同题且工作簿摘要相同的答卷只需计算一次，共 858 份。每题的 JSON 提供分项明细，`all-records.csv` 逐行列出报告分数与重算分数，`rescored-summary.csv` 对应[报告分组表](../04-results/tables/report-summary.csv)。同一命令加 `--check-only` 可使用已算出的 JSON 重新汇总。

建模题的 `structure` 包含源表保护，`original` 表示原始场景下业务结果是否正确。决策题的 `worlds` 按 0、1、2 列出原始与两组变更场景。补全、审计和维护的检查记录在 `checkpoints` 中。多类错误并存时按[失分环节顺序](../05-experiments/acceptance.py)归入第一项。
