# -*- coding: utf-8 -*-
"""gate_duplicate_scan.py — 用八门实测指标找「表达式等价重复」，不靠人工看公式。

背景（2026-12-24 十期）：字典里 135 条因子来自多个来源（论文/研报/公开因子库/自建），
同一条公式经常被不同来源用**不同写法**描述（`KPLUS = [(2*C_t - H_t - L_t) - (O_t - C_{t-1})] / C_{t-1}`
vs `MEAN((2 * CLOSE - HIGH - LOW) / PREV_CLOSE - (OPEN / PREV_CLOSE - 1), 20)`）。
人工比对写法不可靠 —— 但**八门实测指标是同一套面板、同一套参数算出来的**：
两条因子的值完全相同 ⇒ 它们在我们的数据上就是同一个信号。

判据（确定性，不用 LLM）：把每条已过八门因子的指标向量
    (rank_ic_mean, rank_ic_t, coverage_mean, net_annualized, retention, style_r2_mean,
     failed_gates, status)
做精确分组，组内 >1 条即为「验证器确认的重复」。逐位同值（不是近似）。

注意：这里只能发现「在我们的数据上等价」的重复，不能证明原文公式等价；
所以报告里同时打印两条的 calc_expr，供人工确认是写法差异还是实现巧合。

输出：data/raw/gate_duplicate_scan.md（只读批次结果，不改任何库/字典）。
     加 `--apply` 才落库：副本写 duplicate_of + screening_status=reference_only（留档不入策略池）。

用法: python scripts/gate_duplicate_scan.py [--apply]
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QFS = ROOT.parent
sys.path.insert(0, str(ROOT / "scripts"))

from apply_gate_results import _official_batches  # noqa: E402

DICT = QFS / "factor_dict.json"
OUT = ROOT / "data" / "raw" / "gate_duplicate_scan.md"

# 指标向量用的列（都在 batch_summary.csv 里；缺列就跳过，不硬凑）
KEY_COLS = ("rank_ic_mean_primary", "rank_ic_t_stat_primary", "coverage_mean",
            "net_annualized", "retention", "style_r2_mean", "failed_gates", "status")


def _pick_primary(names, by):
    """确定性选正本：方向自洽优先 → 分数高 → 名字字典序。

    「方向自洽」= 字典声明的 direction 与验证器实测 direction_used 一致。
    不一致的那条本身就是待复核项（八门按绝对值取了方向），不适合当正本。
    """
    def key(n):
        r = by.get(n, {})
        g = r.get("gate_validation") or {}
        declared = (r.get("direction") or "").strip().lower()
        used = (g.get("direction_used") or "").strip().lower()
        consistent = 0 if (declared and used and declared != used) else 1
        return (-consistent, -(r.get("score_final") or 0), n)

    return sorted(names, key=key)[0]


def apply_duplicates(clusters, by, batch_label: str) -> int:
    """副本写 duplicate_of + screening_status=reference_only（留档不入策略池）。

    幂等：已是同一正本的 reference_only 直接跳过。
    只动副本，正本一个字段都不碰 —— 正本的八门结论/分数/证据全保留。
    """
    changed = 0
    for names in clusters.values():
        prim = _pick_primary(names, by)
        for n in names:
            if n == prim:
                continue
            r = by.get(n)
            if r is None:
                continue
            if (r.get("duplicate_of") == prim and r.get("screening_status") == "reference_only"
                    and isinstance(r.get("duplicate_of_evidence"), dict)
                    and r["duplicate_of_evidence"].get("batch") == batch_label
                    and r["duplicate_of_evidence"].get("rank_ic") is not None):
                continue
            g = r.get("gate_validation") or {}
            r["duplicate_of"] = prim
            r["duplicate_of_evidence"] = {
                "basis": "八门指标向量逐位同值（同面板/同参数/同构造）",
                "script": "factor-db/scripts/gate_duplicate_scan.py",
                "batch": batch_label,
                "rank_ic": g.get("rank_ic_mean"),
                "rank_ic_t": g.get("rank_ic_t"),
                "net_annualized": g.get("net_annualized"),
                "primary_score_final": (by.get(prim) or {}).get("score_final"),
            }
            r["screening_status"] = "reference_only"
            r["dict_tier"] = "candidate"      # 不变量：只有 rejected 才是 dictionary_only
            reasons = list(r.get("needs_human_review_reasons") or [])
            tag = (f"验证器实测与 `{prim}` 指标向量逐位同值（gate_duplicate_scan）"
                   f" → 重复因子，标 reference_only（留档不入策略池）")
            if tag not in reasons:
                reasons.append(tag)
            r["needs_human_review_reasons"] = reasons
            changed += 1
    return changed


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true",
                    help="把副本写进字典：duplicate_of + screening_status=reference_only")
    args = ap.parse_args()

    batches = _official_batches()
    rows: list[dict] = []
    for batch in batches:
        rows += list(csv.DictReader(batch.open(encoding="utf-8-sig")))
    recs = json.loads(DICT.read_text(encoding="utf-8"))
    by = {r["factor_name"]: r for r in recs}

    groups: dict[tuple, list[str]] = defaultdict(list)
    for r in rows:
        groups[tuple(r.get(c) for c in KEY_COLS)].append(r["factor_id"])
    clusters = {k: sorted(v) for k, v in groups.items() if len(v) > 1}

    # 顺带报告：重复组里是否有一条已经被降级（rejected）而另一条仍是待复核 →
    # 说明「疑似重复」这条人工待办其实可以结案了。
    L = [
        "# 八门实测重复扫描（验证器确认的等价因子）",
        "",
        f"数据源：{'、'.join(f'`{b.parent.name}`' for b in batches)}（{len(rows)} 条）只读，不改任何库/字典。",
        "判据：指标向量逐位同值（同一面板 / 同一参数 / 同一构造）⇒ 在这份数据上是同一个信号。",
        "**只证明「我们数据上等价」，不证明原文公式等价** —— 请照 calc_expr 人工确认。",
        "",
        f"## 一、重复组（{len(clusters)} 组，覆盖 {sum(len(v) for v in clusters.values())} 条）",
        "",
    ]
    if clusters:
        L += ["| 组 | 因子 | 结论 | 指标（rank_ic / t / net） | 同时失败的八门 |", "|---|---|---|---|---|"]
        for k, ids in sorted(clusters.items(), key=lambda kv: kv[1]):
            st = k[KEY_COLS.index("status")]
            L.append(f"| {len(ids)} 条 | " + "、".join(f"`{i}`" for i in ids) +
                     f" | {st} | {k[0]} / {k[1]} / {k[3]} | {k[6] or '—'} |")
    else:
        L.append("（无：本批没有指标向量相同的因子）")

    L += ["", "## 二、各组的两条公式（写法差异 or 实现巧合）", ""]
    for k, ids in sorted(clusters.items(), key=lambda kv: kv[1]):
        L.append(f"### {' vs '.join(ids)}")
        L.append("")
        for i in ids:
            r = by.get(i, {})
            L.append(f"- `{i}`（`{r.get('screening_status')}`）")
            L.append(f"  - calc_expr: `{(r.get('calc_expr') or '')[:200]}`")
            L.append(f"  - std_formula: `{(r.get('std_formula') or '')[:200]}`")
            L.append(f"  - std_fields: `{r.get('std_fields')}`")
        L.append("")

    # 可结案的「疑似重复」待办
    dup_names = {i for ids in clusters.values() for i in ids}
    pair_closed = [(ids, [by.get(i, {}).get("screening_status") for i in ids]) for ids in clusters.values()]
    L += [
        "## 三、能直接结案的「疑似重复」待办",
        "",
        "五条判定里第 5 条（不与既有重复）是人工卡点（`review_triage.py` 的 F 类）。"
        "下面这些组已经被验证器判成同值，可人工确认后按结案动作处理：",
        "",
    ]
    for ids, sts in pair_closed:
        L.append(f"- {'、'.join(f'`{i}`' for i in ids)} → {sts}")
    if not clusters:
        L.append("- （无）")

    L += [
        "",
        "## 四、口径提醒",
        "",
        "- 用指标向量分组只是**必要条件**：同一份数据 + 同一参数 + 同一构造下，两条不同因子也可能撞出同值",
        "  （例如互为相反数但八门取了各自训练段方向）。所以本报告的结论是「值得人工确认的重复」，不是自动判定。",
        "- 已知的相反数情形：`mo_return` 的 `direction_used=negative`、`reversal_1m` 的 `direction_used=positive`，",
        "  两者训练段 IC 恰好一正一负（±0.01906），八门按绝对值取方向后指标相同 —— 这是**同一条公式的符号写法差异**，",
        "  不是巧合，所以仍算重复（二者都从「月内收益」出发，只差一个负号 + `剔除<10交易日` 的筛选口径）。",
        "",
    ]

    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")

    changed = 0
    if args.apply and clusters:
        changed = apply_duplicates(clusters, by, "+".join(b.parent.name for b in batches))
        if changed:
            with DICT.open("w", encoding="utf-8", newline="\n") as fh:
                fh.write(json.dumps(recs, ensure_ascii=False, indent=1) + "\n")

    print(json.dumps({
        "batch": "+".join(b.parent.name for b in batches), "n": len(rows), "clusters": len(clusters),
        "dup_factors": len(dup_names), "md": str(OUT),
        "applied": changed,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
