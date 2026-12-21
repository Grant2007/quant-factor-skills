# -*- coding: utf-8 -*-
"""Factor record builder: turn a hand/AI-extracted fact sheet into a v2.5-compliant record.

Key rule from the internal docs (v2.5 cal_expr): one factor = one record, one calculation
definition in a single `calc_expr` field carrying window / unit / missing-value rules.
"""
from __future__ import annotations

import hashlib
import re
from typing import Any, Dict, List

SCHEMA_FREQ = {
    "日频": "日频",
    "周频": "周频",
    "月频": "月频",
    "季频": "季频",
}


def slug(name: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "_", name).strip("_").lower()
    return s or "factor"


def fingerprint(name: str, calc_expr: str) -> str:
    h = hashlib.sha256()
    h.update((name + "||" + calc_expr).encode("utf-8"))
    return h.hexdigest()[:16]


def make_record(
    *,
    factor_name: str,
    category: str,
    calc_expr: str,
    normalized_formula: str,
    raw_formula: str,
    definition: str,
    financial_logic: str,
    hypothesis_tag: str,
    source_title: str,
    authors_institution: str,
    source_url: str,
    source_page_table: str,
    variables: List[Dict[str, str]],
    required_data: List[Dict[str, str]],
    frequency: str = "日频",
    market: str = "A股",
    sample_period: str = "",
    reported_metrics: Dict[str, Any] | None = None,
    access_status: str = "open_fulltext",
    evidence_level: str = "full_text",
    source_type: str = "高校论文",
    reusability: str = "待人工评估：公式/口径见 definition，需按本地数据映射确认后再打分",
    periodicity: str = "待人工评估：论文样本期与周期稳定性见 sample_period，未报告子期间IC",
    capacity: str = "待人工评估：未见换手率/容量披露，需人工核查交易成本敏感性",
    rep_score: float | None = None,
    rq_score: float | None = None,
    direction: str = "positive",
    direction_basis: str = "",
    version_label: str = "paper_definition",
    screening_status: str = "needs_human_review",
    needs_human_review_reasons: List[str] | None = None,
    open_issues: List[str] | None = None,
    extra: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    rec: Dict[str, Any] = {
        "factor_name": factor_name,
        "category": category,
        "hypothesis_tag": hypothesis_tag,
        "source_type": source_type,
        "source_title": source_title,
        "authors_institution": authors_institution,
        "source_url": source_url,
        "access_status": access_status,
        "evidence_level": evidence_level,
        "financial_logic": financial_logic,
        "definition": definition,
        "calc_expr": calc_expr,
        "direction": direction,
        "direction_basis": direction_basis,
        "formula_versions": [
            {
                "version_label": version_label,
                "raw_formula": raw_formula,
                "normalized_formula": normalized_formula,
                "source_page_table": source_page_table,
            }
        ],
        "variables": variables,
        "required_data": required_data,
        "frequency": frequency,
        "market": market,
        "sample_period": sample_period,
        "reported_metrics": reported_metrics or {"is_author_claimed": True},
        "factor_intrinsic_eval": {
            "reusability": reusability,
            "periodicity_and_stability": periodicity,
            "capacity_and_tradability": capacity,
        },
        "reproducibility_eval": {"score_100": rep_score, "summary": "待 factor_scorer 打分（本轮以 validator 达标为准）"},
        "research_quality_eval": {"score_100": rq_score, "summary": "待 factor_scorer 打分（本轮以 validator 达标为准）"},
        "screening_status": screening_status,
        "needs_human_review_reasons": needs_human_review_reasons or [],
        "open_issues": open_issues or [],
    }
    m = rec["reported_metrics"]
    scope = m.get("metric_scope")  # single_factor | pooled_univariate | model_level | single_indicator_strategy
    if scope == "model_level":
        rec["evidence_tier"] = "model_level_only"
    elif scope == "single_indicator_strategy" or m.get("long_short_annual_return") is not None:
        rec["evidence_tier"] = "single_factor_portfolio"
    elif m.get("ic_mean") is not None or m.get("rank_ic_mean") is not None:
        rec["evidence_tier"] = "single_factor_metric"
    else:
        rec["evidence_tier"] = "model_level_only"

    if extra:
        rec.update(extra)
    rec["_fingerprint"] = fingerprint(factor_name, calc_expr)
    return rec
