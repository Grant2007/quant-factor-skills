# -*- coding: utf-8 -*-
"""Export everything: dict CSV, factorlab JSON, dashboard payload (+ file:// wrapper)."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from qfdb.store import Store  # noqa: E402
from qfdb.export import export_dict_csv, export_factorlab  # noqa: E402
from qfdb.dashboard_data import build_payload  # noqa: E402

PAPERS = [
    {"title": "Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage",
     "authors": "Junchi Shen", "year": "2026-07", "url": "https://arxiv.org/abs/2607.20168",
     "sample": "2010-01~2026-03 日频；PIT 前450只流通市值 A股池；标签=未来20交易日收益",
     "headline_metric": "Ridge(top-8) mean IC 0.0494 / ICIR 0.247；量子核未展现优势（ΔIC +0.0004, p=0.94）"},
    {"title": "LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction",
     "authors": "Namhyoung Kim, Jiwon Park, Yosep Na, Jae Wook Song (Hanyang Univ.)", "year": "2026-12",
     "url": "https://arxiv.org/abs/2612.23417", "sample": "CSI 300 与 S&P 500，测试期 2022–2024，日频",
     "headline_metric": "CSI 300 RankIC 0.0773 / RankICIR 0.4326（模型层）；11 描述符 × 5 窗口 = 165 语言锚"},
    {"title": "From language-model stock rankings to testable economic rules: A computational audit",
     "authors": "Shuai Wu, Xue Li, Zhijun Wang, Bolun Liu, Weilin Cai", "year": "2026-10",
     "url": "https://arxiv.org/abs/2610.01213", "sample": "SSE50/CSI300/CSI500，72 个月度持有期，10bp 成本",
     "headline_metric": "9 特征等权组合 CSI300 净年化 8.99%、Sharpe 0.60；LLM 排名未显著战胜等权因子"},
    {"title": "Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market",
     "authors": "Xiao Han (Emory), Yao Xiao (Georgia Tech), Zhen Zhang (UPenn), Moxuan Zheng (NYU)", "year": "2026-06",
     "url": "https://arxiv.org/abs/2606.12843", "sample": "2009–2019 月度面板，3,199 股 / 254,854 股月",
     "headline_metric": "XGBoost mean AUC 0.547，rank IC 0.119，ICIR 1.12 (t=8.26)；13 特征 SHAP 排序"},
    {"title": "Hierarchical AI Multi-Agent Fundamental Investing: Evidence from China's A-Share Market",
     "authors": "Chujun He 等 (HKU / HKUST)", "year": "2025-10", "url": "https://arxiv.org/abs/2510.21147",
     "sample": "CSI 300 成分股，日频；训练/测试分段回测",
     "headline_metric": "技术指标单策略测试期 Sharpe：KDJ 0.78 / MACD 0.60 / RSI 0.05；多智能体框架 Sharpe 1.96"},
]


def main():
    store = Store(ROOT / "data" / "candidates.db"
                  )
    recs = store.all_records()
    # ⑥ 正式入库：把 factors/LINEAGE.json 的冻结信息合并进记录（只在内存里做投影，
    # 不回写 DB —— 冻结是 ⑥ 的产物，真源仍是 factor_dict.json + factors/）
    lin_path = ROOT / "factors" / "LINEAGE.json"
    if lin_path.exists():
        try:
            entries = json.loads(lin_path.read_text(encoding="utf-8")).get("entries", [])
            by_name = {e["factor_name"]: e for e in entries}
            for r in recs:
                e = by_name.get(r["factor_name"])
                if e:
                    r["frozen_version"] = e.get("frozen_version")
                    r["frozen_at"] = e.get("frozen_at")
                    r["record_sha256"] = e.get("record_sha256")
                    r["frozen_file"] = e.get("frozen_file")
        except Exception as exc:      # 冻结文件损坏不该挡住导出
            print("LINEAGE 读取失败，跳过冻结字段:", exc)
    n = export_dict_csv(recs, ROOT / "exports" / "因子字典_候选.csv")
    m = export_factorlab(recs, ROOT / "exports" / "factorlab_ready.json")
    out = ROOT / "dashboard" / "factors.json"
    prev = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    payload = build_payload(recs, store.stats(), out, PAPERS)
    # 2026-12-24 二十期：合格因子池单独落一个文件（八门全过 = 可作策略基础）
    pool_path = ROOT / "exports" / "qualified_pool.json"
    pool_path.write_text(json.dumps(payload["pool"], ensure_ascii=False, indent=1),
                         encoding="utf-8")
    # 券商周报/跟踪类 → 只作为「跟踪线索」附在 payload，不进 factors（无公式、无单因子 IC）
    tl_path = ROOT / "data" / "raw" / "tracking_leads.json"
    if tl_path.exists():
        leads = json.loads(tl_path.read_text(encoding="utf-8"))
        payload["tracking"] = [
            {k: l.get(k) for k in ("date", "org", "title", "report_type", "pages", "url",
                                   "factor_vocab", "metric_quotes", "abstract")}
            for l in leads
        ]
    else:
        payload["tracking"] = []
    # keep the previous stamp when the payload is otherwise identical -> re-runs stay byte-stable
    # (both sides must drop generated_at: payload carries it as None, prev as a string)
    strip = lambda d: {k: v for k, v in d.items() if k != "generated_at"}
    same = strip(prev) == strip(payload)
    payload["generated_at"] = (prev.get("generated_at") if same and prev.get("generated_at")
                               else datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"))
    body = json.dumps(payload, ensure_ascii=False, indent=1)
    out.write_text(body, encoding="utf-8")
    (ROOT / "dashboard" / "factors.js").write_text(
        "window.FACTOR_DATA = " + json.dumps(payload, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"csv={n} factorlab={m} dashboard={len(payload['factors'])}")
    print("statuses:", payload["dictionary"]["statuses"])


if __name__ == "__main__":
    main()
