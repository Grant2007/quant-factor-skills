# -*- coding: utf-8 -*-
"""把 am-upstream 第 ⑧ 环（策略构建）的产出搬到看板 payload。

真源：`C:\\QuantResearch\\am-upstream\\runtime\\l2\\strategy_run\\strategy_brief.json`
（由 `scripts/build_strategy_from_pool.py` 生成；本模块**只搬运、不重算、不改口径**）。

为什么要单独一个模块：看板此前只到「因子」这一层（字典 → 八门 → 合格池），
「合格池拼成策略之后到底赚不赚钱」在看板上一格都看不到。缺了这一步，
「合格」和「能用」之间那段就没有任何证据。
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

STRATEGY_BRIEF = Path(
    r"C:\QuantResearch\am-upstream\runtime\l2\strategy_run\strategy_brief.json"
)

SIGNAL_LABELS = {
    "composite_validated_pool": "合格池合成（八门全过的那些）",
    "composite_pool": "全池合成（合格池 + 只差一门的候补）",
    "composite_icir": "按训练期 ICIR 加权合成",
    "composite_icir_dedup": "ICIR 加权 + 去重合成（顶部信号）",
    "composite_icir_top3": "去重后 ICIR 前 3 名等权",
}

METRIC_KEYS = (
    "observations", "annualized_return", "benchmark_annualized", "annualized_excess",
    "volatility", "max_drawdown", "sharpe", "calmar", "information_ratio",
    "win_rate", "mean_turnover", "rebalances", "start_date", "end_date",
)


def _segment(block: Dict[str, Any]) -> Dict[str, Any]:
    return {k: block.get(k) for k in METRIC_KEYS}


def build_strategy_block(path: Path | str | None = None) -> Dict[str, Any] | None:
    """读 strategy_brief.json → 看板用的 `strategy` 块；文件不存在则返回 None。"""
    target = Path(path) if path else STRATEGY_BRIEF
    if not target.is_file():
        return None
    try:
        brief = json.loads(target.read_text(encoding="utf-8"))
    except Exception:
        return None
    signals = []
    for item in brief.get("signals") or []:
        name = item.get("name")
        signals.append(
            {
                "name": name,
                "label": SIGNAL_LABELS.get(name, name),
                "kind": item.get("kind"),
                "members": item.get("members") or [],
                "in_validated_pool": bool(item.get("in_validated_pool")),
                "failed_gates": item.get("failed_gates") or [],
                "direction_used": item.get("direction_used"),
                "gate_net_annualized": item.get("gate_net_annualized"),
                "weights": item.get("weights") or {},
                "weight_rule": item.get("weight_rule"),
                "dropped_duplicates": item.get("dropped_duplicates") or [],
                "full": _segment(item.get("full") or {}),
                "oos": _segment(item.get("oos") or {}),
                "yearly": item.get("yearly") or [],
            }
        )
    headline = brief.get("headline_signal")
    curve = brief.get("nav_curve") or []
    return {
        "headline_signal": headline,
        "headline_label": SIGNAL_LABELS.get(headline, headline),
        "top_n": brief.get("top_n"),
        "stride": brief.get("stride"),
        "round_trip_total": brief.get("round_trip_total"),
        "segment_definition": brief.get("segment_definition") or {},
        "universe": brief.get("universe") or {},
        "cost": brief.get("cost") or {},
        "notes": brief.get("notes") or [],
        "signals": signals,
        "nav_curve": curve,
        "source_file": str(target),
    }
