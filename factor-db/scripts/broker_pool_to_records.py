# -*- coding: utf-8 -*-
"""broker_pool_to_records.py — 把候选池里「非跟踪类」研报补进因子字典（增量接线）。

背景（2026-12-21 盘点）：
  `broker_search.py` 抓到的候选池有 88 条，但只有 9 条进了因子字典；
  - 46 条 is_diary=True（周报/定期跟踪）按 SKILL 02 的既有设计走 `tracking_leads` 表，
    不进 factors 主表（它们没有 calc_expr，进主表会稀释真因子）；
  - 剩下 33 条 is_diary=False 是「真研报」却卡在池子里 —— 因为没有脚本把
    候选池 → 标准记录这一步接上（round2 的记录是手写种子，只有 9 条）。

本脚本只做**确定性转换**，不做语义判断：
  * 每条候选 → 一条 v2.5 标准记录（复用 qfdb.broker_seeds.base_record）；
  * calc_expr 一律写「待公式：…（慧博公开摘要未给算式）」→ 会被验判为 rejected，
    并按 `--include-rejected` 以 `dict_tier=dictionary_only` 收录（宽进容纳口径：
    字典求全，验证门再严筛）；
  * factor_name 用 `hibor_<url sha1 前 8 位>`，稳定可复算，不与已有 86 条冲突；
  * 幂等：以 source_url 判重，已在字典里的跳过。

用法: python scripts/broker_pool_to_records.py            # 只报告
      python scripts/broker_pool_to_records.py --apply
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]      # .../qfs/factor-db
QFS = ROOT.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from qfdb.broker_seeds import base_record, pick_category, tier_from_metrics  # noqa: E402
from qfdb.store import Store  # noqa: E402
from qfdb.validate import run_validator, summarize  # noqa: E402

CAND = ROOT / "data" / "raw" / "broker_candidates.json"
DICT = QFS / "factor_dict.json"
OUT = ROOT / "data" / "raw" / "round3_broker_pool_validated.json"

COMMON_DATA = [
    {"field": "A股日频行情（开高低收/成交量/换手率/流通市值）", "data_category": "行情量价",
     "availability": "常规公开/本地库可得"},
    {"field": "季度财报（按公告日 PIT 合并）", "data_category": "财务基本面",
     "availability": "常规公开/本地库可得"},
]


def name_of(url: str) -> str:
    return "hibor_" + hashlib.sha1(url.encode("utf-8")).hexdigest()[:8]


_NEG_WORDS = ("看空", "负向", "反向", "做空", "空头")
_POS_WORDS = ("看多", "正向", "做多", "多头")


def direction_basis_of(abstract: str) -> str:
    """给 direction_basis 一个如实、可核对的赋值（券商摘要多数没写方向）。

    base_record 的 direction 默认是 positive；若 direction_basis 留空，
    下游会误以为「有依据」，所以要显式写明是「摘要就这么说」还是「schema 默认值」。
    """
    txt = abstract or ""
    neg = [w for w in _NEG_WORDS if w in txt]
    pos = [w for w in _POS_WORDS if w in txt]
    if pos and not neg:
        return "慧博公开摘要含「看多」措辞（择时/信号类）；direction=positive 按原文措辞记录，待 PDF 正文核实"
    if neg and pos:
        return "摘要同时出现「看多/看空」（择时信号随市况切换）；direction=positive 为 schema 默认值，待 PDF 正文核实"
    if neg:
        return "慧博公开摘要仅含「看空」措辞；方向待 PDF 正文核实"
    return "慧博公开摘要未给方向表述；positive 为 schema 默认值，待 PDF 正文核实"


def build(cands: list[dict], dict_records: list[dict]) -> list[dict]:
    have = {r.get("source_url") for r in dict_records if r.get("source_type") == "券商研报"}
    recs = []
    for c in cands:
        if c.get("is_diary") or c.get("url") in have:
            continue
        abs_txt = (c.get("abstract_long") or c.get("abstract") or "").strip()
        if not abs_txt:
            continue
        title = c.get("title", "")
        rec = base_record(
            factor_name=name_of(c["url"]),
            cand=c,
            abstract=abs_txt,
            calc_expr=f"待公式：{title[:60]}（慧博公开摘要未给完整算式，需 PDF 原文）",
            category=pick_category(title + " " + abs_txt[:80]),
            required_data=COMMON_DATA,
            source_page=f"慧博摘要（{c.get('date', '')}，{c.get('pages', '?')}页）",
            direction_basis=direction_basis_of(abs_txt),
        )
        rec["abstract"] = abs_txt
        rec["evidence_tier"] = tier_from_metrics(rec["reported_metrics"])
        recs.append(rec)
    return recs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="写入 DB / JSON / 因子字典")
    args = ap.parse_args()

    cands = json.loads(CAND.read_text(encoding="utf-8"))
    dict_records = json.loads(DICT.read_text(encoding="utf-8")) if DICT.exists() else []
    recs = build(cands, dict_records)

    have = {r.get("source_url") for r in dict_records if r.get("source_type") == "券商研报"}
    n_have = sum(1 for c in cands if c.get("url") in have)
    n_diary = sum(1 for c in cands if c.get("is_diary"))
    n_empty = sum(1 for c in cands if not c.get("is_diary") and c.get("url") not in have
                  and not (c.get("abstract_long") or c.get("abstract") or "").strip())
    print(f"候选池 {len(cands)} 条 | 待接入 {len(recs)} 条 "
          f"(跳过 diary={n_diary}、已在字典={n_have}、无摘要={n_empty})")
    if not recs:
        return 0
    print("category:", Counter(r["category"] for r in recs))
    print("name 样例:", [r["factor_name"] for r in recs[:3]])

    if not args.apply:
        return 0

    reports = run_validator(recs)
    print("validator:", summarize(reports))
    for rec, rep in zip(recs, reports):
        rec["screening_status"] = rep.get("recommended_status", rec["screening_status"])
        rec["validator_report"] = rep

    store = Store(ROOT / "data" / "candidates.db")
    counts = Counter(store.upsert(r) for r in recs)
    print("store:", dict(counts), store.stats())
    store.log_run("hibor+prose", "round3 (候选池非跟踪类 33 条增量接线)", len(recs),
                  counts.get("inserted", 0), "第三轮·券商候选池接线")

    OUT.write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", OUT)

    proc = subprocess.run(
        [sys.executable, str(QFS / "scripts" / "add_dict_factors.py"),
         "--factors", str(OUT), "--dict", str(DICT), "--src-type", "券商研报",
         "--include-rejected"],
        capture_output=True, text=True,
    )
    print(proc.stdout.strip()[-400:])
    if proc.returncode != 0:
        print(proc.stderr[-500:], file=sys.stderr)
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
