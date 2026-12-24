# -*- coding: utf-8 -*-
"""把 6 条新候选（5 条 WorldQuant Alpha101 + 1 条长期动量 MOM_24_1）写成标准记录。

来源事实全部来自本地已入库的 `data/raw/external/catalog_dictionary_1125.csv`
（华泰证券《华泰单因子测试之海量技术因子》/ Kakushadze 2016），不编数字：
  * 公式 = catalog 的 formula 列原文，只把字段名换成面板 ASCII 名（RANK/CORR/COV/MAX/SUM/DELAY）；
  * 指标 = catalog 自报的 Rank IC 均值 / IC_IR（`is_author_claimed=true`，不是我们算的）；
  * 方向 = 按 catalog 自报 IC 符号（原文都带 "-1 *"，故为负向）。
输出 `data/raw/round6_wq_records.json`，再交给 add_dict_factors.py 入库。

用法: python scripts/round6_wq_records.py
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QFS = ROOT.parent
sys.path.insert(0, str(ROOT))

from qfdb.records import make_record  # noqa: E402

EXT = ROOT / "data" / "raw" / "external"
DIC = EXT / "catalog_dictionary_1125.csv"
OUT = ROOT / "data" / "raw" / "round6_wq_records.json"

SRC_TITLE = "华泰证券《华泰单因子测试之海量技术因子》（华泰多因子11）2019-05-21，林晓明、陈烨、李子钰 / Kakushadze (2016)《101 Formulaic Alphas》arXiv:1601.00991"
SRC_URL = "https://arxiv.org/pdf/1601.00991"

# catalog 因子ID -> (我方 factor_name, 面板口径 calc_expr, 分类, 中文逻辑)
SPEC = {
    "WorldQuant Alpha#3": {
        "name": "wq_alpha3",
        "calc": "-1 * RANK(CORR(RANK(OPEN), RANK(VOLUME), 10))",
        "category": "技术/价量相关性",
        "logic": "开盘价与成交量的横截面秩相关性取负：开盘相对全市场的强弱与成交活跃度越同向，未来收益越低。",
        "vars": [("OPEN", "开盘价"), ("VOLUME", "成交量")],
    },
    "WorldQuant Alpha#13": {
        "name": "wq_alpha13",
        "calc": "-1 * RANK(COV(RANK(CLOSE), RANK(VOLUME), 5))",
        "category": "技术/价量相关性",
        "logic": "收盘价秩与成交量秩的 5 日滚动协方差取负：价格分位与成交分位共同走高（放量上涨）的股票被看低。",
        "vars": [("CLOSE", "收盘价"), ("VOLUME", "成交量")],
    },
    "WorldQuant Alpha#16": {
        "name": "wq_alpha16",
        "calc": "-1 * RANK(COV(RANK(HIGH), RANK(VOLUME), 5))",
        "category": "技术/价量相关性",
        "logic": "最高价秩与成交量秩的 5 日滚动协方差取负：日内高点与放量同步的股票次月偏弱。",
        "vars": [("HIGH", "最高价"), ("VOLUME", "成交量")],
    },
    "WorldQuant Alpha#44": {
        "name": "wq_alpha44",
        "calc": "-1 * CORR(HIGH, RANK(VOLUME), 5)",
        "category": "技术/价量相关性",
        "logic": "最高价与成交量秩的 5 日滚动相关系数取负：量价同向（价升量增）的股票被看低。",
        "vars": [("HIGH", "最高价"), ("VOLUME", "成交量")],
    },
    "WorldQuant Alpha#15": {
        "name": "wq_alpha15",
        "calc": "-1 * SUM(RANK(CORR(RANK(HIGH), RANK(VOLUME), 3)), 3)",
        "category": "技术/价量相关性",
        "logic": "最高价秩与成交量秩的 3 日相关系数取横截面秩后再 3 日求和并取负：短窗口量价共振越强的股票越弱。",
        "vars": [("HIGH", "最高价"), ("VOLUME", "成交量")],
    },
    "长期动量 MOM_24_1": {
        "name": "mom_24_1",
        "calc": "DELAY(CLOSE, 21) / DELAY(CLOSE, 504) - 1",
        "category": "动量与反转因子",
        "logic": "24 个月长期动量、跳过最近 1 个月：close(t−21)/close(t−504)−1，长期趋势延续。",
        "vars": [("CLOSE", "收盘价（复权）")],
    },
}


def fnum(s: str):
    s = (s or "").strip()
    if s in ("", "—", "-", "N/A", "未披露"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def build() -> list[dict]:
    rows = {r["factor"].strip(): r for r in csv.DictReader(open(DIC, encoding="utf-8-sig"))}
    out = []
    for fid, s in SPEC.items():
        r = rows.get(fid)
        if r is None:
            raise KeyError(f"catalog 里找不到 {fid}")
        ic = fnum(r.get("ic"))
        icir = fnum(r.get("icir"))
        basis = (r.get("icir_basis") or "").strip()
        rec = make_record(
            factor_name=s["name"],
            category=s["category"],
            calc_expr=s["calc"],
            normalized_formula=s["calc"],
            raw_formula=(r.get("formula") or "").strip(),
            definition=(r.get("formula") or "").strip(),
            financial_logic=s["logic"],
            hypothesis_tag="公开因子库-" + s["category"].replace("因子", ""),
            source_title=SRC_TITLE,
            authors_institution="华泰证券 / WorldQuant (Kakushadze 2016)",
            source_url=SRC_URL,
            source_page_table=f"catalog_dictionary_1125.csv（factor={fid}）p13 图表7",
            variables=[{"symbol": k, "meaning": v} for k, v in s["vars"]],
            required_data=[{
                "field": "A股日频价量（" + (r.get("data") or "").strip() + "）",
                "data_category": "行情量价",
                "availability": "常规公开/本地 32 列面板可得",
            }],
            frequency="日频",
            market="A股",
            sample_period="华泰测试区间 2010-01-04 ~ 2019-04-30（全A，T=20 月频，未中性化）；我方拟用 2020-01 ~ 2026-08 面板独立重算",
            reported_metrics={
                "is_author_claimed": True,
                "metric_scope": "single_factor",
                "ic_mean": (ic / 100.0) if ic is not None else None,   # catalog 的 ic 是百分数口径
                "rank_ic_mean": None,
                "icir": icir,
                "t_stat": None,
                "long_short_annual_return": None,
                "net_annual": fnum(r.get("net")),
                "source_quote": f"catalog_dictionary_1125.csv（factor={fid}）: ic={r.get('ic')}, icir={r.get('icir')}, {basis}",
            },
            access_status="public_prose_archive",
            evidence_level="metadata",
            source_type="券商研报",
            direction="negative" if (ic is not None and ic < 0) or (r.get("formula") or "").strip().startswith("-1") else "positive",
            direction_basis="catalog 公式以 -1 * 开头且自报复现 Rank IC 为正（原文口径 ic=" + str(r.get("ic")) + " 已含方向符号）",
            version_label="catalog_definition",
            screening_status="needs_human_review",
            needs_human_review_reasons=["证据来自券商研报披露的 Rank IC/IC_IR（未自算），需按本地 8 门重算后定级"],
            open_issues=[
                "我方尚未自算：IC/IC_IR 为华泰研报披露值（is_author_claimed=true，2010–2019 全A、T=20 月频、未中性化），口径与本地面板（2020–2026、483,903 行）不同",
                "研报口径的 T=20 月频调仓未复刻：我方按日频面板逐日重算，不做 20 日降频",
                "catalog 的 ic 为百分数口径（如 4.96 表示 4.96%），入库时已除以 100 记为小数 IC",
            ],
        )
        rec["abstract"] = s["logic"] + " 原文公式：" + (r.get("formula") or "").strip()
        rec["evidence_tier"] = "single_factor_metric" if ic is not None else "model_level_only"
        out.append(rec)
    return out


def main() -> int:
    recs = build()
    OUT.write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", OUT, len(recs))
    for r in recs:
        print(f"  {r['factor_name']:12s} {r['direction']:8s} {r['calc_expr']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
