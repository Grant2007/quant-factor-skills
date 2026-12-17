#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""prepare_pages_bundle.py — 把一轮结果打成可发布的静态站点包（factor-catalog / factor-lit 侧）。

SKILL 01/02 的收尾步骤引用 `prepare_pages_bundle.py` 用于推送 factor-catalog，原仓库未附。
本脚本把 validated JSON 转成静态 HTML 目录页 + 数据 JSON，供任意静态托管直接发布。

用法:
  python scripts/prepare_pages_bundle.py --validated data/round1_validated.json \
      --outdir build/catalog --title "A股中低频因子目录 · 首轮"
"""
from __future__ import annotations

import argparse
import html
import json
from collections import Counter
from datetime import date
from pathlib import Path
from typing import Any, Dict, List


def load(path: Path) -> List[Dict[str, Any]]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, dict) and "factors" in raw:
        return raw["factors"]
    return raw if isinstance(raw, list) else [raw]


TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>
body{{font:14px/1.6 -apple-system,"Microsoft YaHei",sans-serif;margin:0;background:#f7f8fa;color:#1b1f23}}
header{{background:#fff;border-bottom:1px solid #e3e6ea;padding:18px 24px}}
h1{{margin:0 0 6px;font-size:19px}} .meta{{color:#6b7280;font-size:12.5px}}
main{{max-width:1400px;margin:0 auto;padding:20px 24px}}
.card{{background:#fff;border:1px solid #e3e6ea;border-radius:10px;padding:14px 16px;margin-bottom:14px}}
table{{width:100%;border-collapse:collapse;font-size:13px}}
th,td{{padding:8px 10px;border-bottom:1px solid #eef0f3;text-align:left;vertical-align:top}}
th{{background:#fafbfc;color:#4b5563;font-weight:600;position:sticky;top:0}}
code{{background:#f2f4f7;padding:1px 5px;border-radius:4px;font-size:12px}}
.tag{{display:inline-block;padding:1px 7px;border-radius:999px;font-size:11px;background:#eef2ff;color:#3730a3}}
</style></head><body>
<header><h1>{title}</h1><div class="meta">生成于 {today} · 共 {n} 条 · 来自 {nsrc} 篇文献</div></header>
<main>
<div class="card"><strong>状态分布</strong>：{status_txt}<br><strong>分类分布</strong>：{cat_txt}</div>
<div class="card"><table>
<thead><tr><th style="width:170px">因子</th><th style="width:100px">分类</th><th>计算定义</th>
<th style="width:110px">频率</th><th style="width:150px">状态</th><th>来源</th></tr></thead>
<tbody>{rows}</tbody></table></div>
</main></body></html>
"""


def main() -> None:
    ap = argparse.ArgumentParser(description="生成因子目录静态站点包")
    ap.add_argument("--validated", required=True, nargs="+")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--title", default="A股中低频因子目录")
    args = ap.parse_args()

    recs: List[Dict[str, Any]] = []
    for p in args.validated:
        recs.extend(load(Path(p)))

    st = Counter(r.get("screening_status", "?") for r in recs)
    cat = Counter(r.get("category", "?") for r in recs)
    rows = []
    for r in recs:
        fv = (r.get("formula_versions") or [{}])[0]
        rows.append(
            "<tr>"
            f"<td><code>{html.escape(str(r.get('factor_name')))}</code></td>"
            f"<td><span class='tag'>{html.escape(str(r.get('category')))}</span></td>"
            f"<td><code>{html.escape(str(r.get('calc_expr') or fv.get('normalized_formula') or ''))}</code></td>"
            f"<td>{html.escape(str(r.get('frequency')))}</td>"
            f"<td>{html.escape(str(r.get('screening_status')))}</td>"
            f"<td>{html.escape(str(r.get('source_title', ''))[:70])}</td>"
            "</tr>"
        )

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    page = TEMPLATE.format(
        title=html.escape(args.title), today=date.today().isoformat(), n=len(recs),
        nsrc=len({r.get("source_title") for r in recs}),
        status_txt="、".join(f"{k} {v}" for k, v in st.most_common()),
        cat_txt="、".join(f"{k} {v}" for k, v in cat.most_common()),
        rows="".join(rows),
    )
    (outdir / "index.html").write_text(page, encoding="utf-8")
    (outdir / "factors.json").write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"bundle -> {outdir} ({len(recs)} records, index.html + factors.json)")


if __name__ == "__main__":
    main()
