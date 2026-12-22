# -*- coding: utf-8 -*-
"""demote_tracking_records.py — 把「跟踪/观市」类占位记录从因子字典改判到 tracking_leads。

背景（2026-12-22）：
  字典里还有 30 条 `calc_expr` 是「待公式」占位，其中 22 条的来源是周报/月报/定期跟踪/
  择时观点类研报（慧博摘要只给「本周哪个因子好」「仓位多少」这类当期数值，本来就没有公式）。
  按 factor-db/README 的既有设计，这类研报走 `tracking_leads` 表、不进 factors 主表
  （见 scripts/broker_tracking.py 的 docstring）——它们当初被 broker_pool_to_records.py
  按 is_diary=False 误收进主表，因为 pool 里的 is_diary 只标了 46 条周报。

本脚本做三件事（幂等）：
  1) factor_dict.json 删除这 22 条（保留 97 条真因子/真研报）；
  2) candidates.db: factors 表删除这些因子 + 其 review_queue 挂起项；
  3) 写入 tracking_leads 表（与 broker_tracking.py 同表同 lead_key 口径），并导出
     data/raw/tracking_leads_demoted.json —— broker_tracking.py 会把它并进 leads，
     保证 pipeline 重跑不会把这 22 条丢掉。

用法： python factor-db/scripts/demote_tracking_records.py            # 只报告
       python factor-db/scripts/demote_tracking_records.py --apply
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QFS = ROOT.parent
sys.path.insert(0, str(ROOT))

from qfdb.store import Store, now  # noqa: E402

DICT = QFS / "factor_dict.json"
CAND = ROOT / "data" / "raw" / "broker_candidates.json"
OUT = ROOT / "data" / "raw" / "tracking_leads_demoted.json"

# 跟踪/观市类研报标题特征（与公告的「剩余 30 = 22 跟踪类 + 8 其他」口径一致）
TRACK_WORDS = ("跟踪", "观市", "择时观点", "周度", "周报", "月报", "月度报告",
               "定期", "双周", "配置视野", "掘基", "金融工程定期")

VOCAB = ("估值", "动量", "反转", "波动率", "低波", "换手", "流动性", "规模", "成长", "质量",
         "盈利", "股息", "红利", "情绪", "拥挤度", "Barra", "风格", "行业轮动", "预期",
         "超预期", "技术", "量价", "资金", "价值", "大小盘", "防御")

LEAD_COLS = ("lead_key, date, org, title, report_type, url, factor_vocab, "
             "metric_quotes, abstract, lead_json, first_seen, last_seen")


def is_tracking(rec: dict) -> bool:
    """占位公式 + 标题命中跟踪类词 → 该改判。"""
    if "待公式" not in (rec.get("calc_expr") or ""):
        return False
    title = rec.get("source_title") or ""
    return any(w in title for w in TRACK_WORDS)


def to_lead(rec: dict, cand: dict) -> dict:
    abs_txt = (cand.get("abstract_long") or cand.get("abstract") or rec.get("abstract") or "")
    text = f"{cand.get('title', '')} {abs_txt} {cand.get('abstract', '')}"
    return {
        "date": cand.get("date", ""),
        "org": cand.get("org", ""),
        "title": cand.get("title") or rec.get("source_title", ""),
        "author": cand.get("author", ""),
        "pages": cand.get("pages"),
        "url": cand.get("url") or rec.get("source_url", ""),
        "factor_vocab": [v for v in VOCAB if v in text],
        "metric_quotes": [],
        "abstract": abs_txt[:400],
        "report_type": next((k for k in ("周报", "月报", "日报", "定期报告", "跟踪")
                             if k in (cand.get("title") or "")), "定期跟踪"),
        "demoted_from_factor_dict": True,
        "demoted_factor_name": rec.get("factor_name", ""),
        "demoted_reason": "跟踪/观市类研报：慧博摘要只给当期数值、无因子公式（待公式占位）",
    }


def lead_key(l: dict) -> str:
    return hashlib.sha256(
        (l["date"] + "|" + l["org"] + "|" + l["title"]).encode("utf-8")).hexdigest()[:16]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    records = json.loads(DICT.read_text(encoding="utf-8"))
    cands = json.loads(CAND.read_text(encoding="utf-8"))
    by_url = {c.get("url"): c for c in cands}

    demote = [r for r in records if is_tracking(r)]
    keep = [r for r in records if not is_tracking(r)]
    names = [r["factor_name"] for r in demote]

    print(f"字典 {len(records)} 条 → 改判 {len(demote)} 条 → 保留 {len(keep)} 条")
    print("改判清单:", ", ".join(names))
    missing_cand = [n for n, r in zip(names, demote) if r.get("source_url") not in by_url]
    print("候选池里找不到对应 url 的:", missing_cand or "无")
    if not args.apply:
        return 0

    # 1) 字典删这 22 条
    DICT.write_text(json.dumps(keep, ensure_ascii=False, indent=1) + "\n",
                    encoding="utf-8", newline="\n")

    # 2) 写 tracking_leads + 删 factors/review_queue
    store = Store(ROOT / "data" / "candidates.db")
    leads = []
    ins = 0
    for r in demote:
        c = by_url.get(r.get("source_url"), {})
        l = to_lead(r, c)
        leads.append(l)
        key = lead_key(l)
        blob = json.dumps(l, ensure_ascii=False)
        row = store.conn.execute(
            "SELECT id, lead_json FROM tracking_leads WHERE lead_key=?", (key,)).fetchone()
        if row:
            if row["lead_json"] != blob:
                store.conn.execute(
                    "UPDATE tracking_leads SET lead_json=?, factor_vocab=?, last_seen=? WHERE id=?",
                    (blob, ",".join(l["factor_vocab"]), now(), row["id"]))
        else:
            store.conn.execute(
                f"INSERT INTO tracking_leads({LEAD_COLS}) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                (key, l["date"], l["org"], l["title"], l["report_type"], l["url"],
                 ",".join(l["factor_vocab"]), ",".join(l["metric_quotes"]), l["abstract"],
                 blob, now(), now()))
            ins += 1

    # 删 factors 表里这 22 条 + 挂起 review_queue
    del_ids = []
    for n in names:
        row = store.conn.execute(
            "SELECT id FROM factors WHERE factor_name=?", (n,)).fetchone()
        if row:
            del_ids.append(row["id"])
            store.conn.execute("DELETE FROM factors WHERE id=?", (row["id"],))
            store.conn.execute("DELETE FROM review_queue WHERE factor_id=?", (row["id"],))
    store.conn.commit()
    n_tl = store.conn.execute("SELECT COUNT(*) FROM tracking_leads").fetchone()[0]
    n_f = store.conn.execute("SELECT COUNT(*) FROM factors").fetchone()[0]
    print(f"tracking_leads inserted {ins}, total {n_tl} | factors deleted {len(del_ids)}, left {n_f}")

    # 3) 归档清单：按 lead_key 合并，重跑（此时字典里已无这 22 条）不得把档案冲成空
    existing = []
    if OUT.exists():
        existing = json.loads(OUT.read_text(encoding="utf-8")) or []
    merged = {lead_key(l): l for l in existing}
    new_keys = 0
    for l in leads:
        k = lead_key(l)
        if k not in merged:
            new_keys += 1
        merged[k] = l
    OUT.write_text(json.dumps(list(merged.values()), ensure_ascii=False, indent=1) + "\n",
                   encoding="utf-8", newline="\n")
    print(f"archive: +{new_keys} new, total {len(merged)} -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
