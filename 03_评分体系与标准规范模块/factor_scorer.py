#!/usr/bin/env python3
"""
可配置文献与因子优先级评分器 (v2.3)
核心升级：
1. 重心在因子本身：可复现+可复用(60%) + 周期稳定性/容量/偏差控制/机构动态生态(40%)。
2. 机构生态分（仅占总分 6%，防本末倒置）拆分为：
   - 统一口径学科基准分 (25%)
   - 近3年发展加速度 (35%)：排名跃升斜率 + 加速度（支持黑马机构反超停滞名校）
   - 量化人才/校友密度 (25%)
   - 团队连续性/开源文化 (15%)
3. 缺失项绝不编造或打 0 分，标记「证据不足」并按已核实权重归一化。
"""
import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml


def load_yaml(path: Path) -> Dict[str, Any]:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def load_json(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def route_discipline(text_blob: str, config: Dict[str, Any]) -> Tuple[str, str, List[str], List[str]]:
    lower_text = text_blob.lower()
    routing = config.get("discipline_routing", {})
    best_key = "finance_econ"
    best_hits = -1
    for key, spec in routing.items():
        hits = sum(1 for kw in spec.get("keywords", []) if kw.lower() in lower_text)
        if hits > best_hits:
            best_hits = hits
            best_key = key
    spec = routing[best_key]
    return (
        best_key,
        spec["label"],
        spec.get("primary_rank_sources", []),
        spec.get("adjacent_rank_sources", []),
    )


def map_percentile_to_10(rank: int, rank_source: str, config: Dict[str, Any]) -> Tuple[float, float]:
    uni_size = float(config.get("qs_subject_universe_size", {}).get(rank_source, 500))
    pct = rank / max(uni_size, 1.0)
    tiers = config["percentile_to_score_10"]
    if pct <= 0.05:
        score = tiers["top_5_pct"]
    elif pct <= 0.10:
        score = tiers["top_10_pct"]
    elif pct <= 0.20:
        score = tiers["top_20_pct"]
    elif pct <= 0.40:
        score = tiers["top_40_pct"]
    else:
        score = tiers["beyond_40_pct"]
    return score, round(pct * 100, 1)


def compute_rank_velocity_10(history: Optional[List[int]]) -> Optional[float]:
    """
    根据近 3 年排名序列 [r_{t-2}, r_{t-1}, r_t] 计算发展加速度得分 (0-10)。
    名次数字越小越好：跃升幅度越大且最近一年仍在加速进步者得分最高（可超过起点高但停滞的机构）。
    """
    if not history or len(history) < 2:
        return None
    total_gain = history[0] - history[-1]       # 正值表示名次上升
    recent_gain = history[-2] - history[-1]     # 最近一年进步幅度
    rel_gain = total_gain / max(history[0], 1)

    base = 6.0  # 持平基准分
    if total_gain > 0:
        # 相对进步幅度 + 最近一年加速奖励
        accel_bonus = 1.0 if (len(history) >= 3 and recent_gain >= (history[0] - history[1])) else 0.3
        score = base + min(3.5, rel_gain * 12.0) + accel_bonus
    elif total_gain == 0:
        score = 5.5  # 停滞略低于稳步上升者
    else:
        score = max(2.0, base + max(-3.5, rel_gain * 10.0))
    return round(min(10.0, score), 2)


def compute_weighted_dimension(
    scores_10: Dict[str, Optional[float]],
    subweights: Dict[str, float],
    mode: str,
) -> Tuple[Optional[float], float, List[str]]:
    missing: List[str] = []
    verified_weight = 0.0
    weighted_sum = 0.0

    for k, w in subweights.items():
        val = scores_10.get(k)
        if val is None:
            missing.append(k)
            if mode == "strict_zero":
                verified_weight += w
        else:
            weighted_sum += float(val) * 10.0 * w
            verified_weight += w

    if verified_weight == 0:
        return None, 0.0, missing

    if mode == "renormalize_and_flag":
        return round(weighted_sum / verified_weight, 2), round(verified_weight, 3), missing
    return round(weighted_sum, 2), round(verified_weight, 3), missing


def lookup_institution_ecosystem_10(
    institution: str,
    source_type: str,
    primary_sources: List[str],
    adjacent_sources: List[str],
    cache: Dict[str, Any],
    config: Dict[str, Any],
) -> Tuple[Optional[float], str, Dict[str, Any]]:
    if not institution:
        return None, "未提供机构名称（证据不足）", {}

    eco_weights = config.get("institution_ecosystem_weights", {})
    inst_lower = institution.lower()

    if source_type == "券商研报":
        for broker, info in cache.get("brokers_quant_teams", {}).items():
            names = [broker] + info.get("aliases", [])
            if any(n.lower() in inst_lower or inst_lower in n.lower() for n in names):
                sub_10 = {
                    "discipline_baseline": info.get("tier_score_10"),
                    "growth_velocity": info.get("velocity_10"),
                    "quant_talent_density": info.get("quant_talent_density_10"),
                    "continuity_and_open_culture": info.get("continuity_10"),
                }
                sc_100, comp, miss = compute_weighted_dimension(sub_10, eco_weights, "renormalize_and_flag")
                sc_10 = round(sc_100 / 10.0, 2) if sc_100 is not None else None
                return sc_10, f"券商生态匹配: {broker} ({info.get('note', '')})", {"sub_scores_10": sub_10, "missing": miss}
        return None, f"未在券商生态缓存中核实: {institution}（证据不足）", {}

    discount = float(config.get("adjacent_discipline_discount", 0.85))
    for uni, info in cache.get("universities", {}).items():
        names = [uni] + info.get("aliases", [])
        if any(n.lower() in inst_lower or inst_lower in n.lower() for n in names):
            matched_rs = None
            baseline_10 = None
            note_prefix = ""

            for rs in primary_sources:
                if info.get(rs) is not None:
                    rank_val = int(info[rs])
                    baseline_10, pct = map_percentile_to_10(rank_val, rs, config)
                    matched_rs = rs
                    note_prefix = f"主学科 {rs} 第{rank_val}名(前{pct}%)"
                    break

            if baseline_10 is None:
                for rs in adjacent_sources:
                    if info.get(rs) is not None:
                        rank_val = int(info[rs])
                        raw_10, pct = map_percentile_to_10(rank_val, rs, config)
                        baseline_10 = round(raw_10 * discount, 2)
                        matched_rs = rs
                        note_prefix = f"相邻学科回退 {rs} 第{rank_val}名(前{pct}%, ×{discount})"
                        break

            hist = info.get("rank_history_3yr", {}).get(matched_rs) if matched_rs else None
            velocity_10 = compute_rank_velocity_10(hist)

            sub_10 = {
                "discipline_baseline": baseline_10,
                "growth_velocity": velocity_10,
                "quant_talent_density": info.get("quant_talent_density_10"),
                "continuity_and_open_culture": info.get("open_culture_10"),
            }
            sc_100, comp, miss = compute_weighted_dimension(sub_10, eco_weights, "renormalize_and_flag")
            if sc_100 is None:
                return None, f"找到 {uni}，但目标学科、轨迹与人才数据均缺失（证据不足）", {}
            sc_10 = round(sc_100 / 10.0, 2)
            return sc_10, f"高校生态匹配({uni}): {note_prefix}", {"sub_scores_10": sub_10, "missing": miss}

    return None, f"机构 {institution} 未在静态缓存中核实（证据不足，不予虚构）", {}


def score_candidate(item: Dict[str, Any], config: Dict[str, Any], cache: Dict[str, Any]) -> Dict[str, Any]:
    mode = config.get("missing_data_policy", {}).get("mode", "renormalize_and_flag")
    min_comp = float(config.get("missing_data_policy", {}).get("min_evidence_completeness", 0.55))

    text_blob = " ".join([
        str(item.get("title", "")),
        str(item.get("abstract", "")),
        str(item.get("category", "")),
        str(item.get("financial_logic", "")),
    ])
    disc_key, disc_label, primary_rs, adjacent_rs = route_discipline(text_blob, config)

    rq_inputs = dict(item.get("research_quality_inputs", {}))
    eco_detail: Dict[str, Any] = {}
    rank_note = "已由外部核实提供"
    if rq_inputs.get("institution_ecosystem") is None:
        auto_score, rank_note, eco_detail = lookup_institution_ecosystem_10(
            item.get("institution", ""),
            item.get("source_type", "高校论文"),
            primary_rs,
            adjacent_rs,
            cache,
            config,
        )
        rq_inputs["institution_ecosystem"] = auto_score

    rep_inputs = dict(item.get("reproducibility_inputs", {}))

    rep_score, rep_comp, rep_missing = compute_weighted_dimension(
        rep_inputs, config["reproducibility_subweights"], mode
    )
    rq_score, rq_comp, rq_missing = compute_weighted_dimension(
        rq_inputs, config["research_quality_subweights"], mode
    )

    dim_w = config["dimension_weights"]
    total_weight = 0.0
    total_sum = 0.0
    if rep_score is not None:
        total_sum += rep_score * dim_w["reproducibility"]
        total_weight += dim_w["reproducibility"]
    if rq_score is not None:
        total_sum += rq_score * dim_w["research_quality"]
        total_weight += dim_w["research_quality"]

    overall_completeness = round(
        rep_comp * dim_w["reproducibility"] + rq_comp * dim_w["research_quality"], 3
    )

    base_score = round(total_sum / total_weight, 2) if total_weight > 0 else None

    adj = config.get("domain_adjustments", {})
    adjustments_applied: List[str] = []
    final_score = base_score
    if final_score is not None:
        if item.get("is_a_share_empirical"):
            final_score += adj.get("a_share_empirical_bonus", 0.0)
            adjustments_applied.append(f"+{adj.get('a_share_empirical_bonus', 0.0)} (A股本土实证)")
        if item.get("is_mid_low_frequency"):
            final_score += adj.get("mid_low_freq_confirmed_bonus", 0.0)
            adjustments_applied.append(f"+{adj.get('mid_low_freq_confirmed_bonus', 0.0)} (中低频可落地)")
        if item.get("is_high_frequency"):
            final_score += adj.get("high_freq_penalty", 0.0)
            adjustments_applied.append(f"{adj.get('high_freq_penalty', 0.0)} (高频/逐笔因子惩罚)")
        if item.get("has_lookahead_risk"):
            final_score += adj.get("lookahead_risk_penalty", 0.0)
            adjustments_applied.append(f"{adj.get('lookahead_risk_penalty', 0.0)} (前视偏差风险惩罚)")
        final_score = round(max(0.0, min(100.0, final_score)), 2)

    th = config["grading_thresholds"]
    if final_score is None or overall_completeness < min_comp:
        grade = "INSUFFICIENT_EVIDENCE"
        decision = "证据不足-待人工复核"
    elif final_score >= th["A_qualified"]:
        grade = "A"
        decision = "优先复现候选"
    elif final_score >= th["B_candidate"]:
        grade = "B"
        decision = "合格候选入库"
    elif final_score >= th["C_reference"]:
        grade = "C"
        decision = "参考留存"
    else:
        grade = "D"
        decision = "不入库"

    return {
        "title": item.get("title"),
        "matched_discipline": {
            "key": disc_key,
            "label": disc_label,
            "primary_rank_sources": primary_rs,
            "adjacent_rank_sources": adjacent_rs,
        },
        "institution_ecosystem_note": rank_note,
        "institution_ecosystem_detail": eco_detail,
        "reproducibility_score": rep_score,
        "research_quality_score": rq_score,
        "final_score": final_score,
        "evidence_completeness": overall_completeness,
        "missing_fields": {
            "reproducibility": rep_missing,
            "research_quality": rq_missing,
        },
        "adjustments_applied": adjustments_applied,
        "grade": grade,
        "decision": decision,
    }


def main():
    parser = argparse.ArgumentParser(description="可配置量化文献与因子评分脚本 (v2.3)")
    parser.add_argument("--input", required=True, help="输入待评分 JSON 文件")
    parser.add_argument("--config", default="config/scoring_config.yaml", help="评分配置文件路径")
    parser.add_argument("--cache", default="config/rankings_cache.json", help="机构生态缓存路径")
    parser.add_argument("--output", help="输出评分结果 JSON 路径")
    args = parser.parse_args()

    config = load_yaml(Path(args.config))
    cache = load_json(Path(args.cache))
    raw = load_json(Path(args.input))
    items = raw if isinstance(raw, list) else [raw]

    results = [score_candidate(it, config, cache) for it in items]
    out_text = json.dumps(results, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).write_text(out_text, encoding="utf-8")
        print(f"Scored {len(results)} item(s) -> {args.output}")
    else:
        print(out_text)


if __name__ == "__main__":
    main()
