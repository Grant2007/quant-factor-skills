#!/usr/bin/env python3
"""Step 1 of the first-round factor harvest: arXiv discovery.

Queries arXiv for A-share / China equity factor papers, writes raw candidate
records to data/raw/arxiv_candidates.json. No claims are made about factors
here — this is only a discovery list (metadata + abstract).
"""
import json
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw" / "arxiv_candidates.json"

QUERIES = [
    'all:"A-share" AND all:factor',
    'all:"China" AND all:"cross-section" AND all:returns',
    'all:"Chinese stock market" AND all:anomaly',
    'abs:"China" AND abs:factor AND abs:returns',
    'abs:"A-share" AND abs:"factor"',
    'all:"factor investing" AND all:China',
    'abs:"anomaly" AND abs:"Chinese"',
    'abs:"stock return predictability" AND abs:"China"',
]
# Local relevance filter: abstract must mention a China market OR be an equity-factor paper
# (guards against arXiv's loose phrase matching returning e.g. physics papers).
CHINA_TERMS = ("a-share", "a share", "china", "chinese", "shanghai", "shenzhen", "csi 300", "csi300", "csi 500", "csi 1000")
MARKET_TERMS = ("stock", "equit", "cross-section", "cross section", "asset pricing", "anomal", "factor")
FACTOR_TERMS = ("factor", "anomaly", "anomalies", "cross-section", "cross section", "predictab", "alpha", "return")
# things that trip the loose "china"/"factor" substring match but are not equity research
NOISE_TERMS = ("arborescence", "mammography", "texture", "qubit", "quantum metrology", "photonic", "astronom",
               "galaxy", "telescope", "protein", "molecul", "mri", "genom", "weather", "climate", "sst",
               "android", "subreddit", "microblog", "food price", "spectroscopy", "ionospher", "delivery",
               "animal welfare", "education", "health", "taiji", "svom", "llm agent", "vision", "text render",
               "audio", "speech", "recommend", "chip", "gpu", "mixture-of-experts")
NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}


def fetch(query: str, max_results: int = 40):
    url = (
        "https://export.arxiv.org/api/query?"
        + urllib.parse.urlencode(
            {
                "search_query": query,
                "start": 0,
                "max_results": max_results,
                "sortBy": "submittedDate",
                "sortOrder": "descending",
            }
        )
    )
    req = urllib.request.Request(url, headers={"User-Agent": "factor-db-harvest/0.1"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def parse(xml_bytes: bytes):
    root = ET.fromstring(xml_bytes)
    out = []
    for e in root.findall("a:entry", NS):
        def t(tag):
            el = e.find(tag, NS)
            return (el.text or "").strip() if el is not None else ""

        cats = [c.get("term") for c in e.findall("a:category", NS)]
        out.append(
            {
                "arxiv_id": t("a:id").rsplit("/", 1)[-1],
                "title": " ".join(t("a:title").split()),
                "abstract": " ".join(t("a:summary").split()),
                "published": t("a:published"),
                "updated": t("a:updated"),
                "authors": [a.find("a:name", NS).text for a in e.findall("a:author", NS)],
                "categories": cats,
                "url": t("a:id"),
                "pdf": next(
                    (
                        l.get("href")
                        for l in e.findall("a:link", NS)
                        if l.get("title") == "pdf"
                    ),
                    "",
                ),
            }
        )
    return out


def is_relevant(it) -> bool:
    blob = (it["title"] + " " + it["abstract"]).lower()
    if any(t in blob for t in NOISE_TERMS):
        return False
    return (
        any(t in blob for t in CHINA_TERMS)
        and any(t in blob for t in MARKET_TERMS)
        and any(t in blob for t in FACTOR_TERMS)
    )


def main():
    # 与旧文件合并：arxiv 查询结果是「按关键词最新 N 条」的窗口，
    # 直接覆盖会把上一轮抓到、但本轮查询没覆盖到的论文丢掉。
    seen = {}
    if OUT.exists():
        try:
            for old in json.loads(OUT.read_text(encoding="utf-8")):
                if old.get("arxiv_id"):
                    seen[old["arxiv_id"]] = old
        except Exception as e:  # noqa: BLE001
            print(f"[warn] 读旧候选失败（当作空）: {e}")
    carried = len(seen)
    dropped = 0
    for q in QUERIES:
        try:
            items = parse(fetch(q))
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] query failed: {q} -> {exc}")
            continue
        new = 0
        for it in items:
            if not is_relevant(it):
                dropped += 1
                continue
            if it["arxiv_id"] not in seen:
                it["found_by"] = [q]
                seen[it["arxiv_id"]] = it
                new += 1
            elif q not in seen[it["arxiv_id"]].get("found_by", []):
                seen[it["arxiv_id"]].setdefault("found_by", []).append(q)
        print(f"{q} -> {len(items)} hits ({new} new, relevant-filtered)")
        time.sleep(3)  # arXiv asks for >=3s between programmatic calls
    print(f"irrelevant dropped: {dropped} (carried over from previous file: {carried})")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        json.dumps(sorted(seen.values(), key=lambda x: x["published"], reverse=True),
                   ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"total unique: {len(seen)} -> {OUT}")


if __name__ == "__main__":
    main()
