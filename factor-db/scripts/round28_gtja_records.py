# -*- coding: utf-8 -*-
"""把 GTJA191 alpha5/10/12/16 写成标准记录（2026-12-28 廿八期）。

来源事实：国泰君安《Alpha191》因子公式（公开研报），开源实现
`wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191`。指标为我们自己在本地面板
（2020-01 ~ 2026-08，483,903 行，493 只）上的实测值，不是作者自报。

八门结果来自 `am-upstream/runtime/l2/batch_run_34_gtja/batch_summary.csv`（20 日口径）：
  gtja_alpha10 / gtja_alpha12 = validated；gtja_alpha5 / gtja_alpha16 = rejected（coverage）。

用法: python scripts/round28_gtja_records.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from qfdb.records import make_record  # noqa: E402

OUT = ROOT / "data" / "raw" / "round28_gtja_records.json"

SRC_TITLE = "国泰君安《Alpha191：短周期价量特征 191 个选股因子》/ 开源复现 wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191"
SRC_URL = "https://github.com/wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191"

# 实测值（batch_run_34_gtja，20 日持有口径，本地 493 只面板独立重算）
SPEC = {
    "gtja_alpha5": {
        "calc": "-1 * MAX(CORR(TS_RANK(VOLUME, 5), TS_RANK(HIGH, 5), 5), 3)",
        "category": "技术/量价相关性",
        "logic": "成交量 5 日时序秩与最高价 5 日时序秩的 5 日相关系数，取 3 日最大值再取负："
                 "量价短期同向共振越强的股票，未来 20 日越弱。",
        "vars": [("VOLUME", "成交量"), ("HIGH", "最高价")],
        "direction": "positive",
        "ic": 0.03578003719,
        "t": 8.128658645,
        "net": 0.06963035619,
        "coverage": 0.898235263496,
        "status": "rejected",
        "failed": "coverage",
    },
    "gtja_alpha10": {
        "calc": "RANK(MAX(IF(RETURN < 0, STD(RETURN, 20) * STD(RETURN, 20), CLOSE * CLOSE), 5))",
        "category": "技术/波动与价格",
        "logic": "当日收益为负时用 20 日收益波动率的平方、为正时用收盘价平方，取 5 日最大值后横截面排序："
                 "近期下跌且波动大的股票被排在高位（本身为负向因子）。",
        "vars": [("RETURN", "日收益"), ("CLOSE", "收盘价")],
        "direction": "negative",
        "ic": 0.04537679205,
        "t": 8.358326715,
        "net": 0.02194237685,
        "coverage": 0.9938950959,
        "status": "validated",
        "failed": "",
    },
    "gtja_alpha12": {
        "calc": "RANK(OPEN - MEAN(TOTAL_TURNOVER / VOLUME, 10)) * (-1 * RANK(ABS(CLOSE - TOTAL_TURNOVER / VOLUME)))",
        "category": "技术/均价偏离",
        "logic": "开盘价相对 10 日均价的偏离度排序，乘以收盘价与当日均价（VWAP）距离排序的负值："
                 "开盘偏离大、且收盘贴近均价的股票更优。",
        "vars": [("OPEN", "开盘价"), ("CLOSE", "收盘价"), ("TOTAL_TURNOVER", "成交额"), ("VOLUME", "成交量")],
        "direction": "positive",
        "ic": 0.04978699887,
        "t": 8.675993538,
        "net": 0.03689164172,
        "coverage": 0.9976195943,
        "status": "validated",
        "failed": "",
    },
    "gtja_alpha16": {
        "calc": "-1 * MAX(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5), 5)",
        "category": "技术/量价相关性",
        "logic": "成交量横截面秩与均价（成交额/成交量）横截面秩的 5 日相关系数，取 5 日最大值取负："
                 "放量与均价走高的同步性越强，未来越弱。",
        "vars": [("VOLUME", "成交量"), ("TOTAL_TURNOVER", "成交额")],
        "direction": "positive",
        "ic": 0.02718669021,
        "t": 8.220076342,
        "net": 0.009645556371,
        "coverage": 0.90882517738,
        "status": "rejected",
        "failed": "coverage;residual_ic",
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
            hypothesis_tag="公开因子库-国泰君安Alpha191",
            source_title=SRC_TITLE,
            authors_institution="国泰君安证券金融工程团队",
            source_url=SRC_URL,
            source_page_table=f"Alpha191 公式表（{name.replace('gtja_alpha', 'alpha')}）",
            variables=[{"symbol": k, "meaning": v} for k, v in s["vars"]],
            required_data=[{
                "field": "A股日频价量（开高低收/成交量/成交额）",
                "data_category": "行情量价",
                "availability": "常规公开/本地 32 列面板可得",
            }],
            frequency="日频",
            market="A股",
            sample_period="我方本地面板 2020-01-02 ~ 2026-08-31（493 只、483,903 行），按 20 日持有期逐日重算",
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
                "source_quote": f"batch_run_34_gtja（20 日口径，本地独立重算）: "
                                f"rank_ic={s['ic']:.6f}, t={s['t']:.4f}, net_annual={s['net']:.6f}, "
                                f"coverage={s['coverage']:.6f}",
            },
            access_status="public_prose_archive",
            evidence_level="metadata",
            source_type="公开因子库",
            direction=s["direction"],
            direction_basis="八门按训练段 IC 符号自动定方向（direction_used），本字段与之一致",
            version_label="gtja191_alpha",
            screening_status="qualified_candidate" if s["status"] == "validated" else "needs_human_review",
            needs_human_review_reasons=(
                [] if s["status"] == "validated"
                else [f"八门 {s['status']}，失败门：{s['failed']}"]
            ),
            open_issues=[
                "公式来源为国泰君安 Alpha191 公开研报，本地按公开开源实现复现（秩相关核对 1.0000）",
            ],
        )
        rec["abstract"] = s["logic"] + " 公式：" + s["calc"]
        rec["evidence_tier"] = "single_factor_metric"
        out.append(rec)
    return out


def main() -> int:
    recs = build()
    OUT.write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", OUT, len(recs))
    for r in recs:
        print(f"  {r['factor_name']:14s} {r['direction']:9s} {r['screening_status']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
