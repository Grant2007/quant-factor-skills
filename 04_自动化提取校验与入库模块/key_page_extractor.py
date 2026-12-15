#!/usr/bin/env python3
"""
PDF 关键页定位与 SHA-256 指纹提取脚本 (v2.5)
优化点：
1. 自动清洗 PDF 页眉页脚与多余空行，进一步压缩喂给 AI 的 Token 量；
2. 为每页标注命中标签（[公式] / [样本数据] / [IC回测]），支持输出紧凑 Markdown (--format md) 或 JSON。
"""
import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any, Dict, List

from pypdf import PdfReader

KEY_PATTERNS = {
    "formula": [
        r"\bICIR\b", r"\bRank\s*IC\b", r"\bIC\b", r"\bSharpe\b",
        r"公式", r"定义", r"构造", r"计算方式", r"因子值",
        r"we define", r"constructed as", r"measured as", r"equation",
        r"=\s*\\frac", r"\sum_", r"∑", r"σ", r"μ",
    ],
    "data_sample": [
        r"样本区间", r"股票池", r"沪深", r"中证", r"A股", r"Wind", r"CSMAR",
        r"sample period", r"universe", r"A-share", r"CSI\s*\d+",
        r"point-in-time", r"公告日", r"财报", r"调仓", r"rebalanc",
    ],
    "evaluation": [
        r"分层", r"多空", r"单调性", r"分组收益", r"换手率", r"回测",
        r"quintile", r"decile", r"long-short", r"t-stat", r"Fama-MacBeth",
        r"中性化", r"neutraliz", r"out-of-sample", r"样本外",
    ],
}


def compute_sha256(pdf_path: Path) -> str:
    h = hashlib.sha256()
    with pdf_path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def clean_page_text(raw: str) -> str:
    lines = [ln.strip() for ln in raw.splitlines() if ln.strip()]
    # 过滤纯页码行
    lines = [ln for ln in lines if not re.fullmatch(r"[-—\s]*\d{1,4}[-—\s]*", ln)]
    return "\n".join(lines)


def score_page(text: str) -> Dict[str, Any]:
    hits: Dict[str, int] = {}
    total = 0
    for group, patterns in KEY_PATTERNS.items():
        count = sum(1 for pat in patterns if re.search(pat, text, re.IGNORECASE))
        hits[group] = count
        total += count
    if re.search(r"\d+\.\d+%?", text) and hits["evaluation"] > 0:
        total += 2
    tags = []
    if hits["formula"] > 0:
        tags.append("公式")
    if hits["data_sample"] > 0:
        tags.append("样本数据")
    if hits["evaluation"] > 0:
        tags.append("IC回测")
    return {"score": total, "hits": hits, "tags": tags}


def extract_key_pages(pdf_path: Path, top_k: int = 8, always_include_first: int = 2) -> Dict[str, Any]:
    reader = PdfReader(str(pdf_path))
    num_pages = len(reader.pages)
    pages_info: List[Dict[str, Any]] = []

    for idx, page in enumerate(reader.pages):
        cleaned = clean_page_text(page.extract_text() or "")
        sc = score_page(re.sub(r"\s+", " ", cleaned))
        pages_info.append({
            "page_num": idx + 1,
            "score": sc["score"],
            "tags": sc["tags"],
            "hits": sc["hits"],
            "text": cleaned,
        })

    selected_nums = set(range(1, min(always_include_first, num_pages) + 1))
    for item in sorted(pages_info, key=lambda x: (-x["score"], x["page_num"])):
        if len(selected_nums) >= top_k + always_include_first:
            break
        if item["score"] > 0:
            selected_nums.add(item["page_num"])

    selected_pages = sorted(
        [p for p in pages_info if p["page_num"] in selected_nums],
        key=lambda x: x["page_num"],
    )

    return {
        "file_name": pdf_path.name,
        "sha256": compute_sha256(pdf_path),
        "total_pages": num_pages,
        "selected_page_numbers": [p["page_num"] for p in selected_pages],
        "token_saving_ratio": round(1.0 - len(selected_pages) / max(num_pages, 1), 3),
        "pages": selected_pages,
    }


def to_compact_markdown(result: Dict[str, Any]) -> str:
    parts = [
        f"# PDF 关键页摘录: {result['file_name']}",
        f"- SHA-256: `{result['sha256']}` | 总页数: {result['total_pages']} | 提取页码: {result['selected_page_numbers']} (节省 {result['token_saving_ratio']*100:.1f}%)",
        "",
    ]
    for p in result["pages"]:
        tag_str = ", ".join(p["tags"]) if p["tags"] else "首页/目录"
        parts.append(f"## 第 {p['page_num']} 页 [{tag_str}] (得分 {p['score']})")
        parts.append(p["text"])
        parts.append("")
    return "\n".join(parts)


def main():
    parser = argparse.ArgumentParser(description="提取量化论文/研报 PDF 关键页 (v2.5)")
    parser.add_argument("--input", required=True, help="输入 PDF 文件路径")
    parser.add_argument("--output", help="输出文件路径")
    parser.add_argument("--top-k", type=int, default=8, help="除首页/次页外最多提取的关键页数")
    parser.add_argument("--format", choices=["json", "md"], default="json", help="输出格式")
    args = parser.parse_args()

    result = extract_key_pages(Path(args.input), top_k=args.top_k)
    content = to_compact_markdown(result) if args.format == "md" else json.dumps(result, ensure_ascii=False, indent=2)

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(content, encoding="utf-8")
        print(json.dumps({
            "status": "ok",
            "sha256": result["sha256"],
            "selected_pages": result["selected_page_numbers"],
            "token_saving_ratio": result["token_saving_ratio"],
            "output": str(out_path),
        }, ensure_ascii=False))
    else:
        print(content)


if __name__ == "__main__":
    main()
