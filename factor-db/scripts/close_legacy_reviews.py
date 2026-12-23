# -*- coding: utf-8 -*-
"""close_legacy_reviews.py — 清理 review_queue 里「已经过期」的待复核行。

两类（确定性规则，只按事实判，不做语义判断）：
  1. 历史遗留：factor.screening == 'rejected' 的因子仍挂着 open 行
     （验证器硬门槛已否决，人不必再看）→ 标 resolved=1，理由记在 cleanup 报告里。
  2. 理由已过时：复核理由写「原文未给出该特征的显式公式…」，但该因子现在
     std_status == 'ok'（公式已补齐，2026-12-22 normalize 之后）→ 标 resolved=1。

  3. 疑似重复已被验证器否证：复核理由写「疑似与既有 <X> 变体（同族名不同表达式）」，
     但八门实测算出的指标向量与 <X> **不同值**（同一面板/参数/构造，同值才算重复）
     → 判为「不重复」，结案（2026-12-24 十一期，配合 gate_duplicate_scan.py）。

  4. 待补「单因子实证」已被八门兑现：复核理由要求「补单因子 IC / 分层检验 / 按本地 8 门
     重算再定级」，而该因子现在**已有八门结果**（gate_validation.status 非空）
     → 要求已满足，结案（2026-12-24 十二期）。八门是唯一 true source，人不必再补。

幂等：只对 resolved=0 的行动；重跑第二遍 changed=0。
不改 screening_status、不改 factor_dict.json（这一步只管队列卫生）。

用法: python scripts/close_legacy_reviews.py            # 只报告
      python scripts/close_legacy_reviews.py --apply
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]      # .../qfs/factor-db
QFS = ROOT.parent
DB = ROOT / "data" / "candidates.db"
DICT = QFS / "factor_dict.json"
OUT = ROOT / "data" / "raw" / "review_queue_cleanup.md"

STALE_FORMULA_REASON = "未给出该特征的显式公式"
DUP_SUSPECT_REASON = "疑似与既有"
# 4) 复核理由要求「补单因子实证 / 按本地 8 门重算」，但八门其实已经跑过
GATE_WANTED_REASONS = ("需补单因子 IC", "单因子回测校准", "单因子IC缺失", "需按本地 8 门重算")
# 八门指标向量里用来判「是不是同一个信号」的字段（与 gate_duplicate_scan.py 同源）
GATE_VEC = ("rank_ic_mean", "rank_ic_t", "net_annualized", "style_r2", "retention", "coverage")


def _gate_vec(rec: dict) -> tuple | None:
    """取一条字典记录的八门指标向量；没有八门结果就返回 None（判不了 → 不动）。"""
    gv = rec.get("gate_validation") or {}
    if not gv.get("status"):
        return None
    return tuple(gv.get(k) for k in GATE_VEC)


def _dup_twin_name(reason: str) -> str | None:
    """从「疑似与既有 <X> 变体…」里抠出 <X>。"""
    m = re.search(r"疑似与既有\s*([A-Za-z0-9_]+)", reason or "")
    return m.group(1) if m else None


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

    # 3) 疑似重复但验证器已否证：八门指标向量与「疑似同族」那条不同值 → 不是同一个信号
    dup_refuted, dup_confirmed = [], []
    for row in con.execute(
        """SELECT q.id, q.reason, f.factor_name FROM review_queue q
           JOIN factors f ON f.id = q.factor_id
           WHERE q.resolved = 0 AND q.reason LIKE ?""",
        (f"%{DUP_SUSPECT_REASON}%",),
    ).fetchall():
        twin = _dup_twin_name(row["reason"])
        v1 = _gate_vec(by_name.get(row["factor_name"]) or {})
        v2 = _gate_vec(by_name.get(twin) or {}) if twin else None
        if v1 is None or v2 is None:
            continue                      # 判不了（缺八门结果）→ 不动
        (dup_confirmed if v1 == v2 else dup_refuted).append(row)
    dup_refuted_ids = [r["id"] for r in dup_refuted]

    # 4) 复核理由要「补单因子实证 / 按本地 8 门重算」，但八门已经跑过（有 gate_validation）
    gate_wanted, gate_unmet = [], []
    for row in con.execute(
        """SELECT q.id, q.reason, f.factor_name FROM review_queue q
           JOIN factors f ON f.id = q.factor_id
           WHERE q.resolved = 0"""
    ).fetchall():
        if not any(p in (row["reason"] or "") for p in GATE_WANTED_REASONS):
            continue
        gv = (by_name.get(row["factor_name"]) or {}).get("gate_validation") or {}
        (gate_wanted if gv.get("status") else gate_unmet).append(row)
    gate_wanted_ids = [r["id"] for r in gate_wanted]

    # 累计口径（从库里现状数）
    gate_done = [row["factor_name"] for row in con.execute(
        """SELECT DISTINCT f.factor_name, q.reason FROM review_queue q
           JOIN factors f ON f.id=q.factor_id WHERE q.resolved=1"""
    ).fetchall()
        if any(p in (row["reason"] or "") for p in GATE_WANTED_REASONS)
        and ((by_name.get(row["factor_name"]) or {}).get("gate_validation") or {}).get("status")]

    # 累计口径：从库里现状数（重跑第二遍 closed=0 时报告也不会变空）
    dup_done, dup_reason = [], {}
    for row in con.execute(
            """SELECT DISTINCT f.factor_name, q.reason FROM review_queue q
               JOIN factors f ON f.id=q.factor_id
               WHERE q.resolved=1 AND q.reason LIKE ?""",
            (f"%{DUP_SUSPECT_REASON}%",)).fetchall():
        v1 = _gate_vec(by_name.get(row["factor_name"]) or {})
        v2 = _gate_vec(by_name.get(_dup_twin_name(row["reason"]) or "") or {})
        if v1 is None or v2 is None or v1 == v2:
            continue
        dup_done.append(row["factor_name"])
        dup_reason[row["factor_name"]] = {"twin": _dup_twin_name(row["reason"])}

    print(f"open before = {open_before}")
    print(f"[1] 已定案因子（screening≠needs_human_review）的遗留 open 行: {len(legacy)} 行 / {len({r['factor_name'] for r in legacy})} 个因子")
    print(f"[2] 理由过时（说缺公式但 std_status=ok）: {len(stale)} 行 -> {[r['factor_name'] for r in stale]}")
    print(f"[3] 疑似重复被八门否证（指标向量不同值）: {len(dup_refuted)} 行 -> {[r['factor_name'] for r in dup_refuted]}")
    if dup_confirmed:
        print(f"    仍是真重复（向量同值，留给 reference_only 决策）: {[r['factor_name'] for r in dup_confirmed]}")
    print(f"[4] 理由要「补单因子实证/按 8 门重算」但八门已跑: {len(gate_wanted)} 行 -> 结案；仍未跑八门 {len(gate_unmet)} 行")

    if not args.apply:
        return 0

    # 四类会有重叠（已 rejected 的因子也可能挂在第 2 类）→ 按 id 去重，避免重复计数
    ids = list(dict.fromkeys(legacy_ids + stale_ids + dup_refuted_ids + gate_wanted_ids))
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

    # 总口径直接数库，别再拿「分类和」当总数（第 3/4 类是后加的，加一次就要改一次）
    resolved_total = con.execute("SELECT COUNT(*) FROM review_queue WHERE resolved=1").fetchone()[0]
    rows_total = con.execute("SELECT COUNT(*) FROM review_queue").fetchone()[0]

    lines = [
        "# review_queue 清理（只读判定 + 一次性结案）",
        "",
        "生成时间：2026-12-22（`scripts/close_legacy_reviews.py --apply`）",
        "",
        f"- 当前 open：**{open_after}** 行 / 总 **{rows_total}** 行；累计已结案 **{resolved_total}** 行"
        f"（重跑幂等，closed=0）",
        f"- 结案分类（按规则，可重叠）：1 已定案 {legacy_done}、2 理由过时 {stale_done}、"
        f"3 疑似重复被否证 {len(dup_done)}、4 待补实证已兑现 {len(gate_done)}",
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
        "## 3. 疑似重复被八门否证（指标向量不同值 → 不是同一个信号）",
        "",
        f"累计结案 **{len(dup_done)}** 行。判据：同族两条在同一面板/参数/构造下的八门指标向量",
        f"（`{'`, `'.join(GATE_VEC)}`）逐位比较，不同值即不重复。",
        "",
    ]
    for name in dup_done:
        rec = by_name.get(name) or {}
        tw = dup_reason.get(name, {}).get("twin")
        lines.append(
            f"- `{name}` vs `{tw}`：rank_ic "
            f"{(rec.get('gate_validation') or {}).get('rank_ic_mean')} ≠ "
            f"{((by_name.get(tw or '') or {}).get('gate_validation') or {}).get('rank_ic_mean')}"
        )
    if dup_confirmed:
        lines.append("")
        lines.append(f"仍是真重复、留给 `reference_only` 决策：{[r['factor_name'] for r in dup_confirmed]}")
    lines += [
        "",
        "## 4. 复核理由要「补单因子实证 / 按本地 8 门重算」—— 八门已兑现",
        "",
        f"累计结案 **{len(gate_done)}** 行。八门是 `screening_status` 的唯一 true source：",
        "这些行的理由要求补单因子 IC / 分层检验 / 按 8 门重算，而它们在 `batch_run_2x` 里已经跑过，",
        f"要求已满足，人不必再补。仍未跑八门的（`mo_pe`/`mo_ps`/`mo_pcf` 等 {len(gate_unmet)} 行）保持 open。",
        "",
    ]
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
