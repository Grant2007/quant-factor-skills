# -*- coding: utf-8 -*-
"""Build docs/factors.json for the static dashboard (mirrors agentmatrix factor-db payload)."""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List


def _load_strategy_block():
    """第 ⑧ 环（策略构建）的 payload 块。

    单独放 qfdb/strategy_data.py（只搬运 am 的产出）。这里用文件路径懒加载，
    避免本模块被以「单文件」方式 import 时（tests 里就是这么干的）找不到包。
    """
    import importlib.util

    path = Path(__file__).resolve().with_name("strategy_data.py")
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location("qfdb_strategy_data", str(path))
    if spec is None or spec.loader is None:
        return None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.build_strategy_block()


# 八门顺序（与 am configs/validation_gates.yaml 的 gates.order 一致，用于页面固定列序）
GATE_ORDER = ["coverage", "rank_ic", "oos_seal", "style_r2", "residual_ic",
              "cost_adjusted_return", "dd_vol_ratio", "parameter_perturbation"]

GATE_CN = {
    "coverage": "覆盖度",
    "rank_ic": "IC 显著性",
    "oos_seal": "样本外封存",
    "style_r2": "风格解释度",
    "residual_ic": "残差 IC",
    "cost_adjusted_return": "成本后收益",
    "dd_vol_ratio": "回撤/波动比",
    "parameter_perturbation": "参数扰动",
}


def gate_summary(items: List[Dict[str, Any]]) -> Dict[str, Any]:
    """八门实测的汇总（页头 KPI + 每门失败次数）。只统计真的跑过的那些。"""
    gated = [i for i in items if i.get("gate")]
    status = Counter(i["gate"]["status"] for i in gated)
    failed = Counter(f for i in gated for f in (i["gate"].get("failed_gates") or []))
    in_panel = [i for i in items if i.get("std_in_panel") is True]
    pending = [i["name"] for i in in_panel if not i.get("gate")]
    return {
        "n_gated": len(gated),
        "n_validated": status.get("validated", 0),
        "n_rejected": status.get("rejected", 0),
        "n_in_panel": len(in_panel),
        "n_pending": len(pending),
        "pending_names": pending,
        "order": GATE_ORDER,
        "gate_cn": GATE_CN,
        "failed_freq": dict(failed),
        "sources": sorted({i["gate"].get("source") for i in gated if i["gate"].get("source")}),
    }


def _pool_row(i: Dict[str, Any]) -> Dict[str, Any]:
    """合格因子池的一行：只搬字段，不做任何再加工/重算。"""
    g = i["gate"]
    return {
        "name": i["name"],
        "category": i["category"],
        "frequency": i["frequency"],
        "std_formula": i.get("std_formula"),
        "std_fields": i.get("std_fields") or [],
        "direction_used": g.get("direction_used"),
        "direction_declared": g.get("direction_declared"),
        "rank_ic_mean": g.get("rank_ic_mean"),
        "rank_ic_t": g.get("rank_ic_t"),
        "net_annualized": g.get("net_annualized"),
        "style_r2": g.get("style_r2"),
        "retention": g.get("retention"),
        "coverage": g.get("coverage"),
        "train_rank_ic": g.get("train_rank_ic"),
        "failed_gates": g.get("failed_gates") or [],
        "frozen_version": i.get("frozen_version"),
        "record_sha256": i.get("record_sha256"),
        "frozen_file": i.get("frozen_file"),
        "score_final": i.get("score_final"),
        "source_title": i.get("source_title"),
        "source_url": i.get("source_url"),
    }


def build_pool(items: List[Dict[str, Any]]) -> Dict[str, Any]:
    """合格因子池 = 八门全过（status=validated）的因子，可直接作为策略基础。

    另有 `near_pass`：只差 1 门的（候补梯队，仅供复审，不算入池）。
    排序：先按累计 IC t 值（越大越强），再按名字，保证每次导出顺序稳定。
    """
    gated = [i for i in items if i.get("gate")]
    ok = [i for i in gated if i["gate"]["status"] == "validated"]
    near = [i for i in gated if len(i["gate"].get("failed_gates") or []) == 1]
    key = lambda i: (-(i["gate"].get("rank_ic_t") or 0), i["name"])
    return {
        "rule": "八门（8 道验证关）全部通过 = status validated；指标全部由我们用面板真数据重算",
        "n": len(ok),
        "entries": [_pool_row(i) for i in sorted(ok, key=key)],
        "near_pass": [_pool_row(i) for i in sorted(near, key=key)],
        "n_near_pass": len(near),
    }


def gate_block(rec: Dict[str, Any]) -> Dict[str, Any] | None:
    """八门实测块（我们自己用面板真数据跑出来的，不是论文自报）。None = 还没跑。"""
    gv = rec.get("gate_validation")
    if not isinstance(gv, dict) or not gv:
        return None
    return {
        "status": gv.get("status"),
        "failed_gates": gv.get("failed_gates") or [],
        "rank_ic_mean": gv.get("rank_ic_mean"),
        "rank_ic_t": gv.get("rank_ic_t"),
        "net_annualized": gv.get("net_annualized"),
        "style_r2": gv.get("style_r2"),
        "retention": gv.get("retention"),
        "coverage": gv.get("coverage"),
        "direction_used": gv.get("direction_used"),
        "direction_declared": gv.get("direction_declared"),
        "train_rank_ic": gv.get("train_rank_ic"),
        "source": gv.get("source"),
    }


def build_payload(records: List[Dict[str, Any]], stats: Dict[str, Any], out_path: Path,
                  papers: List[Dict[str, Any]] | None = None) -> Dict[str, Any]:
    items: List[Dict[str, Any]] = []
    for r in records:
        fv = r.get("formula_versions", [{}])[0]
        m = r.get("reported_metrics", {})
        items.append({
            "id": r.get("_id"),
            "name": r["factor_name"],
            "category": r["category"],
            "hypothesis_tag": r.get("hypothesis_tag"),
            "source_type": r.get("source_type"),
            # 2026-12-22 张老师反馈：文献命中类型（因子挖掘/复现/观市/方法论…）
            "hit_type": r.get("hit_type"),
            "hit_type_reason": r.get("hit_type_reason"),
            "is_factor_research": r.get("is_factor_research"),
            "direction": r.get("direction"),
            "direction_basis": r.get("direction_basis"),
            "calc_expr": r.get("calc_expr"),
            "raw_formula": fv.get("raw_formula"),
            "normalized_formula": fv.get("normalized_formula"),
            "definition": r.get("definition"),
            "financial_logic": r.get("financial_logic"),
            "variables": r.get("variables", []),
            "frequency": r.get("frequency"),
            "market": r.get("market"),
            "sample_period": r.get("sample_period"),
            "source_title": r.get("source_title"),
            "source_url": r.get("source_url"),
            "authors_institution": r.get("authors_institution"),
            "evidence_tier": r.get("evidence_tier"),
            "evidence_level": r.get("evidence_level"),
            "access_status": r.get("access_status"),
            "screening_status": r.get("screening_status"),
            # 容纳性优先：rejected 也进字典，但只算「仅结构化收录」，不参与候选升级
            "dict_tier": "dictionary_only" if r.get("screening_status") == "rejected" else "candidate",
            "review_reasons": r.get("needs_human_review_reasons", []),
            "open_issues": r.get("open_issues", []),
            "metrics": {
                "ic_mean": m.get("ic_mean"),
                "rank_ic_mean": m.get("rank_ic_mean"),
                "icir": m.get("icir"),
                "t_stat": m.get("t_stat"),
                "ls_return": m.get("long_short_annual_return"),
                "quote": m.get("source_quote"),
            },
            "reproducibility": r.get("reproducibility_eval", {}).get("score_100"),
            "research_quality": r.get("research_quality_eval", {}).get("score_100"),
            # factor_scorer 桥接层（scripts/score_dict.py）写回的三项
            "score_grade": r.get("score_grade"),
            "score_final": r.get("score_final"),
            "score_completeness": r.get("score_evidence_completeness"),
            # 打分降级为「复核优先级」后的排序键（P1..P4），不做准入闸
            "review_priority": r.get("review_priority"),
            # 2026-12-22 标准化产物（scripts/normalize_calc_expr.py + config/field_map.yaml）
            "std_status": r.get("std_status"),
            "std_in_panel": r.get("std_in_panel"),
            "std_fields": r.get("std_fields") or [],
            "std_formula": r.get("std_formula"),
            # 2026-12-22 ⑥ 正式入库：冻结版本 / 冻结时间 / 记录 sha（来自 factors/LINEAGE.json）
            "frozen_version": r.get("frozen_version"),
            "frozen_at": r.get("frozen_at"),
            "record_sha256": r.get("record_sha256"),
            "frozen_file": r.get("frozen_file"),
            # 2026-12-24 十五期：reference_only 的副本指向的正本（None = 不是重复副本）
            "duplicate_of": r.get("duplicate_of"),
            # 2026-12-24 二十期：八门实测块（我们自己用面板真数据重算，和上面 metrics 的论文自报值分开）
            "gate": gate_block(r),
        })

    payload = {
        "generated_at": None,
        "dictionary": {
            "total": len(items),
            "categories": dict(Counter(i["category"] for i in items)),
            "statuses": dict(Counter(i["screening_status"] for i in items)),
            # 容纳性分级：candidate = 有可核对指标；dictionary_only = 仅结构化收录（rejected）
            "dict_tiers": dict(Counter(i["dict_tier"] for i in items)),
            "evidence_tiers": dict(Counter(i["evidence_tier"] for i in items)),
            "frequencies": dict(Counter(i["frequency"] for i in items)),
            "markets": dict(Counter(i["market"] for i in items)),
            "evidence_levels": dict(Counter(i["evidence_level"] for i in items)),
            "source_types": dict(Counter(i["source_type"] for i in items)),
            # 2026-12-22 张老师反馈：命中类型分布（因子挖掘/复现 vs 观市/行业/方法论）
            "hit_types": dict(Counter(i.get("hit_type") or "-" for i in items)),
            "factor_research": sum(1 for i in items if i.get("is_factor_research")),
        },
        "factors": items,
        "papers": papers or [],
        "stats": stats,
        "gates": gate_summary(items),
        "pool": build_pool(items),
        # 2026-12-24 二十一期（第 ⑧ 环）：合格池拼成 top-N 策略的回测结果（只搬运 am 的产出）
        "strategy": _load_strategy_block(),
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    return payload
