# -*- coding: utf-8 -*-
"""第 38 批（成本门也事前可算后选出的 2 条）写成标准记录（2026-12-28 三十一期）。

来源：Alpha158（微软 Qlib 开源因子集），本地实现 libraries/alpha158。
指标为我方本地面板（493 只，2020-01 ~ 2026-08，20 日持有）独立重算，
来自 am-upstream/runtime/l2/batch_run_38_libs3/batch_summary.csv。

本批意义：上一批（37）瓶颈转到成本门（4/6 卡 cost_adjusted_return）。本轮照
deterministic_validation._portfolio_metrics 复刻多空组合（配 _eligible_panel / _build_styles /
_attach_forward_returns 三个八门自己的 helper），校准 21 条真值：
  gross corr 0.9416 / turnover 0.9985 / net 0.9474 / 方向 21-21 全对，net 系统性高估 +0.0104
→ 把「预测净年化 > 0（bias 修正）」加进选料门槛，只剩 5 条 → 互不复核筛到 2 条 → 2/2 全过。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from qfdb.records import make_record  # noqa: E402

OUT = ROOT / "data" / "raw" / "round32_libs3_records.json"
SRC_158 = "微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158"

SPEC = {
    "a158_cord30": {
        "calc": "CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 30)",
        "category": "技术/量价相关性",
        "logic": "日收益与成交量放大倍数的 30 日相关系数取负：涨时同步放量的股票未来 20 日偏弱。"
                 "窗口比已入池的 CORD60 更短（信号更急），两版互相关 0.70。",
        "vars": [("CLOSE", "收盘价"), ("VOLUME", "成交量")], "direction": "negative",
        "ic": 0.05794027058, "t": 10.31351451, "net": 0.03666689893,
        "coverage": 0.9919503533, "r2": 0.09588952204, "ret": 0.6820511089,
        "status": "validated", "failed": "",
    },
    "a158_beta60": {
        "calc": "TS_SLOPE(CLOSE, 60) / CLOSE", "category": "技术/趋势强度",
        "logic": "近 60 日收盘价对时间回归斜率再除以收盘价：趋势斜率相对价格的「陡度」，"
                 "斜率越陡未来 20 日越强（与 RSQR30 测的是 R²、BETA60 测的是斜率幅度，不同）。",
        "vars": [("CLOSE", "收盘价")], "direction": "positive",
        "ic": 0.03445928049, "t": 4.615906441, "net": 0.03638870479,
        "coverage": 0.9847541263, "r2": 0.338931634, "ret": 0.7300720503,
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
                    f"batch_run_38_libs3（20 日口径，本地独立重算）: rank_ic={s['ic']:.6f}, "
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
                "公式来源为公开因子集，本地实现已与编译器公式对账（a158_cord30 ρ=0.9984；"
                "a158_beta60 98.2% 行完全一致，余 1.8% 为库内允许窗口含空值、编译器要求整窗非空）",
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
