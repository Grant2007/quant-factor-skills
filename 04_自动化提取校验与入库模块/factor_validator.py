#!/usr/bin/env python3
"""
标准化因子提取记录校验器 (v2.5)
新增优化：
1. 占位符/伪公式拦截：识别 UNSPECIFIED、TBD、见原文 等非可实现公式，防止空壳条目混入；
2. 联动 scoring_config.yaml 准入阈值：自动对齐 qualified_candidate / reference_only / rejected；
3. 保留完整 Schema 校验与 needs_human_review 人工复核清单。
"""
import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, List

import yaml
from jsonschema import Draft202012Validator

PLACEHOLDER_FORMULA_PATTERNS = [
    r"UNSPECIFIED",
    r"\bTBD\b",
    r"\bTODO\b",
    r"见原文",
    r"待公式",
    r"待补",
    # 2026-12-22 放宽：原来裸 r"略" 会误伤「策略」（6 条研报标题带「策略」被当成占位符）。
    # 改成「独立的略」——前后都不是汉字才算，这样「公式略」「略（见原文）」仍识别，
    # 「策略/战略/方略」不再误判。实测：LOST=0（没有记录因此掉出判定），
    # 另把「未给出算式/需取 PDF」这类同义占位写法一起收进来（GAINED=30）。
    r"(?<![\u4e00-\u9fff])略(?![\u4e00-\u9fff])",
    r"未给出算式",
    r"需取\s*PDF",
    r"^\s*N/?A\s*$",
]


def is_placeholder_formula(formula: str) -> bool:
    return any(re.search(pat, formula, re.IGNORECASE) for pat in PLACEHOLDER_FORMULA_PATTERNS)


def validate_factor(
    record: Dict[str, Any],
    validator: Draft202012Validator,
    thresholds: Dict[str, float],
) -> Dict[str, Any]:
    schema_errors = [
        f"{'.'.join(str(p) for p in e.path) or '<root>'}: {e.message}"
        for e in validator.iter_errors(record)
    ]

    hard_reject_reasons: List[str] = []
    human_review_reasons: List[str] = list(record.get("needs_human_review_reasons", []))

    # 1. 硬门槛：公式不可为占位符，必须具备可程序化表达
    for fv in record.get("formula_versions", []):
        if is_placeholder_formula(fv.get("normalized_formula", "")) or is_placeholder_formula(fv.get("raw_formula", "")):
            hard_reject_reasons.append(f"公式为占位符或未明确定义 ({fv.get('version_label')})")

    # 2. 硬门槛：必须有可核对的实证评价指标至少一项
    metrics = record.get("reported_metrics", {})
    has_metric = any(
        metrics.get(k) is not None
        for k in ("ic_mean", "rank_ic_mean", "icir", "long_short_annual_return")
    )
    if not has_metric:
        hard_reject_reasons.append("缺少可核对的实证评价指标（IC / Rank IC / ICIR / 分层收益）")

    # 3. 硬门槛：高频/逐笔因子不进入 A 股中低频库
    if record.get("frequency") == "高频/逐笔(不适用中低频)":
        hard_reject_reasons.append("因子依赖高频/逐笔数据，不符合 A 股中低频因子库定位")

    # 4. 人工确认触发条件
    if record.get("access_status") in ("abstract_only", "paywalled_or_login"):
        human_review_reasons.append("原文受付费/登录限制，仅基于摘要或片段提取，需人工补充全文确认")

    if len(record.get("formula_versions", [])) > 1:
        human_review_reasons.append(
            f"原文包含 {len(record['formula_versions'])} 个版本公式，需人工确认优先复现版本"
        )

    if record.get("market") == "海外(美股/欧股/全球)":
        human_review_reasons.append("仅含海外市场实证，不可直接视作 A 股有效证据，需人工确认迁移优先级")

    if any(d.get("availability") != "常规公开/本地库可得" for d in record.get("required_data", [])):
        human_review_reasons.append("部分所需数据依赖付费终端/另类库或待确认，需人工核实本地数据映射")

    if metrics.get("num_trials_disclosed") and not metrics.get("multiple_testing_corrected") and not metrics.get("oos_verified"):
        human_review_reasons.append("多试验挖掘且未做多重检验校正或样本外验证，存在过拟合风险")

    human_review_reasons = list(dict.fromkeys(human_review_reasons))

    # 5. 评分只定「复核优先级」，不做准入闸（用户 2026-12-21 拍板）
    #    原因：86 条实测 score_final 与过了 validator 呈弱负相关（r=-0.311，
    #    A 级仅 32% 过 / B 级 79% 过）——分数衡量的是「论文写得多完整」，
    #    不是「因子在 A 股能不能用」，不能据此拒收（宽进口径：全部入库分级）。
    rep_s = record.get("reproducibility_eval", {}).get("score_100")
    rq_s = record.get("research_quality_eval", {}).get("score_100")
    composite = (0.6 * rep_s + 0.4 * rq_s) if (rep_s is not None and rq_s is not None) else None
    # 分档阈值：优先用 review_priority_thresholds（按实测分布另设，见 scoring_config.yaml），
    # 缺该段时退回 grading_thresholds，保持向后兼容。
    _rp = thresholds.get("_review_priority") or {}
    if composite is None:
        review_priority = None
    else:
        if "P1" in _rp:
            _t = _rp
        else:
            _t = {"P1": thresholds.get("A_qualified", 80.0),
                  "P2": thresholds.get("B_candidate", 65.0),
                  "P3": thresholds.get("C_reference", 45.0)}
        if composite >= _t["P1"]:
            review_priority = "P1"
        elif composite >= _t["P2"]:
            review_priority = "P2"
        elif composite >= _t["P3"]:
            review_priority = "P3"
        else:
            review_priority = "P4"

        # 复核排序要按「人能推进什么」排，不只按论文写得多完整：
        #   公式是占位符 → 复核前必须先拿到原文（PDF），否则看了也没法做 → 直接排到 P4。
        #   （不再给「缺实证指标」降档：可核对指标在 composite 里已占 15% 权重
        #     —— verifiable_metrics 0.25 × 0.60，再降一档是重复扣分；
        #     且 86/119 无指标，一降就等于全部降级、失去区分度。）
        _placeholders = any(
            is_placeholder_formula(fv.get("normalized_formula", ""))
            or is_placeholder_formula(fv.get("raw_formula", ""))
            for fv in record.get("formula_versions", [])
        )
        if _placeholders:
            review_priority = "P4"

    if schema_errors or hard_reject_reasons:
        final_status = "rejected"
    elif human_review_reasons:
        final_status = "needs_human_review"
    else:
        final_status = "qualified_candidate"

    return {
        "factor_name": record.get("factor_name", "<unnamed>"),
        "passed_schema": len(schema_errors) == 0,
        "schema_errors": schema_errors,
        "hard_reject_reasons": hard_reject_reasons,
        "needs_human_review_reasons": human_review_reasons,
        "recommended_status": final_status,
        "review_priority": review_priority,
    }


def main():
    parser = argparse.ArgumentParser(description="校验标准化因子 JSON 并执行硬门槛筛查 (v2.5)")
    parser.add_argument("--input", required=True, help="提取的因子 JSON 文件")
    parser.add_argument("--schema", default="config/factor_schema.json", help="Schema 路径")
    parser.add_argument("--config", default="config/scoring_config.yaml", help="评分配置文件路径")
    parser.add_argument("--output", help="输出校验报告 JSON 路径")
    args = parser.parse_args()

    schema = json.loads(Path(args.schema).read_text(encoding="utf-8"))
    cfg = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))
    thresholds = cfg.get("grading_thresholds", {"B_candidate": 65.0, "C_reference": 45.0})
    # review_priority 另设阈值（按 119 条实测 composite 分布，避免 P1=3/P2=116 无区分度）
    if cfg.get("review_priority_thresholds"):
        thresholds = dict(thresholds)
        thresholds["_review_priority"] = cfg["review_priority_thresholds"]

    validator = Draft202012Validator(schema)
    raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
    records = raw if isinstance(raw, list) else [raw]

    reports = [validate_factor(r, validator, thresholds) for r in records]
    out_text = json.dumps(reports, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).write_text(out_text, encoding="utf-8")
        print(f"Validated {len(reports)} factor(s) -> {args.output}")
    else:
        print(out_text)


if __name__ == "__main__":
    main()
