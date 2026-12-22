# -*- coding: utf-8 -*-
"""broker_tracking.py — 券商的「周报/月报/定期跟踪」类研报 → 跟踪线索表 (tracking_leads)。

为什么不进 factors 主表：
  * 这类研报不给公式、不给单因子 IC，给的是**当期数值**（「本周估值因子表现最好」「中证1000 增强
    年内超额 19.47%」）→ 属"市场状态观测"，不是"可复现因子定义"。
  * 按 SKILL 02「一条因子一份 calc_expr」的标准，它们没有 calc_expr 可写 → 进主表会稀释 86 条真因子。
  * 但它们的**价值在于时间序列**：连续几周看"哪个因子本周最有效"，是判断因子拥挤/衰减的一手证据
    （参考 practitioner 检查 4.3 衰减与拥挤）。
所以单独一张 `tracking_leads` 表，字段与 factors 的观测口径一致（date/org/title/factor_vocab/metric），
并且**不改** factors 的 86 条与 dashboard 的主数字。

输入：data/raw/broker_candidates.json（is_diary=true 的 46 条）
输出：data/candidates.db 的 tracking_leads 表 + data/raw/tracking_leads.json（可读快照）
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from qfdb.store import Store  # noqa: E402

CAND = ROOT / "data" / "raw" / "broker_candidates.json"
OUT = ROOT / "data" / "raw" / "tracking_leads.json"
# 2026-12-22：从因子字典改判过来的跟踪/观市类记录（见 demote_tracking_records.py）
DEMOTED = ROOT / "data" / "raw" / "tracking_leads_demoted.json"

# 因子/风格词汇表（只用于打标签，不推断结论）
VOCAB = ("估值", "动量", "反转", "波动率", "低波", "换手", "流动性", "规模", "成长", "质量",
         "盈利", "股息", "红利", "情绪", "拥挤度", "Barra", "风格", "行业轮动", "预期",
         "超预期", "技术", "量价", "资金", "价值", "大小盘", "防御")

# 绩效数字：只摘原文出现的，不补算
METRIC_PAT = re.compile(
    r"((?:年内|本周|本月|周|11月|12月|今年以来)[^，。；;]{0,6}超额[^，。；;]{0,12}"
    r"|超额收益率?[^，。；;]{0,14}"
    r"|IC均值[^，。；;]{0,10}|ICIR[^，。；;]{0,8}"
    r"|收益率为?-?[0-9.]+%|超额收益率为?-?[0-9.]+%)"
)


def vocab_hits(text: str) -> list[str]:
    return [v for v in VOCAB if v in text]


def metric_hits(text: str) -> list[str]:
    seen, out = set(), []
    for m in METRIC_PAT.findall(text):
        m = m.strip()
        if m and m not in seen:
            seen.add(m)
            out.append(m[:60])
    return out[:4]


def build() -> list[dict]:
    cands = json.loads(CAND.read_text(encoding="utf-8"))
    leads = []
    for c in cands:
        if not c.get("is_diary"):
            continue
        long_abs = c.get("abstract_long") or ""
        text = c["title"] + " " + long_abs + " " + c.get("abstract", "")
        leads.append({
            "date": c.get("date", ""),
            "org": c.get("org", ""),
            "title": c["title"],
            "author": c.get("author", ""),
            "pages": c.get("pages"),
            "url": c.get("url", ""),
            "factor_vocab": vocab_hits(text),
            "metric_quotes": metric_hits(text),
            "abstract": (long_abs or c.get("abstract", ""))[:400],
            "report_type": next((k for k in ("周报", "月报", "日报", "定期报告", "跟踪")
                                 if k in c["title"]), "定期跟踪"),
        })
    # 2026-12-22：并入从因子字典改判过来的跟踪/观市类线索（demote_tracking_records.py 产出），
    # 否则本脚本重跑会用「只取 is_diary=True」的结果把这 22 条覆盖掉。
    if DEMOTED.exists():
        try:
            extra = json.loads(DEMOTED.read_text(encoding="utf-8"))
        except Exception:
            extra = []
        have = {(l["date"], l["org"], l["title"]) for l in leads}
        for l in extra:
            if (l.get("date", ""), l.get("org", ""), l.get("title", "")) not in have:
                leads.append(l)
    return leads


def main() -> int:
    leads = build()
    store = Store(ROOT / "data" / "candidates.db")
    store.conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS tracking_leads (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_key  TEXT UNIQUE NOT NULL,   -- date|org|title 的 hash，用来去重
            date      TEXT, org TEXT, title TEXT, report_type TEXT,
            url       TEXT, factor_vocab TEXT, metric_quotes TEXT,
            abstract  TEXT, lead_json TEXT, first_seen TEXT, last_seen TEXT
        );
        """
    )
    ins = upd = 0
    import hashlib
    from qfdb.store import now
    for l in leads:
        key = hashlib.sha256(
            (l["date"] + "|" + l["org"] + "|" + l["title"]).encode("utf-8")).hexdigest()[:16]
        blob = json.dumps(l, ensure_ascii=False)
        row = store.conn.execute(
            "SELECT id, lead_json FROM tracking_leads WHERE lead_key=?", (key,)).fetchone()
        if row and row["lead_json"] == blob:
            continue
        if row:
            store.conn.execute(
                "UPDATE tracking_leads SET lead_json=?, factor_vocab=?, metric_quotes=?, last_seen=? WHERE id=?",
                (blob, ",".join(l["factor_vocab"]), ",".join(l["metric_quotes"]), now(), row["id"]))
            upd += 1
        else:
            store.conn.execute(
                """INSERT INTO tracking_leads(lead_key, date, org, title, report_type, url,
                       factor_vocab, metric_quotes, abstract, lead_json, first_seen, last_seen)
                   VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                (key, l["date"], l["org"], l["title"], l["report_type"], l["url"],
                 ",".join(l["factor_vocab"]), ",".join(l["metric_quotes"]), l["abstract"],
                 blob, now(), now()))
            ins += 1
    store.conn.commit()
    OUT.write_text(json.dumps(leads, ensure_ascii=False, indent=1), encoding="utf-8")
    n = store.conn.execute("SELECT COUNT(*) FROM tracking_leads").fetchone()[0]
    print(f"tracking_leads: inserted {ins} / updated {upd} / total {n}")
    print(f"-> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
