# -*- coding: utf-8 -*-
"""Exporters: (1) 因子字典_候选.csv  (2) FactorLab-ready JSON  (3) dashboard data."""
from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any, Dict, List

DICT_COLUMNS = [
    "factor_name", "category", "factor_direction", "direction_basis", "hypothesis_tag", "formula_raw",
    "formula_normalized", "variables", "required_data", "frequency", "market",
    "sample_period", "source_type", "source_title", "source_url", "evidence_level",
    # 2026-12-22 张老师反馈：命中类型（因子挖掘/复现/观市/行业/方法…），下游只看因子类
    "hit_type", "is_factor_research",
    "screening_status", "needs_human_review", "review_reasons", "open_issues",
    # 2026-12-22 复核优先级（validator 产出，按 composite 分档；占位符强制 P4）。
    # 加进导出：这轮「稍微放宽」正是调它，导出侧要看得见。
    "review_priority",
    # 2026-12-22 标准化：中文变量 -> ASCII 字段名（config/field_map.yaml 的产物）
    "std_status", "std_in_panel", "std_fields", "std_formula",
    # 2026-12-22 ⑥ 正式入库：冻结版本 / 冻结时间 / 记录 sha（来自 factors/LINEAGE.json）
    "frozen_version", "frozen_at", "record_sha256", "frozen_file",
    # 2026-12-24 十五期：reference_only 的行要看得见它重复了谁（否则状态无解释）
    "duplicate_of",
]

FACTORLAB_COLUMNS = [
    "factor_name", "calc_expr", "category", "frequency", "market", "direction",
    "universe", "winsorize", "neutralize", "rebalance_days", "label_horizon",
    "source_title", "source_url", "screening_status",
]


def _flat_i18n(obj: Any) -> str:
    if obj is None:
        return ""
    if isinstance(obj, str):
        return obj
    if isinstance(obj, list):
        return "; ".join(str(x) for x in obj)
    return json.dumps(obj, ensure_ascii=False)


def _direction(rec: Dict[str, Any]) -> str:
    """Explicit per-record direction wins; the text heuristic is only a fallback."""
    if rec.get("direction") in ("positive", "negative"):
        return rec["direction"]
    txt = (rec.get("financial_logic", "") + rec.get("definition", ""))
    neg = ("越低" in txt and "越高" in txt) or "越低" in txt
    if "越大代表越低" in txt or txt.strip().startswith("低") or "负向" in txt:
        return "negative"
    if "越大" in txt and "越低" in txt:
        return "negative"
    return "positive"


def export_dict_csv(records: List[Dict[str, Any]], path: Path) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(DICT_COLUMNS)
        for r in records:
            fv = r.get("formula_versions", [{}])[0]
            w.writerow([
                r["factor_name"], r["category"], _direction(r), r.get("direction_basis"),
                r.get("hypothesis_tag"),
                fv.get("raw_formula"), fv.get("normalized_formula"),
                _flat_i18n([v.get("symbol", "") + "=" + v.get("meaning", "") for v in r.get("variables", [])]),
                _flat_i18n([d.get("field") for d in r.get("required_data", [])]),
                r.get("frequency"), r.get("market"), r.get("sample_period"),
                r.get("source_type"), r.get("source_title"), r.get("source_url"),
                r.get("evidence_level"),
                r.get("hit_type"), ("Y" if r.get("is_factor_research") else "N"),
                r.get("screening_status"),
                "Y" if r.get("needs_human_review_reasons") else "N",
                _flat_i18n(r.get("needs_human_review_reasons")),
                _flat_i18n(r.get("open_issues")),
                r.get("review_priority"),
                r.get("std_status"), r.get("std_in_panel"),
                _flat_i18n(r.get("std_fields")), r.get("std_formula"),
                # ⑥ 正式入库：冻结信息由 export_all 从 factors/LINEAGE.json 合并进来
                r.get("frozen_version"), r.get("frozen_at"),
                r.get("record_sha256"), r.get("frozen_file"),
                r.get("duplicate_of") or "",
            ])
    return len(records)


def export_factorlab(records: List[Dict[str, Any]], path: Path) -> int:
    """A-share mid/low-freq FactorLab input package (one row per reproducible factor)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for r in records:
        rows.append({
            "factor_name": r["factor_name"],
            "calc_expr": r.get("calc_expr") or r.get("formula_versions", [{}])[0].get("normalized_formula"),
            # 2026-12-22 标准化产物：下游 formula_lab 需要 ASCII 字段名
            "std_formula": r.get("std_formula"),
            "std_fields": r.get("std_fields") or [],
            "std_status": r.get("std_status"),
            "std_in_panel": r.get("std_in_panel"),
            # ⑥ 正式入库：冻结版本信息（来自 factors/LINEAGE.json）
            "frozen_version": r.get("frozen_version"),
            "frozen_at": r.get("frozen_at"),
            "record_sha256": r.get("record_sha256"),
            "frozen_file": r.get("frozen_file"),
            "category": r.get("category"),
            "frequency": r.get("frequency"),
            "market": r.get("market"),
            "direction": _direction(r),
            "universe": "A股全市场（剔除ST/停牌/上市<60日）",
            "winsorize": "cross_sectional_mad_3sigma_daily",
            "neutralize": "industry+size（申万一级 + log流通市值）",
            "rebalance_days": 20,
            "label_horizon": 20,
            "source_title": r.get("source_title"),
            "source_url": r.get("source_url"),
            "hit_type": r.get("hit_type"),
            "is_factor_research": r.get("is_factor_research"),
            "screening_status": r.get("screening_status"),
            # 2026-12-24 十五期：reference_only 的副本指向的正本（空 = 不是重复副本）
            "duplicate_of": r.get("duplicate_of") or "",
        })
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    return len(rows)
