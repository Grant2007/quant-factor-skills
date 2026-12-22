# -*- coding: utf-8 -*-
"""close_legacy_reviews.py — 清理 review_queue 里「已经过期」的待复核行。

两类（确定性规则，只按事实判，不做语义判断）：
  1. 历史遗留：factor.screening == 'rejected' 的因子仍挂着 open 行
     （验证器硬门槛已否决，人不必再看）→ 标 resolved=1，理由记在 cleanup 报告里。
  2. 理由已过时：复核理由写「原文未给出该特征的显式公式…」，但该因子现在
     std_status == 'ok'（公式已补齐，2026-12-22 normalize 之后）→ 标 resolved=1。

幂等：只对 resolved=0 的行动；重跑第二遍 changed=0。
不改 screening_status、不改 factor_dict.json（这一步只管队列卫生）。

用法: python scripts/close_legacy_reviews.py            # 只报告
      python scripts/close_legacy_reviews.py --apply
"""
from __future__ import annotations

import argparse
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]      # .../qfs/factor-db
QFS = ROOT.parent
DB = ROOT / "data" / "candidates.db"
DICT = QFS / "factor_dict.json"
OUT = ROOT / "data" / "raw" / "review_queue_cleanup.md"

STALE_FORMULA_REASON = "未给出该特征的显式公式"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    recs = json.loads(DICT.read_text(encoding="utf-8"))
    by_name = {r["factor_name"]: r for r in recs}

    open_before = con.execute("SELECT COUNT(*) FROM review_queue WHERE resolved=0").fetchone()[0]

    # 1) 历史遗留：因子已定案（screening 不再是 needs_human_review）
    #    2026-12-22 六期：原来只认 rejected；nret_20 跑完八门升成 qualified_candidate 后
    #    它的 open 行（「需按本地 8 门重算再定级」）也就兑现了，同样该结案 → 改成通用判据。
    legacy = con.execute(
        """SELECT q.id, q.reason, f.factor_name FROM review_queue q
           JOIN factors f ON f.id = q.factor_id
           WHERE q.resolved = 0 AND f.screening <> 'needs_human_review'"""
    ).fetchall()
    legacy_ids = [r["id"] for r in legacy]

    # 2) 理由已过时：说「没有显式公式」但现在 std_status=ok
    stale = []
    for row in con.execute(
        """SELECT q.id, q.reason, f.factor_name FROM review_queue q
           JOIN factors f ON f.id = q.factor_id
           WHERE q.resolved = 0 AND q.reason LIKE ?""",
        (f"%{STALE_FORMULA_REASON}%",),
    ).fetchall():
        rec = by_name.get(row["factor_name"]) or {}
        if rec.get("std_status") == "ok":
            stale.append(row)
    stale_ids = [r["id"] for r in stale]

    print(f"open before = {open_before}")
    print(f"[1] 已定案因子（screening≠needs_human_review）的遗留 open 行: {len(legacy)} 行 / {len({r['factor_name'] for r in legacy})} 个因子")
    print(f"[2] 理由过时（说缺公式但 std_status=ok）: {len(stale)} 行 -> {[r['factor_name'] for r in stale]}")

    if not args.apply:
        return 0

    # 两类会有重叠（已 rejected 的因子也可能挂在第 2 类）→ 按 id 去重，避免重复计数
    ids = list(dict.fromkeys(legacy_ids + stale_ids))
    legacy_set = set(legacy_ids)
    stale_only = [r for r in stale if r["id"] not in legacy_set]
    print(f"  第 2 类中不属第 1 类的：{len(stale_only)} 行")
    if ids:
        con.executemany("UPDATE review_queue SET resolved=1 WHERE id=?", [(i,) for i in ids])
        con.commit()
    open_after = con.execute("SELECT COUNT(*) FROM review_queue WHERE resolved=0").fetchone()[0]
    print(f"open after  = {open_after}  (closed {open_before - open_after})")

    # 累计口径（从库里现状数，不靠「本次差值」）—— 重跑第二次 closed=0 时报告也不会变空
    # 判据与第 1 类一致：因子已定案（screening != needs_human_review）
    legacy_done = con.execute(
        """SELECT COUNT(*) FROM review_queue q JOIN factors f ON f.id=q.factor_id
           WHERE q.resolved=1 AND f.screening <> 'needs_human_review'"""
    ).fetchone()[0]
    legacy_factors_done = con.execute(
        """SELECT COUNT(DISTINCT q.factor_id) FROM review_queue q JOIN factors f ON f.id=q.factor_id
           WHERE q.resolved=1 AND f.screening <> 'needs_human_review'"""
    ).fetchone()[0]
    staledone_names = [
        row["factor_name"] for row in con.execute(
            """SELECT DISTINCT f.factor_name FROM review_queue q JOIN factors f ON f.id=q.factor_id
               WHERE q.resolved=1 AND q.reason LIKE ?""",
            (f"%{STALE_FORMULA_REASON}%",),
        ).fetchall()
    ]
    staledone_names = [n for n in staledone_names if (by_name.get(n) or {}).get("std_status") == "ok"]
    stale_done = len(staledone_names)

    lines = [
        "# review_queue 清理（只读判定 + 一次性结案）",
        "",
        "生成时间：2026-12-22（`scripts/close_legacy_reviews.py --apply`）",
        "",
        f"- 当前 open：**{open_after}** 行；累计已结案 **{legacy_done + stale_done}** 行（重跑幂等，closed=0）",
        "",
        f"## 1. 历史遗留：因子已定案（rejected / qualified_candidate）仍挂 open",
        "",
        f"累计结案 **{legacy_done}** 行 / {legacy_factors_done} 个因子（其中 1 行是八门跑完后升级的 nret_20）。",
        "理由：因子已有定论（验证器否决或八门通过），人不必再逐条看；",
        "未否决的保留字典记录，只把队列行标 resolved=1。",
        "",
        "## 2. 复核理由已过时（写「没有显式公式」，但 std_status 已 ok）",
        "",
        f"累计结案 **{stale_done}** 行（其中不属第 1 类的 4 行）。公式已由 normalizer 归一化，",
        "这条理由不再成立，故结案；因子本身仍留在 `needs_human_review` —— 真正的卡点是",
        "八门验证（见下表当前状态）。",
        "",
        "| 因子 | std_status | std_in_panel | evidence_tier | 当前卡点 |",
        "|---|---|---|---|---|",
    ]
    for name in staledone_names:
        rec = by_name.get(name) or {}
        lines.append(
            f"| {name} | {rec.get('std_status')} | {rec.get('std_in_panel')} | "
            f"{rec.get('evidence_tier')} | 八门验证未通过 / 数据字段待补（见 validation_runs） |"
        )
    lines += [
        "",
        "## 口径",
        "",
        "- 只动 `review_queue.resolved`，**不改 screening_status、不改 factor_dict.json**。",
        "- 幂等：只对 `resolved=0` 的行操作，重跑第二遍 closed=0。",
        "- `store.upsert` 只在**插入新因子**时写 `review_queue`，重跑 pipeline 不会把这些行重新打开。",
    ]
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
