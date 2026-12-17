# -*- coding: utf-8 -*-
"""Round-2 (券商研报) ingest: validate -> dedupe -> store -> export.

和 round1 走同一套闸门（qfs/04/factor_validator.py）与同一张表（data/candidates.db），
所以券商研报的记录与高校论文记录**格式完全一致**，后续 dashboard / FactorLab 不用改格式。

用法: python scripts/ingest_round2.py
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from qfdb.store import Store  # noqa: E402
from qfdb.validate import run_validator, summarize  # noqa: E402
from qfdb.broker_seeds import tier_from_metrics  # noqa: E402
import round2_broker_records  # noqa: E402


def main() -> int:
    recs = round2_broker_records.build()
    print(f"[1/4] broker records: {len(recs)}")

    # 券商记录的 reported_metrics 是在 add() 之后覆写的，等级必须在这里重算
    for rec in recs:
        rec["evidence_tier"] = tier_from_metrics(rec.get("reported_metrics", {}))

    reports = run_validator(recs)
    print("[2/4] validator:", summarize(reports))

    for rec, rep in zip(recs, reports):
        rec["screening_status"] = rep.get("recommended_status", rec["screening_status"])
        reasons = list(rep.get("needs_human_review_reasons", []))
        if rec.get("evidence_level") == "prose_archive":
            reasons.append("证据为 prose 级（慧博公开摘要/详情页），未取得 PDF 全文")
        if rec.get("evidence_tier") == "model_level_only":
            reasons.append("实证指标为模型层（非该单因子），需补单因子 IC 后方可升级")
            if rec["screening_status"] == "qualified_candidate":
                rec["screening_status"] = "needs_human_review"
        rec["needs_human_review_reasons"] = list(dict.fromkeys(reasons))
        rec["validator_report"] = rep

    store = Store(ROOT / "data" / "candidates.db")
    counts = {"inserted": 0, "duplicate": 0, "variant": 0}
    for rec in recs:
        counts[store.upsert(rec)] += 1
    print("[3/4] store:", counts, store.stats())

    store.log_run("hibor+prose", "round2 (券商研报 慧博金融工程 公开摘要)", len(recs),
                  counts["inserted"], "第二轮·券商研报方向")

    out = ROOT / "data" / "raw" / "round2_broker_validated.json"
    out.write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[4/4] wrote {out}")
    print("status:", Counter(r["screening_status"] for r in recs))
    print("category:", Counter(r["category"] for r in recs))
    print("evidence:", Counter(r["evidence_level"] for r in recs))
    print("tier:", Counter(r.get("evidence_tier") for r in recs))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
