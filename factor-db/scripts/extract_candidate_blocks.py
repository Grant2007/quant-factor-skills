#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""extract_candidate_blocks.py — 从关键页里只抽出「因子定义块」，供 LLM 只读这一小块。

动机：关键页 10-45KB/篇，真正要读的是中间那张"特征/因子定义"表（通常 0.5-3KB）。
本脚本用三种版式规律定位这些块：
  1. 公式行 `NAME = expr`
  2. 定义行 `Name: 描述`
  3. 表格块：`Table N:` / `TABLE N` 标题起，往后到空行/pagebreak/下一标题
  4. 逗号清单行（一行里 >=3 个逗号分隔的词条，如 "ROA, ROE, gross margin, net margin"）
输出 `data/raw/blocks/<arxiv_id>.md`，并报告省下的字符数。

**只做结构化抽取，不做语义判断**：抽出来的块仍需人/模型确认公式是否真被论文定义。

用法:
  python scripts/extract_candidate_blocks.py
  python scripts/extract_candidate_blocks.py --no-table        # 关掉表格块抽取
  python scripts/extract_candidate_blocks.py --input <md...>
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KP_DIR = ROOT / "data" / "key_pages"
OUT_DIR = ROOT / "data" / "raw" / "blocks"

FORMULA = re.compile(r"^\s*[A-Za-z_][A-Za-z_0-9 \^\*\.\(\)]{0,30}\s*[=≈≃]\s*\S.{1,90}$")
NAMEDEF = re.compile(r"^\s*(?:[-•*]\s*)?[A-Z][A-Za-z0-9 _/]{2,32}\s*[:：]\s*\S.{2,90}$")
NUMROW = re.compile(r"^\s*\S.{0,60}(\s{2,}|\|)\s*[−\-]?\d?\.\d{2,4}(\s|\||$)")
# caption 形如 "Table 3: Main evaluation: ..." / "TABLE II" 独立成行；"Table 2 summarizes ..." 是正文引用
TABLE_CAP = re.compile(r"^\s*(?:Table|TABLE|Tab\.)\s*[0-9IVX]+\s*(:|$|[A-Z])")
TABLE_REF = re.compile(r"^\s*(?:Table|TABLE|Tab\.)\s*[0-9IVX]+\s+(?:summar|report|show|provid|list|present|display|compar|contain|calculat|give)", re.I)
LIST_ROW = re.compile(r"^\s*[A-Za-z(][^\n]{10,200}$")
HDR = re.compile(r"^\s*(?:#+\s|\d+(\.\d+)*\s+[A-Z]|table\s+\d|appendix)", re.I)


def comma_list_line(l: str) -> bool:
    """'ROA, ROE, gross margin, net margin, asset turnover' -> True"""
    s = l.strip()
    if s.count(",") < 3:
        return False
    if len(s) > 260:
        return False
    # 词条长度合理（不是句子）
    parts = [p.strip() for p in s.split(",")]
    if any(len(p) > 60 for p in parts):
        return False
    return sum(1 for p in parts if 2 <= len(p) <= 45) >= 4


def looks_like_prose(l: str) -> bool:
    """句子（含常见虚词/结尾逗号）不是定义行 —— 避免 '= +0.005' 这类散文中等式误命中。"""
    s = l.strip()
    words = s.split()
    if len(words) > 14:
        return True
    low = " " + s.lower() + " "
    stop = sum(low.count(w) for w in (" the ", " and ", " of ", " that ", " with ", " we ", " is ", " are "))
    return stop >= 3


def is_def_line(l: str) -> bool:
    if looks_like_prose(l):
        return False
    return bool(FORMULA.match(l) or NAMEDEF.match(l) or NUMROW.match(l)) or comma_list_line(l)


def blocks_from(text: str, min_lines: int = 2, gap: int = 2, use_table: bool = True):
    lines = text.splitlines()
    hits = [i for i, l in enumerate(lines) if is_def_line(l)]

    # 1) 公式/定义/清单行连续块
    groups, cur = [], ([hits[0]] if hits else [])
    for i in hits[1:]:
        if i - cur[-1] <= gap + 1:
            cur.append(i)
        else:
            groups.append(cur)
            cur = [i]
    if cur:
        groups.append(cur)

    spans = []
    for g in groups:
        if len(g) < min_lines:
            continue
        spans.append((max(0, g[0] - 1), min(len(lines) - 1, g[-1] + 2)))

    # 2) Table caption 块（"Table 1: ..." 之后到空行/页断）
    if use_table:
        for line_no, line in enumerate(lines):
            if not TABLE_CAP.match(line) or TABLE_REF.match(line):
                continue
            s = line_no
            e = min(len(lines) - 1, s + 40)
            for j in range(s + 1, e + 1):
                t = lines[j].strip()
                if not t or t == "<<<PAGEBREAK>>>" or TABLE_CAP.match(lines[j]) or HDR.match(lines[j]):
                    e = j - 1
                    break
            spans.append((s, e))

    if not spans:
        return []
    spans.sort()
    merged = [list(spans[0])]
    for s, e in spans[1:]:
        if s <= merged[-1][1] + 2:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])

    return [(s, e, sum(1 for j in range(s, e + 1) if is_def_line(lines[j]))) for s, e in merged]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", nargs="*", default=None)
    ap.add_argument("--min-lines", type=int, default=2)
    ap.add_argument("--no-table", action="store_true")
    args = ap.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    files = [Path(p) for p in args.input] if args.input else sorted(KP_DIR.glob("*.md"))
    report = []
    for f in files:
        if f.name.startswith("_full_"):
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        bs = blocks_from(text, args.min_lines, use_table=not args.no_table)
        chunks = [f"<!-- lines {s+1}-{e+1} ({n} def-lines) -->\n" + "\n".join(lines[s : e + 1]).strip()
                  for (s, e, n) in bs]
        body = "\n\n".join(chunks)
        (OUT_DIR / f"{f.stem}.md").write_text(
            f"# 因子定义块 · {f.stem}\n"
            f"- 来源关键页：`{f.name}`（{len(text)} 字符）\n"
            f"- 抽出块数：{len(bs)}；抽出后 {len(body)} 字符"
            f"（省 {max(0, 100 - round(len(body)*100/max(1,len(text))))}%）\n"
            f"- 说明：仅版式抽取，未做语义判断；进入校验前需确认公式确为该因子定义。\n\n"
            + body + "\n",
            encoding="utf-8",
        )
        report.append({"paper": f.stem, "src_chars": len(text), "block_chars": len(body),
                       "n_blocks": len(bs),
                       "reduction_pct": max(0, 100 - round(len(body) * 100 / max(1, len(text))))})
        print(f"{f.stem:18s} {len(text):6d} -> {len(body):5d} chars  blocks={len(bs):2d}"
              f"  -{report[-1]['reduction_pct']}%")

    (ROOT / "data" / "raw" / "blocks_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    tot_src = sum(r["src_chars"] for r in report)
    tot_blk = sum(r["block_chars"] for r in report)
    print(f"\ntotal {tot_src} -> {tot_blk} chars (-{max(0, 100-round(tot_blk*100/max(1,tot_src)))}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
