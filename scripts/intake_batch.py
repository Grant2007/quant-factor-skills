#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""intake_batch.py — 一条命令跑完「校验 -> 去重入库 -> 并入字典 -> 出周报」。

SKILL 01 里提到 `scripts/lit/intake_batch.py` 用于批量入库，原仓库未附。
本脚本是纯编排：只调用仓库已有的确定性脚本，不引入新判断逻辑。

用法:
  python scripts/intake_batch.py --input data/round1_validated.json \
      --db data/candidate_factors.db --dict factor_dict.json \
      --src-type 高校论文 --digest digests/2026-12-17-高校论文.md
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
M03 = ROOT / "03_评分体系与标准规范模块"
M04 = ROOT / "04_自动化提取校验与入库模块"
SCHEMA = M03 / "factor_schema.json"
CONFIG = M03 / "scoring_config.yaml"


def run(cmd: list[str], label: str) -> None:
    print(f"\n--- {label} ---")
    proc = subprocess.run(cmd, text=True, capture_output=True)
    if proc.stdout.strip():
        print(proc.stdout.strip()[-2000:])
    if proc.returncode != 0:
        print(proc.stderr.strip()[-1500:], file=sys.stderr)
        raise SystemExit(f"[{label}] 失败 (exit {proc.returncode})")


def main() -> None:
    ap = argparse.ArgumentParser(description="校验 -> 入库 -> 字典 -> 周报 一键编排")
    ap.add_argument("--input", required=True, help="标准化因子 JSON（列表）")
    ap.add_argument("--db", default=str(ROOT / "data" / "candidate_factors.db"))
    ap.add_argument("--dict", default=str(ROOT / "factor_dict.json"))
    ap.add_argument("--src-type", default="高校论文")
    ap.add_argument("--digest", default="", help="周报输出路径（留空则不生成）")
    ap.add_argument("--report", default="", help="validator 报告输出路径")
    args = ap.parse_args()

    py = sys.executable
    report = args.report or str(Path(args.input).with_name(Path(args.input).stem + "_validation.json"))

    run([py, str(M04 / "factor_validator.py"), "--input", args.input, "--schema", str(SCHEMA),
         "--config", str(CONFIG), "--output", report], "validator")
    run([py, str(M04 / "factor_store.py"), "--db", args.db, "--insert", args.input], "store")
    run([py, str(ROOT / "scripts" / "add_dict_factors.py"), "--factors", args.input,
         "--dict", args.dict, "--src-type", args.src_type], "add_dict_factors")
    if args.digest:
        run([py, str(ROOT / "scripts" / "render_digest.py"), "--validated", args.input,
             "--out", args.digest, "--source-label", args.src_type], "render_digest")

    print("\n=== intake_batch 完成 ===")


if __name__ == "__main__":
    main()
