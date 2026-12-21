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
    "screening_status", "needs_human_review", "review_reasons", "open_issues",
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
                r.get("evidence_level"), r.get("screening_status"),
                "Y" if r.get("needs_human_review_reasons") else "N",
                _flat_i18n(r.get("needs_human_review_reasons")),
                _flat_i18n(r.get("open_issues")),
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
            "screening_status": r.get("screening_status"),
        })
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    return len(rows)
