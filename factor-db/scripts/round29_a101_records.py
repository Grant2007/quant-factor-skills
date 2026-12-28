# -*- coding: utf-8 -*-
"""把 Alpha101 alpha40/24/50/6 写成标准记录（2026-12-28 廿八期第二批）。

来源事实：Kakushadze《101 Formulaic Alphas》(2016) 公开论文公式，
本地实现见 `research_core/factor_lab/libraries/alpha101/factors.py`。
指标为我们自己在本地面板（2020-01 ~ 2026-08，493 只）上的实测值，不是作者自报。

八门结果来自 `am-upstream/runtime/l2/batch_run_35_a101/batch_summary.csv`（20 日口径）：
  wq_alpha40 / wq_alpha6 = validated；wq_alpha24 = rejected(residual_ic)；
  wq_alpha50 = rejected(coverage; residual_ic)。

用法: python scripts/round29_a101_records.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from qfdb.records import make_record  # noqa: E402

OUT = ROOT / "data" / "raw" / "round29_a101_records.json"

SRC_TITLE = "Kakushadze (2016)《101 Formulaic Alphas》/ 本地实现 libraries/alpha101"
SRC_URL = "https://arxiv.org/abs/1601.00991"

# 实测值（batch_run_35_a101，20 日持有口径，本地 493 只面板独立重算）
SPEC = {
    "wq_alpha40": {
        "calc": "-1 * RANK(STD(HIGH, 10)) * CORR(HIGH, VOLUME, 10)",
        "category": "技术/波动与量价相关",
        "logic": "最高价 10 日波动率的截面排序，乘以最高价与成交量的 10 日相关系数，再取负："
                 "振幅大且放量与高点同步的股票未来 20 日偏弱。",
        "vars": [("HIGH", "最高价"), ("VOLUME", "成交量")],
        "direction": "negative",
        "ic": 0.06564770938,
        "t": 11.26562493,
        "net": 0.04652835796,
        "coverage": 0.9976195943,
        "status": "validated",
        "failed": "",
    },
    "wq_alpha24": {
        "calc": "IF(SAFE_DIV(DELTA(MEAN(CLOSE, 100), 100), DELAY(CLOSE, 100)) <= 0.05,"
                " -(CLOSE - MIN(CLOSE, 100)), -DELTA(CLOSE, 3))",
        "category": "技术/趋势与反转",
        "logic": "100 日均线的 100 日变化率 ≤5% 时取 -(收盘价 − 100 日最低价)，否则取 -(3 日价格变化)："
                 "趋势平缓时押注离底部近的股票，趋势明显时押注短期回落。",
        "vars": [("CLOSE", "收盘价")],
        "direction": "positive",
        "ic": 0.05642193522,
        "t": 10.26183699,
        "net": 0.07119302943,
        "coverage": 0.9992306799,
        "status": "rejected",
        "failed": "residual_ic",
    },
    "wq_alpha50": {
        "calc": "-1 * MAX(RANK(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5)), 5)",
        "category": "技术/量价相关性",
        "logic": "成交量截面秩与均价（成交额/成交量）截面秩的 5 日相关系数排序，取 5 日最大值取负："
                 "放量与均价走高的同步性越强，未来越弱。",
        "vars": [("VOLUME", "成交量"), ("TOTAL_TURNOVER", "成交额")],
        "direction": "negative",
        "ic": 0.03018778445,
        "t": 9.256909977,
        "net": 0.03233186901,
        "coverage": 0.9447619553,
        "status": "rejected",
        "failed": "coverage;residual_ic",
    },
    "wq_alpha6": {
        "calc": "-1 * CORR(OPEN, VOLUME, 10)",
        "category": "技术/量价相关性",
        "logic": "开盘价与成交量的 10 日相关系数取负：开盘价随放量同步抬升的股票，未来 20 日偏弱。",
        "vars": [("OPEN", "开盘价"), ("VOLUME", "成交量")],
        "direction": "negative",
        "ic": 0.02958214478,
        "t": 5.951391855,
        "net": 0.08254382493,
        "coverage": 0.9976195943,
        "status": "validated",
        "failed": "",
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
            hypothesis_tag="公开因子库-Alpha101",
            source_title=SRC_TITLE,
            authors_institution="Kakushadze (arXiv:1601.00991)",
            source_url=SRC_URL,
            source_page_table=f"Alpha101 公式表（{name.replace('wq_', '')}）",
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
                "source_quote": f"batch_run_35_a101（20 日口径，本地独立重算）: "
                                f"rank_ic={s['ic']:.6f}, t={s['t']:.4f}, net_annual={s['net']:.6f}, "
                                f"coverage={s['coverage']:.6f}",
            },
            access_status="public_prose_archive",
            evidence_level="metadata",
            source_type="公开因子库",
            direction=s["direction"],
            direction_basis="八门按训练段 IC 符号自动定方向（direction_used），本字段与之一致",
            version_label="alpha101",
            screening_status="qualified_candidate" if s["status"] == "validated" else "needs_human_review",
            needs_human_review_reasons=(
                [] if s["status"] == "validated"
                else [f"八门 {s['status']}，失败门：{s['failed']}"]
            ),
            open_issues=[
                "公式来源为 Alpha101 公开论文，本地实现已与编译器公式逐位核对（秩相关 1.0000）",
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
