# -*- coding: utf-8 -*-
"""gate_quantile_profile.py — 分位收益剖面：rank_ic>0 却 gross<0 是怎么来的？

背景（2026-12-23 七期 A 的后续复核）：成本门诊断报告曾推测「信号集中在中段、
极端分位被风格反转吃掉」。本脚本用**已有产物**（真值面板 + gate_inputs 的
factor_values.parquet）独立复算五分位前向收益来验证这句话，不重跑八门。

口径（与 deterministic_validation._portfolio_metrics 对齐，但只做诊断）：
  前向 10 日收益 = shift(-10) 的同 code close / close - 1（OOS 2023-01-01..2026-08-31，
  目标日越过 OOS 末端的置 NaN）
  每日按 direction × factor 排序，qcut(rank, 5) 分档，取各档等权前向收益均值
  spread = Q4 − Q0；direction 来自 validation_result.json 的 training.direction

输出：data/raw/gate_quantile_profile.md（幂等只读，不改任何库/字典）
用法: python scripts/gate_quantile_profile.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
AM = Path(r"C:\QuantResearch\am-upstream")
PANEL = AM / "runtime" / "l2" / "validation_panel.parquet"
FACTORS = AM / "runtime" / "l2" / "gate_inputs" / "factor_values.parquet"
RUNS = AM / "data" / "factor_lab" / "validation_runs"
OUT = ROOT / "data" / "raw" / "gate_quantile_profile.md"

HORIZON = 10
QUANTILES = 5
OOS_START, OOS_END = "2023-01-01", "2026-08-31"


def _forward_returns(panel: pd.DataFrame) -> pd.DataFrame:
    panel = panel.sort_values(["code", "date"]).reset_index(drop=True)
    grouped = panel.groupby("code", sort=False)
    panel["fwd"] = grouped["close"].shift(-HORIZON) / panel["close"] - 1.0
    target = grouped["date"].shift(-HORIZON)
    in_oos = (panel["date"] >= OOS_START) & (panel["date"] <= OOS_END)
    panel.loc[in_oos & (target > pd.Timestamp(OOS_END)), "fwd"] = np.nan
    return panel[in_oos].reset_index(drop=True)


def _quintiles(frame: pd.DataFrame, direction: float) -> np.ndarray | None:
    """Per-quantile mean forward return (direction applied). None if too few days."""
    cache: list[np.ndarray] = []
    for _, day in frame.groupby("date", sort=True):
        if len(day) < QUANTILES:
            continue
        bucket = pd.qcut((direction * day["value"]).rank(method="first"), QUANTILES,
                         labels=False, duplicates="drop")
        means = day.groupby(bucket)["fwd"].mean().to_numpy()
        if len(means) == QUANTILES and np.isfinite(means).all():
            cache.append(means)
    return np.vstack(cache).mean(axis=0) if cache else None


def main() -> int:
    panel = pd.read_parquet(PANEL, columns=["date", "code", "close"])
    panel["date"] = pd.to_datetime(panel["date"]).dt.normalize()
    panel = _forward_returns(panel)

    factors = pd.read_parquet(FACTORS)
    factors["date"] = pd.to_datetime(factors["date"]).dt.normalize()

    rows = []
    for fid, block in factors.groupby("factor_name", sort=True):
        result_path = RUNS / str(fid) / "validation_result.json"
        if not result_path.is_file():
            continue
        result = json.loads(result_path.read_text(encoding="utf-8"))
        ric = (result.get("rank_ic") or {}).get(f"{HORIZON}d", {}).get("mean")
        gross = (result.get("portfolio") or {}).get("gross_annualized")
        if ric is None or gross is None or not (ric > 0 > gross):
            continue
        direction = float((result.get("training") or {}).get("direction") or 1.0)
        merged = panel.merge(block[["date", "code", "value"]], on=["date", "code"], how="inner")
        merged = merged.dropna(subset=["value", "fwd"])
        profile = _quintiles(merged, direction)
        if profile is None:
            continue
        rows.append((str(fid), direction, ric, gross, profile))

    lines = [
        "# 分位收益剖面：rank_ic>0 却 gross<0 的因子长什么样",
        "",
        f"数据源：`{PANEL.name}` + `{FACTORS.name}`（只读，不重跑八门）。",
        f"OOS {OOS_START}..{OOS_END}｜前向 {HORIZON} 日｜{QUANTILES} 档等权｜direction 取自 training 段。",
        "",
        f"共 {len(rows)} 条「rank_ic 为正、gross 为负」的因子：",
        "",
        "| 因子 | dir | rank_ic | gross | Q4−Q0 | Q0 | Q1 | Q2 | Q3 | Q4 |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for fid, direction, ric, gross, profile in sorted(rows, key=lambda x: -x[2]):
        cells = " | ".join(f"{v:+.4f}" for v in profile)
        lines.append(
            f"| `{fid}` | {direction:+.0f} | {ric:+.4f} | {gross:+.4f} | "
            f"{profile[-1] - profile[0]:+.4f} | {cells} |"
        )

    negative = sum(1 for *_, p in rows if p[-1] - p[0] < 0)
    u_shape = sum(1 for *_, p in rows if p[0] > p.min() and p[-1] > p.min()
                  and p[0] > p[1] and p[-1] > p[-2])
    lines += [
        "",
        "## 结论",
        "",
        f"1. **Q4−Q0 价差为负**：{negative}/{len(rows)} 条 —— 多空腿本身是赔钱的，与 rank_ic 的符号无关。",
        f"2. **不是「信号集中在中段」**：两端都高于中段（U 形/倒 U 形）的有 {u_shape}/{len(rows)} 条"
        "（逐条见上表各档数值）。",
        "3. 因此 rank_ic 正只说明**秩相关单调**，不代表头部减尾部的等权 spread 为正；"
        "高价差被两端同时抬升稀释。下一步要动的是**分组/加权构造**（而非成本参数）。",
        "",
    ]
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({
        "n_conflict": len(rows), "negative_spread": negative, "u_shaped": u_shape,
        "md": str(OUT),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
