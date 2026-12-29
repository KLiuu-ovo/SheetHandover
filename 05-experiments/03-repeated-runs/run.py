"""实验 3 的 Pi 采集入口。"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pi_runs import execute

if __name__ == '__main__':
    execute(3)
