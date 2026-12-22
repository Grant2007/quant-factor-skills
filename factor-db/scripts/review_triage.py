# -*- coding: utf-8 -*-
"""人工复核分诊（只读）：把 needs_human_review 的记录按「该做什么」分类。

不碰 factor_dict.json / sqlite，只读两张数据源，输出：
  data/raw/review_worklist.csv   —— 逐条复核清单（按优先级 + 动作排序）
  data/raw/review_triage.md      —— 分类汇总（供标准文档引用）

背景（2026-12-22 实测）：
  * 字典 124 条：rejected 80 / needs_human_review 42 / qualified_candidate 2
  * review_queue 里 resolved=0 有 240 行，落在 122 条因子上：
      - 42 条 needs_human_review 占 84 行（真·待复核）
      - 80 条 rejected 占 156 行（历史遗留，验证器已自动否决 → 应批量结案，不进复核池）
  * 阻塞类型（按 reason 关键词，确定性规则，不用 LLM）：
      A 公式缺失 / B 证据仅 prose / C 实证仅模型层 / D 单因子IC缺失
      E 参数不明 / F 疑似重复 / G 数据要求高

每条给出 action（谁做什么）+ can_be_machine（机器能否代做）+ exit_hint（满足即升级）。
"""
from __future__ import annotations

import csv
import json
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path

QFDB = Path(__file__).resolve().parents[1]          # factor-db/
QS = QFDB.parent                                    # qfs/
DICT = QS / "factor_dict.json"
DB = QFDB / "data" / "candidates.db"
OUT_CSV = QFDB / "data" / "raw" / "review_worklist.csv"
OUT_MD = QFDB / "data" / "raw" / "review_triage.md"

# 阻塞类型 → (代码, 动作, 机器能否代做, 通过条件)
BUCKETS = [
    ("A", "公式缺失", ("公式", "未给出", "需人工补齐"),
     "按原文/字段表补齐 std_formula 与 std_fields", False,
     "std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位"),
    ("B", "证据仅 prose", ("prose", "摘要", "PDF"),
     "取原文全文（慧博 PDF 需登录）核对公式与参数", False,
     "evidence_level 由 prose 升到 full_text"),
    ("C", "实证仅模型层", ("模型层", "组合层", "模型"),
     "本地八门验证器单因子回测（我方已跑通 7 条）", True,
     "residual_ic 通过即可升级；否则按验证结果降级"),
    ("D", "单因子IC缺失", ("单因子IC", "单因子实证", "单因子 IC"),
     "本地八门验证器单因子回测（同上）", True,
     "rank_ic 显著且 residual_ic 通过"),
    ("E", "参数不明", ("参数",),
     "确认默认参数（14日RSI / 9,12,26 MACD / 9,3,3 KDJ）是否原文口径", False,
     "参数写入 formula_versions 或 open_issues 注销"),
    ("F", "疑似重复", ("疑似", "变体"),
     "与既有同族因子比对表达式，判定是否重复", False,
     "同族重复则标 reference_only，否则留 candidate"),
    ("G", "数据要求高", ("Level-2", "逐笔", "高频"),
     "评估中低频库适用性（可能不合规）", False,
     "给出可用/不适用结论"),
]

PRI_ORDER = {"P1": 1, "P2": 2, "P3": 3, "P4": 4}


def load_review_rows():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute(
        "select q.id, q.factor_id, q.reason, f.factor_name from review_queue q "
        "left join factors f on f.id=q.factor_id where q.resolved=0")]
    con.close()
    return rows


def classify(reason: str):
    for code, label, keys, action, machine, exit_hint in BUCKETS:
        if any(k in reason for k in keys):
            return code, label, action, machine, exit_hint
    return "Z", "其他", "人工判断", False, "人工给结论"


def main() -> None:
    d = json.loads(DICT.read_text(encoding="utf-8"))
    by = {r["factor_name"]: r for r in d}
    nhr = [r for r in d if r.get("screening_status") == "needs_human_review"]
    nhr_names = {r["factor_name"] for r in nhr}

    rows = load_review_rows()
    mine = [r for r in rows if r["factor_name"] in nhr_names]
    stale = [r for r in rows if r["factor_name"] not in nhr_names]

    # 每条因子归到一个主动作（多个 reason 时取「最能解锁升级」的那个）
    per = defaultdict(list)
    for r in mine:
        code, label, action, machine, exit_hint = classify(r["reason"])
        per[r["factor_name"]].append({
            "review_row_id": r["id"], "code": code, "label": label,
            "reason": r["reason"], "action": action, "machine": machine,
            "exit_hint": exit_hint,
        })

    # 2026-12-22 六期：队列行已结案但因子仍是 needs_human_review 的（4 条），
    # 原来会从清单里漏掉 → 用字典里的 needs_human_review_reasons 兜底补进来。
    for rec in nhr:
        nm = rec["factor_name"]
        if per.get(nm):
            continue
        for reason in (rec.get("needs_human_review_reasons") or ["待人工判断"]):
            code, label, action, machine, exit_hint = classify(reason)
            per[nm].append({
                "review_row_id": "", "code": code, "label": label,
                "reason": reason, "action": action, "machine": machine,
                "exit_hint": exit_hint,
            })

    # 主动作优先级：A(补公式) > B(取原文) > E(参数) > F(重复) > G(数据) > C/D(机器回测)
    MAIN_ORDER = ["A", "B", "E", "F", "G", "C", "D", "Z"]
    work = []
    for nm, items in per.items():
        rec = by[nm]
        codes = [i["code"] for i in items]
        main = sorted(codes, key=lambda c: MAIN_ORDER.index(c))[0]
        first = next(i for i in items if i["code"] == main)
        work.append({
            "factor_name": nm,
            "review_priority": rec.get("review_priority") or "",
            "score_final": rec.get("score_final"),
            "screening_status": rec.get("screening_status"),
            "dict_tier": rec.get("dict_tier"),
            "std_status": rec.get("std_status"),
            "std_in_panel": bool(rec.get("std_in_panel")),
            "evidence_tier": rec.get("evidence_tier"),
            "main_code": main,
            "main_label": first["label"],
            "main_action": first["action"],
            "can_be_machine": bool(first["machine"]),
            "exit_hint": first["exit_hint"],
            "blocker_codes": "+".join(sorted(set(codes))),
            "blocker_count": len({c for c in codes}),
            "std_formula": (rec.get("std_formula") or "")[:120],
            "open_issue": " / ".join(rec.get("open_issues") or [])[:200],
        })

    work.sort(key=lambda r: (PRI_ORDER.get(r["review_priority"], 9), r["can_be_machine"], r["factor_name"]))

    # 2026-12-22: 有些复核理由已经过时（公式后来补上了 / 全文后来拿到了 / 面板后来能算了）。
    # 确定性判据，只读，不改记录；供人一眼看出「其实已经可以结案」的条目。
    stale_reasons = []
    for nm in per:
        rec = by[nm]
        codes = {i["code"] for i in per[nm]}
        if "A" in codes and rec.get("std_status") == "ok":
            stale_reasons.append((nm, "A", "std_status 已 ok（公式已补齐）"))
        if "B" in codes and rec.get("evidence_level") == "full_text":
            stale_reasons.append((nm, "B", "evidence_level 已 full_text（全文已拿到）"))
        if "C" in codes and rec.get("std_in_panel"):
            stale_reasons.append((nm, "C", "std_in_panel=True（面板可算，等八门结果即可）"))
    for w in work:
        w["reason_may_be_stale"] = "Y" if any(nm == w["factor_name"] for nm, *_ in stale_reasons) else "N"

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        wtr = csv.DictWriter(f, fieldnames=list(work[0].keys()))
        wtr.writeheader()
        wtr.writerows(work)

    # 汇总
    label_of = {c: l for c, l, *_ in BUCKETS}
    main_cnt = Counter(r["main_label"] for r in work)
    machine_cnt = Counter(r["can_be_machine"] for r in work)
    pri_cnt = Counter(r["review_priority"] for r in work)
    stale_factors = {r["factor_name"] for r in stale}

    lines = []
    lines.append("# 人工复核分诊（只读，确定性规则）")
    lines.append("")
    lines.append(f"待复核因子：**{len(work)}** 条（screening_status=needs_human_review，占字典 {len(d)} 条的 "
                 f"{len(work)/len(d)*100:.0f}%）")
    lines.append(f"review_queue 未结案行：{len(rows)} 行 / {len({r['factor_name'] for r in rows})} 条因子")
    lines.append(f"其中真·待复核：{len(mine)} 行；历史遗留（已 rejected 仍挂 open）：{len(stale)} 行 / {len(stale_factors)} 条因子")
    lines.append("")
    lines.append("## 主动作分布")
    lines.append("")
    lines.append("| 主动作 | 条数 | 机器可代做 |")
    lines.append("|---|---|---|")
    for lbl, n in main_cnt.most_common():
        mach = sum(1 for r in work if r["main_label"] == lbl and r["can_be_machine"])
        lines.append(f"| {lbl} | {n} | {'是' if mach else '否'} |")
    lines.append("")
    lines.append(f"机器可代做：{machine_cnt[True]} 条；必须人工：{machine_cnt[False]} 条")
    lines.append("")
    stale_n = sum(1 for r in work if r["reason_may_be_stale"] == "Y")
    lines.append(f"**理由可能已过时**（公式已补齐 / 全文已拿到 / 面板已可算）：{stale_n} 条 —— 这些可以直接复核结案")
    lines.append("")
    lines.append("## 复核标准（五条判定）")
    lines.append("")
    lines.append("| 检查项 | 通过条件 | 谁来判 |")
    lines.append("|---|---|---|")
    lines.append("| 1 公式可复现 | `std_status=ok` 且 `calc_expr` 非占位 | 机器（`normalize_calc_expr.py`）|")
    lines.append("| 2 真人可算 | `std_in_panel=true`（字段全在 20 列面板）| 机器（`std_fields` 逐个查面板列）|")
    lines.append("| 3 证据等级 | `evidence_level=full_text`（不是 prose 摘要）| 人工看原文 |")
    lines.append("| 4 单因子实证 | 八门 `rank_ic` + `residual_ic` 通过 | 机器（`build_gate_inputs_from_panel.py`）|")
    lines.append("| 5 不与既有重复 | 不与同族因子表达式等价 | 人工（`open_issues` 里 F 类）|")
    lines.append("")
    lines.append("**升级路径**：`needs_human_review` → 1+2+4 过 → `qualified_candidate`；"
                 "1+2 过但 4 不过 → `reference_only`（留档不入策略池）；1 或 2 不过 → 退回 `rejected`。")
    lines.append("")
    lines.append("**结案动作**：改 `screening_status` 后跑 `score_dict.py --sync-db` → `freeze_factors.py` → "
                 "`export_all.py`，并把 `review_queue.resolved` 置 1。")
    lines.append("")
    lines.append(f"优先级：{dict(sorted(pri_cnt.items()))}")
    lines.append("")
    lines.append("## 建议执行顺序")
    lines.append("")
    for p in ("P1", "P2", "P3"):
        sub = [r for r in work if r["review_priority"] == p]
        if not sub:
            continue
        lines.append(f"### {p}（{len(sub)} 条）")
        lines.append("")
        lines.append("| 因子 | 主动作 | 机器 | 阻塞 | 门槛 |")
        lines.append("|---|---|---|---|---|")
        for r in sub:
            lines.append(f"| {r['factor_name']} | {r['main_label']} | "
                         f"{'是' if r['can_be_machine'] else '否'} | {r['blocker_codes']} | {r['exit_hint']} |")
        lines.append("")
    lines.append("## 历史遗留结案建议")
    lines.append("")
    lines.append(f"{len(stale)} 行 open 落在 **已 rejected** 的 {len(stale_factors)} 条因子上（验证器自动否决，"
                 "人不必再看）。建议在复核流程第 0 步批量标 resolved=1，理由「auto-rejected by validator」。")
    lines.append("")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({
        "worklist_csv": str(OUT_CSV), "rows": len(work),
        "by_main": dict(main_cnt), "machine": dict(machine_cnt),
        "stale_rows": len(stale), "stale_factors": len(stale_factors),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
