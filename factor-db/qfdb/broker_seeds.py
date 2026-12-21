# -*- coding: utf-8 -*-
"""broker_seeds.py — 券商金工研报 → v2.5 标准记录（prose 级 + 已知公式线索）。

原则（沿用前两轮）：
  * 只写慧博公开摘要/详情页真的出现的内容，不补脑补。
  * 摘要给了公式的（如市销率 = 总市值/营业收入TTM）→ 写入 calc_expr，evidence 仍 prose。
  * 摘要没给公式的 → calc_expr 写「待公式」+ 明确符号约定 + open_issues 记录。
  * 只用摘要里出现的真实指标，不生成数字。
"""
from __future__ import annotations

import re
from typing import Any, Dict, List

from .records import fingerprint

CAT_BY_KW = [
    (("股息", "红利", "分红"), "估值因子"),
    (("市销率", "PS", "PE", "PB", "估值", "账面价值"), "估值因子"),
    (("动量", "反转", "量价", "K线", "价格状态", "趋势"), "动量与反转因子"),
    (("低波", "波动率", "波动"), "低波动因子"),
    (("情绪", "拥挤", "换手", "流动性", "微观结构"), "特色因子"),
    (("盈利", "质量", "超预期", "分析师", "财务科目", "基本面"), "盈利质量因子"),
    (("成长", "增速", "景气"), "成长因子"),
]


def pick_category(text: str) -> str:
    for kws, cat in CAT_BY_KW:
        if any(k in text for k in kws):
            return cat
    return "特色因子"


def tier_from_metrics(m: Dict[str, Any]) -> str:
    """与 records.make_record 同口径：按 reported_metrics 判 evidence_tier。"""
    scope = m.get("metric_scope")
    if scope == "model_level":
        return "model_level_only"
    if scope == "single_indicator_strategy" or m.get("long_short_annual_return") is not None:
        return "single_factor_portfolio"
    if m.get("ic_mean") is not None or m.get("rank_ic_mean") is not None:
        return "single_factor_metric"
    return "model_level_only"


def base_record(
    *, factor_name: str, cand: Dict[str, Any], abstract: str, calc_expr: str,
    category: str, direction: str = "positive", direction_basis: str = "",
    source_page: str = "", definition_extra: str = "",
    variables: List[Dict[str, str]] | None = None,
    required_data: List[Dict[str, str]] | None = None,
    formula: str = "", formula_norm: str = "",
) -> Dict[str, Any]:
    title = cand["title"]
    rec = {
        "factor_name": factor_name,
        "category": category,
        "hypothesis_tag": "券商研报-" + category.replace("因子", ""),
        "source_type": "券商研报",
        "source_title": title,
        "authors_institution": f"{cand.get('org','')} {cand.get('author','')}".strip(),
        "source_url": cand.get("url", ""),
        "access_status": "public_prose_archive",
        "evidence_level": "prose_archive",
        "financial_logic": abstract[:300],
        "definition": (definition_extra or abstract)[:400],
        "calc_expr": calc_expr,
        "direction": direction,
        "direction_basis": direction_basis,
        "formula_versions": [{
            "version_label": "broker_public_abstract",
            "raw_formula": formula or f"摘要未给出算式（原文：{title}，需取 PDF 正文）",
            "normalized_formula": formula_norm or formula or f"待公式：{factor_name}（摘要仅给方向性结论）",
            "source_page_table": source_page or f"慧博摘要（{cand.get('date','')}，{cand.get('pages','?')}页）",
        }],
        "variables": variables or [{"symbol": "N/A", "meaning": "摘要未给变量表，需查原文"}],
        "required_data": required_data or [{"name": "A股日频行情/财务（待映射）", "pit": "待确认"}],
        "frequency": "日频",
        "market": "A股",
        "sample_period": "摘要未披露（需查原文）",
        "reported_metrics": {"is_author_claimed": True, "metric_scope": "model_level",
                             "source_evidence": "abstract"},
        "factor_intrinsic_eval": {
            "reusability": "待人工评估：券商公开摘要未给公式，需原文确认计算口径",
            "periodicity_and_stability": "待人工评估：摘要仅当期绩效，无子期间 IC 序列",
            "capacity_and_tradability": "待人工评估：摘要未披露换手/容量",
        },
        "reproducibility_eval": {"score_100": None, "summary": "待 factor_scorer 打分"},
        "research_quality_eval": {"score_100": None, "summary": "待 factor_scorer 打分"},
        "screening_status": "needs_human_review",
        "needs_human_review_reasons": ["公开摘要无完整公式", "证据为 prose 级（慧博公开摘要/详情页）"],
        "open_issues": ["公式/变量表需原文确认（慧博 PDF 需登录）"],
        "_fingerprint": fingerprint(factor_name, calc_expr),
    }
    rec["evidence_tier"] = tier_from_metrics(rec["reported_metrics"])
    return rec
