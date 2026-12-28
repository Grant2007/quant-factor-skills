# -*- coding: utf-8 -*-
"""第 39 批（三道门全部事前化后筛出的唯一代表）写成标准记录（2026-12-28 三十二期）。

来源：Alpha158（微软 Qlib 开源因子集），本地实现 libraries/alpha158。
指标为我方本地面板（493 只，2020-01 ~ 2026-08，20 日持有）独立重算，
来自 am-upstream/runtime/l2/batch_run_39_libs4/batch_summary.csv。

本批意义：第 37 批把「去风格门」事前化、第 38 批把「成本门」事前化后，
三轮筛子（初筛 IC/换手/市值 + 预测 retention≥0.45 + 预测净年化>0）第一次
直接筛出「一条就全过」的因子 —— 不再靠运气，而是照着门槛预测挑出来的。

筛料过程（266 条公开库因子全量）：
  初筛 54 → 叠预测 retention≥0.45 → 18 → 叠预测净年化>0(bias 修正) → 7
  → 去掉已入池/已送过 → 4 → 位置相关去重 → 1（a158_imax60）

同批被去重筛掉的 3 条：
  a158_CORR10（与池内 wq_alpha40 相关 −0.732）
  a158_IMXD60（与 a158_beta60 相关 +0.796、与 IMAX60 0.826，同族只留代表）
  alpha26（与池内 gtja_alpha5 相关 0.999943 → 同一因子；且覆盖率 0.9007 不过门）
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from qfdb.records import make_record  # noqa: E402

OUT = ROOT / "data" / "raw" / "round33_libs4_records.json"
SRC_158 = "微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158"

SPEC = {
    "a158_imax60": {
        "calc": "ARGMAX(HIGH, 60) / 60",
        "category": "技术/极值位置",
        "logic": "近 60 日最高价距今天数占窗口的比例（1-indexed，越接近 1 说明最高价就在最近）。"
                 "属于「价格位置」族：最高价离得越近，未来 20 日越强；方向按训练段 IC 定为负。",
        "vars": [("HIGH", "最高价")], "direction": "negative",
        "ic": 0.025119877422, "t": 4.390443419, "net": 0.031806419393,
        "coverage": 0.984754126349, "r2": 0.1642372827, "ret": 0.991796051445,
        "status": "validated", "failed": "",
    },
}


def build() -> list[dict]:
    out = []
    for name, s in SPEC.items():
        rec = make_record(
            factor_name=name,
            category=s["category"],
            calc_expr=s["calc"],
            normalized_formula=s["calc"],
            raw_formula=s["calc"],
            definition=s["calc"],
            financial_logic=s["logic"],
            hypothesis_tag="公开因子库-Alpha158",
            source_title=SRC_158,
            authors_institution="microsoft/qlib",
            source_url="https://github.com/microsoft/qlib",
            source_page_table=f"因子清单（{name}）",
            variables=[{"symbol": k, "meaning": v} for k, v in s["vars"]],
            required_data=[{
                "field": "A股日频价量（开高低收/成交量/成交额）",
                "data_category": "行情量价",
                "availability": "常规公开/本地 32 列面板可得",
            }],
            frequency="日频",
            market="A股",
            sample_period="我方本地面板 2020-01-07 ~ 2026-08-31（493 只），按 20 日持有期逐日重算",
            reported_metrics={
                "is_author_claimed": False,
                "metric_scope": "single_factor",
                "ic_mean": s["ic"],
                "rank_ic_mean": s["ic"],
                "icir": None,
                "t_stat": s["t"],
                "long_short_annual_return": None,
                "net_annual": s["net"],
                "coverage": s["coverage"],
                "source_quote": (
                    f"batch_run_39_libs4（20 日口径，本地独立重算）: rank_ic={s['ic']:.6f}, "
                    f"t={s['t']:.4f}, net_annual={s['net']:.6f}, coverage={s['coverage']:.6f}, "
                    f"style_r2={s['r2']:.6f}, retention={s['ret']:.6f}"
                ),
            },
            access_status="public_prose_archive",
            evidence_level="metadata",
            source_type="公开因子库",
            direction=s["direction"],
            direction_basis="八门按训练段 IC 符号自动定方向（direction_used），本字段与之一致",
            version_label="alpha158",
            screening_status="qualified_candidate" if s["status"] == "validated" else "needs_human_review",
            needs_human_review_reasons=(
                [] if s["status"] == "validated"
                else [f"八门 {s['status']}，失败门：{s['failed']}"]
            ),
            open_issues=[
                "公式已与库内实现逐值对账（spearman ρ=0.9984，99.61% 行完全一致，"
                "差异仅来自库内容许窗口含空值 vs 编译器要求整窗非空）",
            ],
        )
        rec["abstract"] = s["logic"] + " 公式：" + s["calc"]
        rec["evidence_tier"] = "single_factor_metric"
        out.append(rec)
    return out


def main() -> int:
    recs = build()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", OUT, len(recs))
    for r in recs:
        print(f"  {r['factor_name']:14s} {r['direction']:9s} {r['screening_status']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
