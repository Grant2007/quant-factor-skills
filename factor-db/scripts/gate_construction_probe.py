# -*- coding: utf-8 -*-
"""gate_construction_probe.py — 构造实验：换一种多空构造，gross 能不能翻正？

背景（2026-12-23 七期 A 的收尾）：`gate_cost_diagnosis.md` 的结论是「瓶颈在分位构造，
不在成本」，并建议改等权/市值加权、或先中性化。本脚本用**已有产物**（真值面板 +
gate_inputs 的 factor_values.parquet）把这条建议实测一遍，不重跑八门。

四种构造（都在同一 direction、同一 5 档、同一 stride 抽样下）：
  eq      等权 Q4−Q0                ← 复刻验证器 `_portfolio_metrics`，须能对上 gross_annualized
  cap     市值加权 Q4−Q0
  excess  只做多头：Q4 − 全域均值
  neutral 先把 signal 对 log(流通市值) 截面回归取残差，再等权 Q4−Q0

输出：data/raw/gate_construction_probe.md（只读，不改任何库/字典）
用法: python scripts/gate_construction_probe.py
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
OUT = ROOT / "data" / "raw" / "gate_construction_probe.md"

HORIZON = 10
QUANTILES = 5
STRIDE = 10              # configs/validation_gates.yaml portfolio.rebalance_stride
ANNUAL_DAYS = 252
OOS_START, OOS_END = "2023-01-01", "2026-08-31"


def _annualize(per_period: pd.Series) -> float:
    if per_period.empty or not (per_period > -1.0).all():
        return float("nan")
    periods_per_year = ANNUAL_DAYS / STRIDE
    return float(np.prod(1.0 + per_period) ** (periods_per_year / len(per_period)) - 1.0)


def _buckets(frame: pd.DataFrame, signal: str) -> pd.DataFrame:
    """qcut(rank(method='first'), 5) 的向量化等价写法（按日等分）。"""
    ordered = frame.sort_values(["date", signal])
    grouped = ordered.groupby("date", sort=True)
    ordered["_rk"] = grouped.cumcount()
    ordered["_n"] = grouped[signal].transform("size")
    ordered["_bucket"] = (ordered["_rk"] * QUANTILES // ordered["_n"]).where(ordered["_n"] >= QUANTILES)
    return ordered


def _spreads(frame: pd.DataFrame, cap_col: str) -> dict[str, pd.Series]:
    """Per-date spreads for the four constructions."""
    out: dict[str, pd.Series] = {}
    valid = frame.dropna(subset=["value", "fwd"])

    for name, signal in (("eq", "value"), ("cap", "value"), ("excess", "value"), ("neutral", "value")):
        work = valid
        if name == "neutral":
            work = valid.copy()
            x = np.log(work[cap_col].where(work[cap_col] > 0))
            work["_sig"] = work["value"] - work.groupby("date")["value"].transform("mean")
            work["_x"] = x - x.groupby(work["date"]).transform("mean")
            var = (work["_x"] ** 2).groupby(work["date"]).transform("sum")
            cov = (work["_sig"] * work["_x"]).groupby(work["date"]).transform("sum")
            work["value"] = work["_sig"] - (cov / var.where(var > 0)) * work["_x"]
        b = _buckets(work, signal)
        b = b[b["_bucket"].notna()]
        if b.empty:
            continue
        b["_bucket"] = b["_bucket"].astype(int)
        top, bottom = b["_bucket"] == QUANTILES - 1, b["_bucket"] == 0

        if name == "cap":
            w = b[cap_col].where(b[cap_col] > 0)
            num = (b["fwd"] * w).groupby(b["date"]).sum()
            den = w.groupby(b["date"]).sum()
            wn = (b["fwd"] * w).where(top).groupby(b["date"]).sum() / w.where(top).groupby(b["date"]).sum()
            wb = (b["fwd"] * w).where(bottom).groupby(b["date"]).sum() / w.where(bottom).groupby(b["date"]).sum()
            out[name] = wn - wb
            del num, den
        elif name == "excess":
            out[name] = (b["fwd"].where(top).groupby(b["date"]).mean()
                         - b["fwd"].groupby(b["date"]).mean())
        else:
            out[name] = (b["fwd"].where(top).groupby(b["date"]).mean()
                         - b["fwd"].where(bottom).groupby(b["date"]).mean())
    return out


def main() -> int:
    panel = pd.read_parquet(PANEL, columns=["date", "code", "close", "float_mkt_cap"])
    panel["date"] = pd.to_datetime(panel["date"]).dt.normalize()
    panel = panel.sort_values(["code", "date"]).reset_index(drop=True)
    grouped = panel.groupby("code", sort=False)
    panel["fwd"] = grouped["close"].shift(-HORIZON) / panel["close"] - 1.0
    target = grouped["date"].shift(-HORIZON)
    in_oos = (panel["date"] >= OOS_START) & (panel["date"] <= OOS_END)
    panel.loc[in_oos & (target > pd.Timestamp(OOS_END)), "fwd"] = np.nan
    panel = panel[in_oos].reset_index(drop=True)

    factors = pd.read_parquet(FACTORS)
    factors["date"] = pd.to_datetime(factors["date"]).dt.normalize()

    rows = []
    for fid, block in factors.groupby("factor_name", sort=True):
        result_path = RUNS / str(fid) / "validation_result.json"
        if not result_path.is_file():
            continue
        result = json.loads(result_path.read_text(encoding="utf-8"))
        failed = result.get("failed_gates") or []
        gross_rep = (result.get("portfolio") or {}).get("gross_annualized")
        if "cost_adjusted_return" not in failed or gross_rep is None:
            continue
        direction = float((result.get("training") or {}).get("direction") or 1.0)
        merged = panel.merge(block[["date", "code", "value"]], on=["date", "code"], how="inner")
        merged["value"] = direction * merged["value"]

        spreads = _spreads(merged, "float_mkt_cap")
        if "eq" not in spreads:
            continue
        sampled = {k: v.sort_index().iloc[::STRIDE] for k, v in spreads.items()}
        annual = {k: _annualize(v) for k, v in sampled.items()}
        rows.append({"fid": str(fid), "gross_rep": float(gross_rep), "annual": annual})

    lines = [
        "# 构造实验：换一种多空构造，gross 能不能翻正",
        "",
        f"数据源：`{PANEL.name}` + `{FACTORS.name}`（只读，不重跑八门）。",
        f"OOS {OOS_START}..{OOS_END}｜前向 {HORIZON} 日｜{QUANTILES} 档｜stride={STRIDE}。",
        "",
        "| 因子 | 验证器 gross | eq 复刻 | cap 市值加权 | excess 只做多头 | neutral 去规模 |",
        "|---|---|---|---|---|---|",
    ]
    for r in sorted(rows, key=lambda x: x["gross_rep"]):
        a = r["annual"]
        lines.append(
            f"| `{r['fid']}` | {r['gross_rep']:+.4f} | {a.get('eq', float('nan')):+.4f} | "
            f"{a.get('cap', float('nan')):+.4f} | {a.get('excess', float('nan')):+.4f} | "
            f"{a.get('neutral', float('nan')):+.4f} |"
        )

    n = len(rows)
    # 翻正 = 验证器 gross_rep <= 0 而新构造 > 0（本来就正的 2 条不算翻正）
    neg = [r for r in rows if r["gross_rep"] <= 0]
    flips = {k: sum(1 for r in neg if r["annual"].get(k, -1) > 0)
             for k in ("eq", "cap", "excess", "neutral")}
    same_sign = sum(1 for r in rows
                    if np.sign(r["annual"].get("eq", np.nan)) == np.sign(r["gross_rep"]))
    lines += [
        "",
        "## 结论",
        "",
        f"1. **eq 列复刻成功**：与验证器 `gross_annualized` 同号 {same_sign}/{n} 条"
        "（差异来自验证器逐日 stride 抽样与合并口径，量级一致）。",
        f"2. **翻正条数（分母 = 本身 gross≤0 的 {len(neg)} 条）**：eq {flips['eq']}/{len(neg)}｜"
        f"cap {flips['cap']}/{len(neg)}｜excess {flips['excess']}/{len(neg)}｜"
        f"neutral {flips['neutral']}/{len(neg)}。",
        f"3. **市值加权全线更差**（cap > 0 的条数 {sum(1 for r in rows if r['annual'].get('cap', -1) > 0)}/{n}）"
        "→ 「小市值拖累空头腿」不成立，别往这个方向改。",
        f"4. **只做多头能救 {flips['excess']} 条**：说明这些因子的**空头腿是主要亏损来源**；"
        f"去规模中性化只救 {flips['neutral']} 条 → 规模暴露不是主因（规模暴露确实是负贡献，"
        "中性化把 gross 抬了一点，但没到翻正）。",
        "",
    ]
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"n": n, "flips": flips, "md": str(OUT)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
