#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pdf_formula_probe.py — 从慧博客户端下载的研报 PDF 里捞「公式候选句」。

背景：factor_dict.json 里有 40 条 `calc_expr` 是「待公式」占位，慧博网页版
（免登录 NewContent）正文只给 141-151 字摘要，拿不到算式。PDF 只能走
慧博智能策略终端（HiborClient.exe）下载，落到本机后再用本脚本捞公式。

本脚本只做「候选句定位」，不自动改字典：公式必须人看一眼再写回去，
免得把回归式/示例数当成因子定义。

用法：
    python scripts/pdf_formula_probe.py --pdf X.pdf --keyword RPV
    python scripts/pdf_formula_probe.py --pdf X.pdf --keyword 因子 --json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

FORMULA_HINTS = (
    "公式", "定义", "构造", "计算方式", "计算", "因子值", "指标", "表达式",
    "其中", "表示", "取值为", "标准化", "去极值",
)
# 行内含等号 / 分式 / 求和号，通常就是算式本体
MATH_RE = re.compile(r"(=|＝|∑|√|/|\bexp\b|\bln\b|\bsum\b|\(.*\).*\(.*\))")


def sha256_of(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def iter_lines(pdf: Path):
    """逐页逐行产出 (页码, 行文本)。"""
    from pypdf import PdfReader

    reader = PdfReader(str(pdf))
    for i, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
        except Exception:
            continue
        for ln in text.splitlines():
            s = re.sub(r"\s+", " ", ln).strip()
            if s:
                yield i, s


def score_line(line: str, keyword: str) -> int:
    s = 0
    if keyword and keyword.lower() in line.lower():
        s += 4
    for h in FORMULA_HINTS:
        if h in line:
            s += 1
    if MATH_RE.search(line):
        s += 2
    # 太短的多半是页眉页脚 / 表格碎片
    if len(line) < 8:
        s -= 2
    if len(line) > 300:
        s -= 1
    return s


def probe(pdf: Path, keyword: str, top: int) -> dict:
    scored = []
    for page_no, line in iter_lines(pdf):
        s = score_line(line, keyword)
        if s >= 4:
            scored.append((s, page_no, line))
    scored.sort(key=lambda t: (-t[0], t[1]))
    return {
        "pdf": pdf.name,
        "sha256": sha256_of(pdf),
        "keyword": keyword,
        "n_candidates": len(scored),
        "candidates": [
            {"score": s, "page": p, "line": ln[:400]} for s, p, ln in scored[:top]
        ],
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="从研报 PDF 里捞因子公式候选句")
    ap.add_argument("--pdf", required=True, help="PDF 路径")
    ap.add_argument("--keyword", default="", help="因子名/别名，命中加权")
    ap.add_argument("--top", type=int, default=12)
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    args = ap.parse_args()

    pdf = Path(args.pdf)
    if not pdf.is_file():
        raise SystemExit(f"PDF 不存在: {pdf}")

    res = probe(pdf, args.keyword, args.top)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return

    print(f"PDF: {res['pdf']}")
    print(f"sha256: {res['sha256']}")
    print(f"keyword: {res['keyword'] or '(none)'} | 候选句: {res['n_candidates']}")
    for c in res["candidates"]:
        print(f"  [p{c['page']:>3} score={c['score']:>2}] {c['line'][:200]}")


if __name__ == "__main__":
    main()
