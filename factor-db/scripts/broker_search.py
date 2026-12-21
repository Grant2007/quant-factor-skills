#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""broker_search.py — 抓券商「金融工程」研报候选（免费公开源，不登录）。

信源选择（实测结论，2026-12-17）：
  * **慧博投研资讯「金融工程」分类页**  https://www.hibor.com.cn/microns_18.html
    → 免费、分类精确（整类就是金工），每页 20 条、共 64 页可达。
    → 每条含：机构 / 标题 / 日期 / 作者 / 页数 / 约 120 字摘要（`[详细]` 前的正文）。
    → 详情页正文与 PDF 需登录，所以本层是 `public_prose_archive`（prose 级证据）。
  * **东财研报中心 list API**（qType=2 策略 / 0 个股 / 1 行业）
    → 免费、含 infoCode → PDF 直链 https://pdf.dfcfw.com/pdf/H3_<infoCode>_1.pdf
    → 但实测东财 **基本不收券商金工专题**（3,900 篇策略报告中与慧博金工标题的
      最大 bigram 相似度仅 0.14），所以只作"能配上才有 PDF"的可选项，
      不指望它覆盖。配不上就留 prose（不伪造链接）。

输出：data/raw/broker_candidates.json
  [{title, org, date, author, pages, abstract, url, em_info_code, em_pdf, match_score,
    broker_key, factor_kw}]
"""
from __future__ import annotations

import json
import re
import sys
import time
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw" / "broker_candidates.json"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

# 因子类研报的标题关键词（命中任一即收）
FACTOR_KW = ("因子", "多因子", "单因子", "选股", "量化", "轮动", "择时", "风格",
             "回测", "打分", "alpha", "Alpha", "ALPHA", "指增", "指数增强",
             "量价", "遗传", "机器学习", "深度学习", "微观结构", "选基",
             "行业配置", "资产配置", "情绪", "拥挤度", "另类数据")
# 纯行情点评类（有 FACTOR_KW 命中但内容无因子）→ 降权标记，不丢弃
DIARY_KW = ("日报", "晨报", "快照", "每日", "周报", "月报", "跟踪周")

HIBOR_LIST = "https://www.hibor.com.cn/microns_18{suffix}.html"
HIBOR_REF = "https://www.hibor.com.cn/microns_18.html"


def get(url: str, ref: str, timeout: int = 40) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": ref})
    return urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", "ignore")


# ---------------------------------------------------------------- 慧博 分类页解析
ITEM_RE = re.compile(
    r'<span class="tab_lta"><a href="(/data/[0-9a-f]+\.html)"[^>]*>([^<]+)</a></span>(.*?)(?=<span class="tab_lta">|$)', re.S)


def parse_hibor(html: str) -> list[dict]:
    out = []
    for url, raw_title, blk in ITEM_RE.findall(html):
        title_full = raw_title.strip()
        text = re.sub(r"<[^>]+>", " ", blk)
        text = re.sub(r"\s+", " ", text).strip()
        date = re.search(r"(20\d{2}-\d{2}-\d{2})", text)
        pages = re.search(r"页数：\s*(\d+)\s*页", text)
        author = re.search(r"作者：\s*(\S{1,40}?)\s*(?:评级|页数|$)", text)
        abstract = text.split("[详细]")[0]
        abstract = re.sub(r"^内容摘要\s*", "", abstract).strip()
        org = title_full.split("-")[0].strip()
        # 去掉尾部 "-261217" 形式的日期码
        title = re.sub(r"-\d{6}$", "", title_full).strip()
        out.append({
            "title": title,
            "org": org,
            "date": date.group(1) if date else "",
            "author": (author.group(1).strip() if author else ""),
            "pages": int(pages.group(1)) if pages else None,
            "abstract": abstract[:400],
            "url": "https://www.hibor.com.cn" + url,
            "em_info_code": "",
            "em_pdf": "",
            "match_score": 0.0,
        })
    return out


def fetch_hibor(pages: int = 8) -> list[dict]:
    items: list[dict] = []
    seen: set[str] = set()
    for i in range(pages):
        suffix = "" if i == 0 else f"_{i}"
        try:
            html = get(HIBOR_LIST.format(suffix=suffix), HIBOR_REF)
        except Exception as e:  # noqa: BLE001
            print(f"  hibor page {i} failed: {e}")
            break
        got = parse_hibor(html)
        new = [g for g in got if g["url"] not in seen]
        seen.update(g["url"] for g in new)
        items.extend(new)
        print(f"  hibor page {i}: +{len(new)}")
        time.sleep(0.35)
    return items


# ---------------------------------------------------------------- 东财 PDF 直链（可选增强）
def fetch_em(begin: str, end: str, max_pages: int = 45) -> list[dict]:
    rows: list[dict] = []
    for qtype in (2,):
        for pn in range(1, max_pages + 1):
            u = ("https://reportapi.eastmoney.com/report/list?industryCode=*&pageSize=100&industry=*"
                 f"&rating=&ratingChange=&beginTime={begin}&endTime={end}&pageNo={pn}"
                 f"&fields=&qType={qtype}&orgCode=&code=*&rcode=")
            try:
                d = json.loads(get(u, "https://data.eastmoney.com/report/"))
            except Exception:  # noqa: BLE001
                break
            data = d.get("data") or []
            if not data:
                break
            for x in data:
                rows.append({"org": x.get("orgSName", ""), "title": x.get("title", ""),
                             "date": (x.get("publishDate") or "")[:10], "info_code": x.get("infoCode", "")})
            time.sleep(0.08)
    return rows


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s or "")
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]", "", s.lower())


def bigrams(s: str) -> set[str]:
    return {s[i:i + 2] for i in range(len(s) - 1)} if len(s) > 1 else set()


def similarity(a: str, b: str) -> float:
    A, B = bigrams(norm(a)), bigrams(norm(b))
    return len(A & B) / len(A | B) if A and B else 0.0


def attach_em_pdf(items: list[dict], em_rows: list[dict], threshold: float = 0.55) -> None:
    by_org: dict[str, list[dict]] = {}
    for r in em_rows:
        by_org.setdefault(r["org"].strip(), []).append(r)
    for it in items:
        best, best_s = None, 0.0
        for c in by_org.get(it["org"], []):
            s = similarity(it["title"], c["title"])
            if s > best_s:
                best, best_s = c, s
        it["match_score"] = round(best_s, 3)
        if best and best_s >= threshold:
            it["em_info_code"] = best["info_code"]
            it["em_pdf"] = f"https://pdf.dfcfw.com/pdf/H3_{best['info_code']}_1.pdf"


def merge_existing(picked: list[dict], existing: list[dict]) -> list[dict]:
    """把新抓的候选与旧文件合并（慧博分类页是滚动窗口，不能覆盖丢历史线索）。

    规则：以 `url` 为键；新记录的非空字段覆盖旧值（标题/日期/摘要会更新），
    旧记录独有的字段原样保留（`abstract_long`/`author`/`pages`/`em_pdf` 等
    是 `broker_enrich.py` 花请求补出来的，重抓列表页不会有）。
    不再出现在滚动窗口里的旧记录也留下，按日期倒序。
    """
    by_url: dict[str, dict] = {c["url"]: dict(c) for c in existing if c.get("url")}
    for it in picked:
        old = by_url.get(it["url"])
        if old is None:
            by_url[it["url"]] = dict(it)
            continue
        merged = dict(old)
        for k, v in it.items():
            if v not in (None, "", [], {}):
                merged[k] = v
        by_url[it["url"]] = merged
    return sorted(by_url.values(), key=lambda x: x.get("date") or "", reverse=True)


def main() -> int:
    pages = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    print("[1/3] 慧博 金融工程 分类页 ...")
    hibor = fetch_hibor(pages)
    print(f"      共 {len(hibor)} 条")

    print("[2/3] 关键词筛选（因子类）...")
    picked = []
    for it in hibor:
        kws = [k for k in FACTOR_KW if k in it["title"]]
        if not kws:
            continue
        it = dict(it)
        it["broker_key"] = ",".join(kws)
        it["is_diary"] = any(d in it["title"] for d in DIARY_KW)
        picked.append(it)
    print(f"      因子类 {len(picked)} 条（其中 {sum(1 for p in picked if p['is_diary'])} 条属日报/周报类）")

    print("[3/3] 尝试配东财 PDF 直链（可选）...")
    em = fetch_em("2025-01-01", "2026-12-17")
    print(f"      东财策略报告 {len(em)} 条")
    attach_em_pdf(picked, em)
    print(f"      配上 PDF {sum(1 for p in picked if p['em_pdf'])} 条")

    OUT.parent.mkdir(parents=True, exist_ok=True)

    # 慧博分类页是滚动窗口（实测只 11 页/200 条 ≈ 5 周）：本次抓到的只是最近一小段。
    # 直接覆盖会冲掉窗口外还留着的历史线索 + broker_enrich 补出来的 abstract_long。
    existing: list[dict] = []
    if OUT.exists():
        try:
            existing = json.loads(OUT.read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            print(f"      [warn] 读旧候选失败（当作空）: {e}")
    if existing:
        before = len(picked)
        picked = merge_existing(picked, existing)
        print(f"      合并旧线索: 本次 {before} + 旧 {len(existing)} -> {len(picked)} 条")

    OUT.write_text(json.dumps(picked, ensure_ascii=False, indent=1), encoding="utf-8")
    for m in picked[:15]:
        print("   ", m["date"], m["org"], "|", m["title"][:56], "|", m["pages"], "p",
              "| diary" if m["is_diary"] else "")
    print(f"-> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
