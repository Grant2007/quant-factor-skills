#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""broker_enrich.py — 用慧博详情接口补「长摘要」（免费，不需登录）。

列表页摘要约 120 字（截断），详情页 `研究报告内容` 块约 200-400 字（还带「展开全文」）。
本脚本只对 `is_diary=false` 的候选补长摘要，避免无谓请求。

输入/输出：data/raw/broker_candidates.json（原地补 `abstract_long` / `author_full` / `pages`）
"""
from __future__ import annotations

import http.cookiejar as cj
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "raw" / "broker_candidates.json"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"


def opener() -> urllib.request.OpenerDirector:
    jar = cj.CookieJar()
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    op.addheaders = [("User-Agent", UA)]
    return op


def detail_abstract(op: urllib.request.OpenerDirector, url: str) -> str:
    h = op.open(url, timeout=40).read().decode("utf-8", "ignore")
    m = re.search(r"var\s+ncid\s*=\s*['\"]([^'\"]+)", h)
    if not m:
        return ""
    data = urllib.parse.urlencode({"ncid": m.group(1)}).encode()
    req = urllib.request.Request(
        "https://www.hibor.com.cn/hiborweb/DocDetail/NewContent", data=data,
        headers={"User-Agent": UA, "Referer": url, "X-Requested-With": "XMLHttpRequest",
                 "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"})
    body = op.open(req, timeout=40).read().decode("utf-8", "ignore")
    i = body.find("研究报告内容")
    j = body.find("展开全文")
    if i < 0:
        return ""
    seg = body[i:j if j > i else i + 4000]
    t = re.sub(r"<[^>]+>", " ", seg)
    t = re.sub(r"&nbsp;?", " ", t)
    t = t.split('class="all-abstruct"')[0]
    t = re.sub(r"<[^>]*$", "", t)
    t = re.sub(r"\s+", " ", t)
    t = t.replace("研究报告内容 分享至：", "").strip()
    return t[:600]


def main() -> int:
    cands = json.loads(DATA.read_text(encoding="utf-8"))
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    op = opener()
    n = 0
    for c in cands:
        if c.get("is_diary") and not only:
            continue
        if c.get("abstract_long") and len(c["abstract_long"]) > len(c.get("abstract", "")):
            continue
        try:
            long = detail_abstract(op, c["url"])
        except Exception as e:  # noqa: BLE001
            print("  err", c["url"][-20:], e)
            continue
        if long:
            c["abstract_long"] = long
            n += 1
        time.sleep(0.3)
    DATA.write_text(json.dumps(cands, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"enriched {n} / {len(cands)}")
    for c in cands[:5]:
        if c.get("abstract_long"):
            print("\n==", c["title"][:56])
            print("  ", c["abstract_long"][:300])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
