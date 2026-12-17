#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""render_digest.py — 把一轮扫描结果渲染成中文周报 Markdown。

SKILL 01/02 要求每轮产出 `digests/<YYYY-MM-DD>-高校论文.md`（券商版同理），原仓库未附脚本。
本实现只做确定性排版，不做任何语义判断：

用法:
  python render_digest.py --validated data/round1_validated.json \
      --out digests/2026-12-17-高校论文.md --source-label 高校论文 \
      --note "首轮基线（arXiv 5 篇）"
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import date
from pathlib import Path
from typing import Any, Dict, List

STATUS_ZH = {
    "qualified_candidate": "合格候选（A/B 档）",
    "needs_human_review": "待人工复核",
    "rejected": "未过硬门槛（缺可核对实证）",
    "reference_only": "参考留存（C 档）",
}


def rows_of(path: Path) -> List[Dict[str, Any]]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, dict) and "factors" in raw:
        return raw["factors"]
    return raw if isinstance(raw, list) else [raw]


def main() -> None:
    ap = argparse.ArgumentParser(description="渲染中文扫描周报 Markdown")
    ap.add_argument("--validated", required=True, nargs="+", help="validator/ingest 输出的因子 JSON")
    ap.add_argument("--out", required=True, help="输出 Markdown 路径")
    ap.add_argument("--source-label", default="高校论文", help="来源标签：高校论文 / 券商研报")
    ap.add_argument("--note", default="", help="本轮备注（窗口、检索平台、失败来源等）")
    ap.add_argument("--date", default="", help="日期 YYYY-MM-DD，默认今天")
    args = ap.parse_args()

    recs: List[Dict[str, Any]] = []
    for p in args.validated:
        recs.extend(rows_of(Path(p)))

    st = Counter(r.get("screening_status", "?") for r in recs)
    cat = Counter(r.get("category", "?") for r in recs)
    src = Counter(r.get("source_title", "?") for r in recs)
    tier = Counter(r.get("evidence_tier", "?") for r in recs)
    today = args.date or date.today().isoformat()

    L: List[str] = []
    L.append(f"# {today} {args.source_label}扫描日报")
    L.append("")
    if args.note:
        L.append(f"> {args.note}")
        L.append("")
    L.append(f"- 候选记录：**{len(recs)}** 条")
    L.append(f"- 状态分布：" + "、".join(f"{STATUS_ZH.get(k, k)} {v}" for k, v in st.most_common()))
    L.append(f"- 证据层级：" + "、".join(f"{k} {v}" for k, v in tier.most_common()))
    L.append(f"- 因子分类：" + "、".join(f"{k} {v}" for k, v in cat.most_common()))
    L.append(f"- 来源文献：{len(src)} 篇")
    L.append("")

    L.append("## 一、合格候选 / 待人工复核")
    L.append("")
    L.append("| 因子 | 分类 | 状态 | 实证层级 | 关键指标 | 来源 |")
    L.append("|---|---|---|---|---|---|")
    for r in recs:
        if r.get("screening_status") not in ("qualified_candidate", "needs_human_review"):
            continue
        m = r.get("reported_metrics", {})
        metric = ""
        if m.get("ic_mean") is not None:
            metric = f"IC {m['ic_mean']}"
        elif m.get("rank_ic_mean") is not None:
            metric = f"RankIC {m['rank_ic_mean']}"
        elif m.get("long_short_annual_return"):
            metric = str(m["long_short_annual_return"])[:40]
        L.append(
            f"| `{r.get('factor_name')}` | {r.get('category')} | "
            f"{r.get('screening_status')} | {r.get('evidence_tier', '-')} | "
            f"{metric or '-'} | {str(r.get('source_title', ''))[:40]} |"
        )
    L.append("")

    L.append("## 二、待人工复核事项")
    L.append("")
    n_review = 0
    for r in recs:
        reasons = r.get("needs_human_review_reasons") or []
        if not reasons:
            continue
        n_review += 1
        L.append(f"- **{r.get('factor_name')}**：" + "；".join(reasons))
    if n_review == 0:
        L.append("- 无")
    L.append("")

    L.append("## 三、未过硬门槛条目（仅留档，不入库）")
    L.append("")
    rej = [r for r in recs if r.get("screening_status") == "rejected"]
    if rej:
        L.append("| 因子 | 分类 | 拦截原因 |")
        L.append("|---|---|---|")
        for r in rej[:60]:
            rep = r.get("validator_report", {})
            L.append(
                f"| `{r.get('factor_name')}` | {r.get('category')} | "
                + "；".join(rep.get("hard_reject_reasons", ["缺少可核对实证指标"]))
                + " |"
            )
        if len(rej) > 60:
            L.append(f"| … 其余 {len(rej) - 60} 条见 `data/*_validated.json` | | |")
    else:
        L.append("- 无")
    L.append("")

    L.append("## 四、来源文献")
    L.append("")
    for title, n in src.most_common():
        L.append(f"- {title}（{n} 条）")
    L.append("")
    L.append("---")
    L.append("")
    L.append("生成：`scripts/render_digest.py` ｜ 数据：`data/*_validated.json` ｜ 口径：原文公式与实证指标均逐条标注页码/表号")

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(recs)} records)")


if __name__ == "__main__":
    main()
