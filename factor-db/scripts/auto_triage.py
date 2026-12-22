#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""auto_triage.py — 自动打分候选论文，不再靠人工从 27 篇里挑。

替代动作：以前要靠人读 abstract 决定读哪 5 篇（27 条 × ~200 字 = 大量 token）。
现在用关键词权重表给每篇打分 → 排序 → 输出 `data/raw/triage.json` 与 `triage.md`。
**只做初筛排序，不做因子提取**：什么人/什么模型据此决定读哪几篇。

用法:
  python scripts/auto_triage.py                    # 用 data/raw/arxiv_candidates.json
  python scripts/auto_triage.py --top 8            # 只看前 8 篇
  python scripts/auto_triage.py --json-only
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAND = ROOT / "data" / "raw" / "arxiv_candidates.json"

# 权重表：正=更可能含可直接入库的 A 股因子定义；负=方法/框架类，对"因子清单"贡献小。
POS = {
    "a-share": 6, "a share": 6, "chinese stock market": 6, "china a-share": 6,
    "csi 300": 4, "csi300": 4, "csi 500": 3, "csi1000": 3,
    "characteristic": 4, "characteristics": 4, "anomaly": 3, "anomalies": 3,
    "factor": 2, "factors": 2, "predict": 2, "cross-section": 2, "cross section": 2,
    "ic ": 2, "icir": 2, "rankic": 2, "alpha158": 3, "factor zoo": 4,
    "we extract": 3, "we consider the following": 4, "defined as": 1,
    "table 1": 1, "panel": 1, "monthly": 1,
}
# 强信号：摘要里出现了"我们用了这些特征/因子"的枚举句式，说明正文很可能有一张因子清单表
STRONG = (
    r"\b\d+\s*(characteristics|factors|anomalies|descriptors|signals|indicators|features)\b",
    r"(we (use|employ|consider|construct|define)\b.{0,60}(characteristics|factors|signals))",
    r"(factor (list|library|zoo|set)\b)",
    r"(table \d+\s*(reports|lists|summarizes|describes))",
    r"(defined (as|by) (the )?(following|below))",
)
# 负信号：方法/模型论文 —— 讲怎么学/怎么排序，不给因子清单
NEG_STRONG = (
    r"(we propose a (new )?(loss|framework|model|architecture|algorithm|network|method))",
    r"(learn-to-rank|learning to rank|listwise)",
    r"(transformer|gnn|graph neural|diffusion model|reinforcement learning)",
    r"(survey|review of (the )?literature)",
)
NEG = {
    "we propose a framework": -2, "survey": -2, "literature review": -3,
    "position paper": -3, "dataset": -1, "benchmark suite": -1,
    "large language model agent": -1, "llm agent": -1,
    "quantum": -1,
}


def score(it: dict) -> tuple[int, list[str]]:
    blob = (it.get("title", "") + " " + it.get("abstract", "")).lower()
    s = 0
    hits: list[str] = []
    for k, w in POS.items():
        c = blob.count(k)
        if c:
            s += w * min(c, 3)
            hits.append(f"+{w}×{min(c,3)}:{k}")
    for k, w in NEG.items():
        c = blob.count(k)
        if c:
            s += w * min(c, 2)
            hits.append(f"{w}×{min(c,2)}:{k}")
    for pat in STRONG:
        if re.search(pat, blob):
            s += 6
            hits.append(f"+6:strong/{pat[:26]}")
    for pat in NEG_STRONG:
        if re.search(pat, blob):
            s -= 4
            hits.append(f"-4:method/{pat[:26]}")
    return s, hits


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=str(CAND))
    ap.add_argument("--top", type=int, default=0, help="只输出前 N 名")
    ap.add_argument("--json-only", action="store_true")
    ap.add_argument("--all", action="store_true",
                    help="不过滤非因子类（默认只留 factor_mining/factor_repro，"
                         "张老师 2026-12-22 反馈：宏观/行研/观点类白读）")
    args = ap.parse_args()

    items = json.loads(Path(args.input).read_text(encoding="utf-8"))
    kept = items if args.all else [it for it in items
                                   if it.get("hit_type") in (None, "factor_mining",
                                                             "factor_repro", "factor_watch")]
    scored = []
    for it in kept:
        s, hits = score(it)
        scored.append({**it, "triage_score": s, "triage_hits": hits})
    scored.sort(key=lambda x: (-x["triage_score"], x.get("published", "")))
    if args.top:
        scored = scored[: args.top]

    out = ROOT / "data" / "raw" / "triage.json"
    out.write_text(json.dumps(scored, ensure_ascii=False, indent=1), encoding="utf-8")

    md = ROOT / "data" / "raw" / "triage.md"
    lines = [
        "# 候选论文自动排序（auto_triage.py）",
        "",
        f"- 输入：{len(items)} 篇；输出：{len(scored)} 篇（分数降序）；"
        f"过滤：{'不过滤' if args.all else '仅 factor_mining / factor_repro'}",
        "- 说明：分数只表示**含可提取因子清单的概率**，不代表论文质量。",
        "- hit_type 由 classify_hit_type.py 判定（因子挖掘 / 复现 / 观市 / 方法 / 宏观行业）。",
        "",
        "| # | 分 | arXiv | hit_type | 标题 | 命中 |",
        "|---|---|---|---|---|---|",
    ]
    for i, it in enumerate(scored, 1):
        t = it["title"].replace("|", "/")[:70]
        lines.append(f"| {i} | {it['triage_score']} | `{it['arxiv_id']}` | "
                     f"{it.get('hit_type') or '-'} | {t} | {', '.join(it['triage_hits'][:4])} |")
    md.write_text("\n".join(lines) + "\n", encoding="utf-8")

    if not args.json_only:
        print(f"triaged {len(items)} -> {len(scored)} (top={args.top or 'all'})")
        for it in scored[:12]:
            print(f"{it['triage_score']:4d}  {it['arxiv_id']:16s} {it['title'][:72]}")
        print(f"\n-> {out}\n-> {md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
