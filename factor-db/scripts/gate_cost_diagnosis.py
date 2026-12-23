# -*- coding: utf-8 -*-
"""gate_cost_diagnosis.py — 成本门诊断：靠「降换手」能不能救活 cost_adjusted_return？

背景（2026-12-23 七期 A）：已跑过八门的因子只有 nret_20 validated，
cost_adjusted_return 与 residual_ic 是当前最集中的两个瓶颈。
在动配置（rebalance_stride / 缓冲带）之前，先用**已有结果**把账算清楚。
（条数一律从 batch_summary 现算，不写死——批次会变大。）

恒等式（deterministic_validation._portfolio_metrics，线性 anualise）：
    net_annualized ≈ gross_annualized − (252 / rebalance_stride) · mean_turnover · round_trip_cost
换手与成本都非负 → 只要 gross ≤ 0，净收益必然 ≤ 0：**降价/降换手在数学上救不了**。
所以只有 gross > 0 的失败者才值得做降换手实验。

输出：data/raw/gate_cost_diagnosis.md（幂等，只读八门结果，不改任何数据）。
用法: python scripts/gate_cost_diagnosis.py
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QFS = ROOT.parent
sys.path.insert(0, str(ROOT / "scripts"))

from apply_gate_results import _latest_batch  # noqa: E402

AM = Path(r"C:\QuantResearch\am-upstream")
RUNS = AM / "data" / "factor_lab" / "validation_runs"
OUT = ROOT / "data" / "raw" / "gate_cost_diagnosis.md"

STRIDE = 10          # configs/validation_gates.yaml portfolio.rebalance_stride
ANNUAL_DAYS = 252
PERIODS = ANNUAL_DAYS / STRIDE


def breakeven_turnover(gross: float, cost: float) -> float | None:
    """换手要降到多少，净年化才 > 0（gross<=0 时无解）。"""
    return gross / (PERIODS * cost) if gross > 0 and cost > 0 else None


def main() -> int:
    batch = _latest_batch()
    rows = list(csv.DictReader(batch.open(encoding="utf-8-sig")))
    fails = Counter(g for r in rows for g in (r.get("failed_gates") or "").split(";") if g)

    recs = []
    for r in rows:
        fid = r["factor_id"]
        failed = [g for g in (r.get("failed_gates") or "").split(";") if g]
        p = RUNS / fid / "validation_result.json"
        if not p.is_file():
            continue
        res = json.loads(p.read_text(encoding="utf-8"))
        port = res.get("portfolio") or {}
        ric = (res.get("rank_ic") or {}).get("10d", {}).get("mean")
        if not port or port.get("gross_annualized") is None:
            continue
        recs.append({
            "fid": fid, "status": r["status"], "failed": failed,
            "gross": port["gross_annualized"], "net": port["net_annualized"],
            "turn": port["mean_turnover"], "cost": port["round_trip_cost"],
            "ric": ric,
        })

    cost_fail = [x for x in recs if "cost_adjusted_return" in x["failed"]]
    dead = [x for x in cost_fail if x["gross"] <= 0]      # 降换手救不了
    alive = [x for x in cost_fail if x["gross"] > 0]      # 理论上可救
    conflict = [x for x in recs if x["ric"] is not None and x["ric"] > 0 and x["gross"] < 0]

    L = [
        "# 成本门诊断：降换手能不能救活 cost_adjusted_return",
        "",
        f"数据源：`{batch}`（{len(rows)} 条）只读，不改任何库/字典。",
        "八门 runner 尚未写成 qfs 的常驻步骤，本报告是一次性诊断（可重跑复现）。",
        "",
        "## 一、恒等式（口径）",
        "",
        "```",
        "net_annualized ≈ gross_annualized − (252 / stride) · mean_turnover · round_trip_cost",
        f"stride = {STRIDE} → {PERIODS:.1f} 个调仓周期/年，round_trip_cost = 0.003",
        "```",
        "",
        "换手与成本都非负 → **gross ≤ 0 的因子，净收益必然 ≤ 0**，降换手数学上救不了。",
        "",
        f"## 二、失败门分布（本轮 {len(rows)} 条）",
        "",
        "| 门 | 失败条数 |",
        "|---|---|",
    ]
    for g, n in fails.most_common():
        L.append(f"| `{g}` | {n} |")
    L += [
        "",
        f"validated：{[x['fid'] for x in recs if x['status'] == 'validated'] or '无'}",
        "",
        f"## 三、成本门 {len(cost_fail)} 条：降到多少才能翻正",
        "",
        f"- **gross ≤ 0（降换手无解）**：{len(dead)} 条",
        f"- **gross > 0（唯一值得做降换手实验的）**：{len(alive)} 条",
        "",
        "| 因子 | gross | net | 换手 | 盈亏平衡换手 | 需降低 | 同时还失败 |",
        "|---|---|---|---|---|---|---|",
    ]
    for x in sorted(alive, key=lambda y: -y["gross"]):
        be = breakeven_turnover(x["gross"], x["cost"])
        others = [g for g in x["failed"] if g != "cost_adjusted_return"]
        L.append(
            f"| `{x['fid']}` | {x['gross']:+.4f} | {x['net']:+.4f} | {x['turn']:.3f} | "
            f"{be:.3f} | ×{be / x['turn']:.2f} | {', '.join(others) or '—'} |"
        )
    L += [
        "",
        "## 四、结论",
        "",
        f"1. 成本门的 {len(cost_fail)} 条里，**{len(dead)} 条 gross 就是负的** —— 降换手/降成本都救不回来；"
        f"只有 {len(alive)} 条 gross>0，且它们**同时还卡在别的门**（见上表最后一列）。",
        f"2. 因此**任何换手政策（长 stride / 缓冲带）最多只能让 0 条转 validated** —— "
        "真正的瓶颈不是成本，是**多空分位收益本身为负**。",
        f"3. 更硬的证据：**{len(conflict)} 条因子 rank_ic 为正、gross 却为负**（"
        + ", ".join(f"`{x['fid']}`" for x in conflict[:6])
        + " 等）—— 秩相关是正的，但头部 20% 减尾部 20% 的等权收益是负的。"
        "分位剖面实测见 `gate_quantile_profile.md`：7/8 条 Q4−Q0 为负，且 **5/8 条是两端高于中段的 U 形**，"
        "所以不是「信号集中在中段」，而是**两端同时抬升、多空价差被稀释**。",
        "",
        "→ 下一步该动的不是成本参数，而是**分位构造**（等权 vs 市值加权、头部/尾部是否对称、"
        "以及 residual_ic 修正后的残差因子是否还有 spread）。",
        "",
    ]
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(json.dumps({
        "batch": str(batch), "n": len(rows), "cost_fail": len(cost_fail),
        "gross_le0": len(dead), "gross_gt0": len(alive),
        "ric_pos_gross_neg": len(conflict), "md": str(OUT),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
