# -*- coding: utf-8 -*-
"""catalog_gaps_to_records.py — 把「跨源对照」里能算的缺口因子补进因子字典。

背景（2026-12-22 八期）：`cross_source_compare.py` 比出 8 条我方没有、外部有的因子，
其中 6 条只用到本地 22 列真值面板里已有的字段（open/prev_close 今天刚补）。

本脚本只做**确定性转换**，不编数字：
  * 事实来源 = `data/raw/external/catalog_dictionary_1125.csv`（ic / t / icir / net / next_step）
    与 `catalog_curated_48.csv`（中文定义 / 初始方向 / 实施注意 / 原始数据字段）；
  * 公式文本 = `cross_source_gaps.csv` 的 `formula_panel_fields` 列（外部原始口径），
    写进 calc_expr 时换成面板的 ASCII 字段名（只换字段名，不改语义）；
  * 方向 = 按 catalog 自报复现 IC 的符号（negative/positive），依据写进 direction_basis；
  * 指标 = catalog 自报复现值，`is_author_claimed=true`（不是我们算的）；
  * 幂等：以 `factor_name` 是否已在字典判重（add_dict_factors 再按指纹兜一层）。

用法: python scripts/catalog_gaps_to_records.py            # 只报告
      python scripts/catalog_gaps_to_records.py --apply
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]      # .../qfs/factor-db
QFS = ROOT.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from qfdb.records import make_record  # noqa: E402
from qfdb.store import Store  # noqa: E402
from qfdb.validate import run_validator, summarize  # noqa: E402

RAW = ROOT / "data" / "raw"
EXT = RAW / "external"
GAPS = RAW / "cross_source_gaps.csv"
CUR = EXT / "catalog_curated_48.csv"
DIC = EXT / "catalog_dictionary_1125.csv"
DICT = QFS / "factor_dict.json"
OUT = RAW / "round5_catalog_gaps_validated.json"

CATALOG_URL = "https://github.com/Hanming-C/factor-catalog"

# catalog 因子ID -> 我方 factor_name（统一 snake_case，与现有 124 条同风格）
NAME = {
    "AMIHUD_20": "amihud_20",
    "TURNOVER_20": "turnover_20",
    "TURNOVER_CHANGE": "turnover_change",
    "TURNOVER_VOL_60": "turnover_vol_60",
    "NRET_20": "nret_20",
    "INTRADAY_REV_20": "intraday_rev_20",
    # 2026-12-23 七期：high/low 补进面板后可算的 4 条 K 线微结构因子
    "AMPLITUDE_20": "amplitude_20",
    "SHADOW_RATIO_20": "shadow_ratio_20",
    "PLUS_20": "plus_20",
    "KPLUS_20": "kplus_20",
    # 2026-12-23 七期 B：index_return 补进面板后可算
    "IVOL_60_MKT": "ivol_60_mkt",
}

# calc_expr 用面板 ASCII 字段名（只换名，不改语义；窗口写法与外部原文一致）
CALC = {
    "AMIHUD_20": "MEAN(ABS(daily_return) / total_turnover, 20)",
    "TURNOVER_20": "MEAN(turnover_rate, 20)",
    "TURNOVER_CHANGE": "MEAN(turnover_rate, 20) / MEAN(turnover_rate, 252) - 1",
    "TURNOVER_VOL_60": "STD(turnover_rate, 60) / MEAN(turnover_rate, 60)",
    "NRET_20": "MEAN(open / prev_close - 1, 20)",
    "INTRADAY_REV_20": "-MEAN(close / open - 1, 20)",
    # 2026-12-23 七期：K 线微结构 4 条（high/low 已补进面板）
    "AMPLITUDE_20": "MEAN((high - low) / prev_close, 20)",
    "SHADOW_RATIO_20": "MEAN((close - low) / (high - low), 20)",
    "PLUS_20": "MEAN((2 * close - high - low) / prev_close, 20)",
    "KPLUS_20": "MEAN((2 * close - high - low) / prev_close - (open / prev_close - 1), 20)",
    # 2026-12-23 七期 B：市场模型特质波动率（OLS 残差波动 × sqrt(252)）
    "IVOL_60_MKT": "STD(RESIDUAL(daily_return, index_return, 60), 60) * 252 ^ 0.5",
}

CATEGORY = {
    "AMIHUD_20": "流动性因子",
    "TURNOVER_20": "流动性因子",
    "TURNOVER_CHANGE": "流动性因子",
    "TURNOVER_VOL_60": "流动性因子",
    "NRET_20": "动量与反转因子",
    "INTRADAY_REV_20": "动量与反转因子",
    "AMPLITUDE_20": "低波动因子",
    "SHADOW_RATIO_20": "技术/收盘位置",
    "PLUS_20": "技术/K线微结构",
    "KPLUS_20": "技术/K线微结构",
    "IVOL_60_MKT": "低波动因子",
}

LOGIC = {
    "AMIHUD_20": "单位成交额能推动多少价格变化：非流动性越高越难交易。catalog 口径：过去20日 mean(|日收益|/日成交额)。",
    "TURNOVER_20": "换手率越高说明交易活跃/拥挤。catalog 口径：过去20个交易日每日换手率均值。",
    "TURNOVER_CHANGE": "短期换手相对长期换手的抬升，代理交易活跃度/情绪变化。catalog 口径：20日均换手 / 252日均换手 − 1。",
    "TURNOVER_VOL_60": "换手率的波动性（活跃度稳定性）。catalog 口径：60日换手率标准差 / 均值。",
    "NRET_20": "隔夜收益（开盘/昨收−1）的信息含量，catalog 称 NRet20 呈动量特征且与 PLUS20 近零相关。",
    "INTRADAY_REV_20": "日内收益（收盘/开盘−1）的后续反转，catalog 口径取 20 日均值并加负号。",
    "AMPLITUDE_20": "高低价振幅：日内最高最低区间相对昨收的宽度，振幅越大代表当日价格发现越剧烈。catalog 口径：过去20日 mean((high−low)/prev_close)。",
    "SHADOW_RATIO_20": "收盘价在当日区间中的位置，越靠近最高说明买盘越强。catalog 口径：过去20日 mean((close−low)/(high−low))。",
    "PLUS_20": "影线差 PLUS：下影线减上影线（以今收为参照），衡量下影线代表的承接强度。catalog 口径：过去20日 mean((2·close−high−low)/prev_close)。",
    "KPLUS_20": "K 线复合因子 KPLUS = PLUS − NRet，同时刻画影线承接与隔夜跳空的相对强弱。catalog 口径：过去20日 mean((2·close−high−low)/prev_close − (open/prev_close−1))。",
    "IVOL_60_MKT": "市场模型特质波动率：个股日收益对沪深300日收益回归，取过去60日 OLS 残差的标准差并年化（×√252）。残差波动越小时，个股特有风险越小。catalog 口径：std60(OLS残差: daily_return ~ index_return)×√252。",
}

# 与我方既有条目的关系（避免看起来像重复收录）
OVERLAP_NOTE = {
    "TURNOVER_20": "与我方 audit_low_turnover 同族不同式：那条只用当日换手（-turnover_t），本条是 20 日均值",
    "NRET_20": "与我方 momentum_12_1 / reversal_1m 同属动量族，但只用隔夜腿（open/prev_close）",
    "INTRADAY_REV_20": "与我方 reversal_1m 同属反转族，但只用日内腿（close/open）",
}

VAR = {
    "AMIHUD_20": [("daily_return", "复权日收益率"), ("total_turnover", "日成交额")],
    "TURNOVER_20": [("turnover_rate", "日换手率")],
    "TURNOVER_CHANGE": [("turnover_rate", "日换手率（20日 / 252日两个窗口）")],
    "TURNOVER_VOL_60": [("turnover_rate", "日换手率")],
    "NRET_20": [("open", "开盘价（复权基准）"), ("prev_close", "前一交易日收盘价")],
    "INTRADAY_REV_20": [("open", "开盘价（复权基准）"), ("close", "收盘价（复权基准）")],
    "AMPLITUDE_20": [("high", "最高价（复权基准）"), ("low", "最低价（复权基准）"),
                     ("prev_close", "前一交易日收盘价")],
    "SHADOW_RATIO_20": [("high", "最高价（复权基准）"), ("low", "最低价（复权基准）"),
                        ("close", "收盘价（复权基准）")],
    "PLUS_20": [("high", "最高价（复权基准）"), ("low", "最低价（复权基准）"),
                ("close", "收盘价（复权基准）"), ("prev_close", "前一交易日收盘价")],
    "KPLUS_20": [("high", "最高价（复权基准）"), ("low", "最低价（复权基准）"),
                 ("close", "收盘价（复权基准）"), ("prev_close", "前一交易日收盘价"),
                 ("open", "开盘价（复权基准）")],
    "IVOL_60_MKT": [("daily_return", "复权日收益率"), ("index_return", "沪深300指数日收益率")],
}


def fnum(s: str):
    s = (s or "").strip()
    if s in ("", "—", "-", "N/A"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def build() -> list[dict]:
    gaps = [r for r in csv.DictReader(open(GAPS, encoding="utf-8"))
            if r.get("computable_now") == "Y"]
    cur = {r["因子ID"]: r for r in csv.DictReader(open(CUR, encoding="utf-8-sig"))}
    dic = {r["factor"]: r for r in csv.DictReader(open(DIC, encoding="utf-8-sig"))}

    recs = []
    for g in gaps:
        fid = g["factor_id"]
        if fid not in NAME:
            continue
        c, d = cur.get(fid, {}), dic.get(fid, {})
        ic, t, icir, net = fnum(d.get("ic", "")), fnum(d.get("t", "")), fnum(d.get("icir", "")), fnum(d.get("net", ""))
        direction = "negative" if (ic is not None and ic < 0) else "positive"
        nxt = (d.get("next_step") or "").strip()
        issues = [
            "我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准",
            f"catalog 自身复现状态「{(d.get('status') or '').strip()}」" + (f"；其 next_step：{nxt}" if nxt else ""),
            "点时规则：catalog 注明「" + ((c.get("点时可用规则") or "").strip() or "截至决策时点") + "」",
        ]
        if (c.get("A股实施注意事项") or "").strip():
            issues.append("catalog 实施注意：" + c["A股实施注意事项"].strip())
        if fid in OVERLAP_NOTE:
            issues.append(OVERLAP_NOTE[fid])

        rec = make_record(
            factor_name=NAME[fid],
            category=CATEGORY[fid],
            calc_expr=CALC[fid],
            normalized_formula=CALC[fid],
            raw_formula=(c.get("标准计算定义（候选口径）") or g["formula_panel_fields"]).strip(),
            definition=(c.get("标准计算定义（候选口径）") or "").strip(),
            financial_logic=LOGIC[fid],
            hypothesis_tag="公开因子库-" + CATEGORY[fid].replace("因子", ""),
            source_title="A股中低频因子库（Hanming-C/factor-catalog）",
            authors_institution="Hanming-C (GitHub factor-catalog)",
            source_url=CATALOG_URL,
            source_page_table=f"factor-library/A股中低频因子库.csv（因子ID={fid}）+ factor-library/因子字典.csv 实测列",
            variables=[{"symbol": s, "meaning": m} for s, m in VAR[fid]],
            required_data=[
                {"field": "A股日频行情（" + ((c.get("原始数据字段") or "").strip() or "价量") + "）",
                 "data_category": "行情量价", "availability": "常规公开/本地库可得"},
            ],
            frequency="日频",
            market="A股",
            sample_period="2020–2026（catalog 自报复现：CSI300 真实面板，deterministic_validation）",
            reported_metrics={
                "is_author_claimed": True,
                "metric_scope": "single_factor",
                "ic_mean": ic,
                "icir": icir,
                "t_stat": t,
                "rank_ic_mean": None,
                "long_short_annual_return": None,
                "net_annual": net,
                "source_quote": f"catalog_dictionary_1125.csv（factor={fid}）: ic={d.get('ic', '')}, t={d.get('t', '')}, "
                                f"icir={d.get('icir', '')}, net={d.get('net', '')}, evidence={d.get('evidence', '')}",
            },
            access_status="public_prose_archive",
            evidence_level="metadata",
            source_type="公开因子库",
            direction=direction,
            direction_basis=f"catalog 自报复现实测 IC={ic}（ICIR={icir}, t={t}），方向按 IC 符号记为 {direction}",
            version_label="catalog_definition",
            screening_status="needs_human_review",
            needs_human_review_reasons=["证据来自外部因子库的元数据行（无原文全文），需按本地 8 门重算再定级"],
            open_issues=issues,
        )
        rec["abstract"] = (LOGIC[fid] + " 外部定义：" + (c.get("标准计算定义（候选口径）") or "").strip())
        rec["evidence_tier"] = "single_factor_metric" if ic is not None else "model_level_only"
        recs.append(rec)
    return recs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    recs = build()
    have = {r.get("factor_name") for r in json.loads(DICT.read_text(encoding="utf-8"))}
    todo = [r for r in recs if r["factor_name"] not in have]
    print(f"可算缺口 {len(recs)} 条 | 已在我方字典 {len(recs) - len(todo)} | 待补 {len(todo)}")
    for r in todo:
        print(f"  {r['factor_name']:16s} {r['direction']:9s} {r['calc_expr']}")
    if not args.apply:
        return 0
    if not todo:
        print("无需写入（幂等）")
        return 0

    reports = run_validator(todo)
    print("validator:", summarize(reports))
    for rec, rep in zip(todo, reports):
        rec["screening_status"] = rep.get("recommended_status", rec["screening_status"])
        rec["validator_report"] = rep
    print("status:", Counter(r["screening_status"] for r in todo))

    store = Store(ROOT / "data" / "candidates.db")
    counts = Counter(store.upsert(r) for r in todo)
    print("store:", dict(counts), store.stats())
    store.log_run("public_factor_lib", "round5 (factor-catalog 可算缺口 6 条)", len(todo),
                  counts.get("inserted", 0), "第五轮·跨源缺口补录")

    OUT.write_text(json.dumps(todo, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", OUT)

    proc = subprocess.run(
        [sys.executable, str(QFS / "scripts" / "add_dict_factors.py"),
         "--factors", str(OUT), "--dict", str(DICT), "--src-type", "公开因子库",
         "--include-rejected"],
        capture_output=True, text=True,
    )
    print(proc.stdout.strip()[-400:])
    if proc.returncode != 0:
        print(proc.stderr[-500:], file=sys.stderr)
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
