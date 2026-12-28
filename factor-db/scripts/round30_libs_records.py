# -*- coding: utf-8 -*-
"""把 Alpha158 / quant_api_33 回扫挑出的 6 条写成标准记录（2026-12-28 廿九期）。

来源事实：Alpha158 取自 Qlib 开源因子集（微软 qlib 的 `Alpha158` 手写价量因子），
quant_api_33 取自公开量化 API 因子清单；本地实现在
`research_core/factor_lab/libraries/{alpha158,quant_api_33}/factors.py`。
指标为我们自己在本地面板（2020-01 ~ 2026-08，493 只）上的实测值，不是作者自报。

八门结果来自 `am-upstream/runtime/l2/batch_run_36_libs/batch_summary.csv`（20 日口径）：
  a158_cord60 = validated；其余 5 条 = rejected（residual_ic）。

用法: python scripts/round30_libs_records.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from qfdb.records import make_record  # noqa: E402

OUT = ROOT / "data" / "raw" / "round30_libs_records.json"

SRC_158 = "微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158"
SRC_33 = "公开量化 API 因子清单 quant_api_33 / 本地实现 libraries/quant_api_33"

# 实测值（batch_run_36_libs，20 日持有口径，本地 493 只面板独立重算）
SPEC = {
    "a158_cord60": {
        "src": SRC_158, "src_url": "https://github.com/microsoft/qlib",
        "tag": "公开因子库-Alpha158",
        "calc": "CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 60)",
        "category": "技术/量价相关性",
        "logic": "收盘价日涨幅与成交量放大倍数的 60 日相关系数取负："
                 "涨时放量越同步的股票，未来 20 日越弱（量价背离更优）。",
        "vars": [("CLOSE", "收盘价"), ("VOLUME", "成交量")],
        "direction": "negative",
        "ic": 0.07362227024, "t": 11.66596957, "net": 0.09981329206,
        "coverage": 0.9845276631, "status": "validated", "failed": "",
    },
    "a158_klen": {
        "src": SRC_158, "src_url": "https://github.com/microsoft/qlib",
        "tag": "公开因子库-Alpha158",
        "calc": "(HIGH - LOW) / OPEN",
        "category": "技术/K 线形态",
        "logic": "当日振幅（最高价-最低价）除以开盘价：日内波动幅度越大的股票，未来 20 日越弱。",
        "vars": [("HIGH", "最高价"), ("LOW", "最低价"), ("OPEN", "开盘价")],
        "direction": "negative",
        "ic": 0.08827004401, "t": 12.66884427, "net": 0.06879837489,
        "coverage": 1.0, "status": "rejected", "failed": "residual_ic",
    },
    "a158_std5": {
        "src": SRC_158, "src_url": "https://github.com/microsoft/qlib",
        "tag": "公开因子库-Alpha158",
        "calc": "STD(CLOSE, 5) / CLOSE",
        "category": "技术/波动率",
        "logic": "5 日收盘价标准差除以收盘价：短期波动率越高的股票，未来 20 日越弱。",
        "vars": [("CLOSE", "收盘价")],
        "direction": "negative",
        "ic": 0.08191309145, "t": 11.84422369, "net": 0.03869873763,
        "coverage": 0.9989665988, "status": "rejected", "failed": "residual_ic",
    },
    "q33_max_ret_1m": {
        "src": SRC_33, "src_url": "https://github.com/microsoft/qlib",
        "tag": "公开因子库-quant_api_33",
        "calc": "MAX(CLOSE / DELAY(CLOSE, 1) - 1, 21)",
        "category": "技术/极端收益",
        "logic": "近 21 个交易日里最大的单日涨幅：近一月出过极端大涨的股票（彩票效应），未来 20 日偏弱。",
        "vars": [("CLOSE", "收盘价")],
        "direction": "negative",
        "ic": 0.09497425987, "t": 12.30747063, "net": 0.1033437952,
        "coverage": 0.9943816542, "status": "rejected", "failed": "residual_ic",
    },
    "a158_min30": {
        "src": SRC_158, "src_url": "https://github.com/microsoft/qlib",
        "tag": "公开因子库-Alpha158",
        "calc": "MIN(LOW, 30) / CLOSE",
        "category": "技术/价格位置",
        "logic": "30 日最低价与当前收盘价之比（越低说明离近期底部越远）：离底部越近的股票未来 20 反而更强。",
        "vars": [("LOW", "最低价"), ("CLOSE", "收盘价")],
        "direction": "positive",
        "ic": 0.0717938576, "t": 10.8047054, "net": 0.03055012057,
        "coverage": 0.9922217484, "status": "rejected", "failed": "residual_ic",
    },
    "a158_max20": {
        "src": SRC_158, "src_url": "https://github.com/microsoft/qlib",
        "tag": "公开因子库-Alpha158",
        "calc": "MAX(HIGH, 20) / CLOSE",
        "category": "技术/价格位置",
        "logic": "20 日最高价与当前收盘价之比：刚从高位回落的股票未来 20 日表现更好（短期反转）。",
        "vars": [("HIGH", "最高价"), ("CLOSE", "收盘价")],
        "direction": "positive",
        "ic": 0.0484523823, "t": 6.436926777, "net": 0.1347165957,
        "coverage": 0.9949105306, "status": "rejected", "failed": "residual_ic",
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
            hypothesis_tag=s["tag"],
            source_title=s["src"],
            authors_institution="microsoft/qlib" if "Alpha158" in s["tag"] else "公开量化 API 因子清单",
            source_url=s["src_url"],
            source_page_table=f"因子清单（{name}）",
            variables=[{"symbol": k, "meaning": v} for k, v in s["vars"]],
            required_data=[{
                "field": "A股日频价量（开高低收/成交量/成交额）",
                "data_category": "行情量价",
                "availability": "常规公开/本地 32 列面板可得",
            }],
            frequency="日频",
            market="A股",
            sample_period="我方本地面板 2020-01-02 ~ 2026-08-31（493 只），按 20 日持有期逐日重算",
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
                "source_quote": f"batch_run_36_libs（20 日口径，本地独立重算）: "
                                f"rank_ic={s['ic']:.6f}, t={s['t']:.4f}, net_annual={s['net']:.6f}, "
                                f"coverage={s['coverage']:.6f}",
            },
            access_status="public_prose_archive",
            evidence_level="metadata",
            source_type="公开因子库",
            direction=s["direction"],
            direction_basis="八门按训练段 IC 符号自动定方向（direction_used），本字段与之一致",
            version_label="alpha158" if name.startswith("a158_") else "quant_api_33",
            screening_status="qualified_candidate" if s["status"] == "validated" else "needs_human_review",
            needs_human_review_reasons=(
                [] if s["status"] == "validated"
                else [f"八门 {s['status']}，失败门：{s['failed']}"]
            ),
            open_issues=[
                "公式来源为公开因子集，本地实现已与编译器公式逐位对账（秩相关 0.999~1.000）",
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
        print(f"  {r['factor_name']:18s} {r['direction']:9s} {r['screening_status']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
