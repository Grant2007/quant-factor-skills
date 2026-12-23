# -*- coding: utf-8 -*-
"""Build docs/factors.json for the static dashboard (mirrors agentmatrix factor-db payload)."""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List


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
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    return payload
