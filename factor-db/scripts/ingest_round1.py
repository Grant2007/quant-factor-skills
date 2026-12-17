# -*- coding: utf-8 -*-
"""Round-1 ingest: validate -> dedupe -> store -> export.

Usage: python scripts/ingest_round1.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from qfdb.store import Store  # noqa: E402
from qfdb.validate import run_validator, summarize  # noqa: E402
import round1_records  # noqa: E402


def main():
    recs = round1_records.build()
    print(f"[1/4] extracted records: {len(recs)}")

    reports = run_validator(recs)
    print("[2/4] validator:", summarize(reports))

    # fold validator recommendation back into each record
    for rec, rep in zip(recs, reports):
        rec["screening_status"] = rep.get("recommended_status", rec["screening_status"])
        reasons = list(rep.get("needs_human_review_reasons", []))
        # our own extra guard: a metric that is model-level is NOT single-factor evidence
        if rec.get("evidence_tier") == "model_level_only":
            reasons.append("实证指标为模型层（非该单因子），需补单因子 IC/分层检验后方可升级为合格候选")
            if rec["screening_status"] == "qualified_candidate":
                rec["screening_status"] = "needs_human_review"
        rec["needs_human_review_reasons"] = list(dict.fromkeys(reasons))
        rec["validator_report"] = rep

    store = Store(ROOT / "data" / "candidates.db")
    counts = {"inserted": 0, "duplicate": 0, "variant": 0}
    for rec in recs:
        counts[store.upsert(rec)] += 1
    print("[3/4] store:", counts, store.stats())

    store.log_run("arxiv+keypages", "round1 (5 papers, 75 definitions)", len(recs),
                  counts["inserted"], "首轮入库")
    out = ROOT / "data" / "raw" / "round1_validated.json"
    out.write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[4/4] wrote {out}")

    # per-status + per-source table
    from collections import Counter
    print("status:", Counter(r["screening_status"] for r in recs))
    print("source:", Counter(r["source_title"][:38] for r in recs))
    print("category:", Counter(r["category"] for r in recs))


if __name__ == "__main__":
    main()
