# -*- coding: utf-8 -*-
"""第 37 批（事前 retention 筛出的 6 条 Alpha158）写成标准记录（2026-12-28 三十期）。

来源：Alpha158（微软 Qlib 开源因子集），本地实现 libraries/alpha158。
指标全部为我方本地面板（493 只，2020-01 ~ 2026-08，20 日持有）独立重算，
来自 am-upstream/runtime/l2/batch_run_37_libs2/batch_summary.csv。

本批意义：上一批（第 36 批）6 条里 5 条卡 residual_ic（retention 0.157–0.258）。
本轮先把八门的风格中性化在送批前复刻一遍（10 条已知对照 corr=0.992、bias −0.078），
只在预测 retention≥0.45 的里挑 → 6 条 retention 全部 0.463–1.135，
失败门从「去风格」转到「成本」→ 瓶颈第一次被前移。

用法: python scripts/round31_libs2_records.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from qfdb.records import make_record  # noqa: E402

OUT = ROOT / "data" / "raw" / "round31_libs2_records.json"
SRC_158 = "微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158"

SPEC = {
    "a158_corr30": {
        "calc": "CORR(CLOSE, LOG(1 + VOLUME), 30)", "category": "技术/量价相关性",
        "logic": "收盘价与「成交量取对数」的 30 日相关系数取负：放量时价格同步走高的股票，"
                 "未来 20 日偏弱。与收益-量比的 CORD 系列不同，这条用的是价格水平而非日收益。",
        "vars": [("CLOSE", "收盘价"), ("VOLUME", "成交量")], "direction": "negative",
        "ic": 0.03462220712, "t": 5.774782059, "net": 0.003646831009,
        "coverage": 0.9922217484, "r2": 0.1107814311, "ret": 0.6293967317,
        "status": "validated", "failed": "",
    },
    "a158_cord20": {
        "calc": "CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 20)",
        "category": "技术/量价相关性",
        "logic": "日收益与成交量放大倍数的 20 日相关系数取负：涨时同步放量的股票未来 20 日偏弱。",
        "vars": [("CLOSE", "收盘价"), ("VOLUME", "成交量")], "direction": "negative",
        "ic": 0.04684918678, "t": 9.008206203, "net": -0.04216874381,
        "coverage": 0.9946427768, "r2": 0.08765301759, "ret": 0.6593887805,
        "status": "rejected", "failed": "cost_adjusted_return",
    },
    "a158_cord10": {
        "calc": "CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 10)",
        "category": "技术/量价相关性",
        "logic": "同 CORD20 的 10 日窗口版本（更短、信号更急）。",
        "vars": [("CLOSE", "收盘价"), ("VOLUME", "成交量")], "direction": "negative",
        "ic": 0.03447548174, "t": 6.743209384, "net": -0.02412950826,
        "coverage": 0.9973478943, "r2": 0.07280336299, "ret": 0.6825678564,
        "status": "rejected", "failed": "cost_adjusted_return",
    },
    "a158_corr5": {
        "calc": "CORR(CLOSE, LOG(1 + VOLUME), 5)", "category": "技术/量价相关性",
        "logic": "价格与成交量对数的 5 日相关（CORR 族最短窗口），取负。",
        "vars": [("CLOSE", "收盘价"), ("VOLUME", "成交量")], "direction": "negative",
        "ic": 0.03331215766, "t": 7.088247614, "net": -0.008420362576,
        "coverage": 0.9989553123, "r2": 0.05886828505, "ret": 0.6748295408,
        "status": "rejected", "failed": "cost_adjusted_return",
    },
    "a158_rsqr30": {
        "calc": "TS_RSQ(CLOSE, 30)", "category": "技术/趋势强度",
        "logic": "近 30 日收盘价对时间回归的 R²：趋势越顺（R² 越高）的股票后续越强。",
        "vars": [("CLOSE", "收盘价")], "direction": "positive",
        "ic": 0.01790665832, "t": 5.007746656, "net": 0.01148951799,
        "coverage": 0.9922217484, "r2": 0.06305332927, "ret": 0.4633364086,
        "status": "rejected", "failed": "residual_ic",
    },
    "a158_vma60": {
        "calc": "MEAN(VOLUME, 60) / VOLUME", "category": "技术/成交量结构",
        "logic": "60 日均量与当日量之比，取负：当日成交量明显高于均量的股票未来偏弱（放量见顶）。",
        "vars": [("VOLUME", "成交量")], "direction": "negative",
        "ic": 0.01914415919, "t": 4.203440103, "net": -0.04809041887,
        "coverage": 0.9847541263, "r2": 0.07674963494, "ret": 1.1352677,
        "status": "rejected", "failed": "cost_adjusted_return",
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
                    f"batch_run_37_libs2（20 日口径，本地独立重算）: rank_ic={s['ic']:.6f}, "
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
                "公式来源为公开因子集，本地实现已与编译器公式对账（秩相关 0.9936~1.0000）",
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
        print(f"  {r['factor_name']:16s} {r['direction']:9s} {r['screening_status']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
