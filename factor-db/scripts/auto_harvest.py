#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""auto_harvest.py — 自动化第二步：按 triage 排序抓 PDF、抽关键页、量测「因子密度」。

省 token 的逻辑：
  * 下载是脚本的事（不占 token）
  * 关键页提取用公司 key_page_extractor（--top-k 6，实测省 50-60% 正文）
  * 用正则从关键页里数公式行 / IC 数字 / 表格行，得到一个可比的「因子密度」分数，
    让后续只需要读排名前几篇的关键页，不用把 27 篇摘要 + 5 篇全文都塞进上下文。

用法:
  python scripts/auto_harvest.py --top 8                 # 只处理 triage 前 8 篇
  python scripts/auto_harvest.py --skip-existing          # 跳过已有关键页的
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QFS = ROOT.parent
EXTRACTOR = QFS / "04_自动化提取校验与入库模块" / "key_page_extractor.py"
TRIAGE = ROOT / "data" / "raw" / "triage.json"
PDF_DIR = ROOT / "data" / "pdf"
KP_DIR = ROOT / "data" / "key_pages"
OUT = ROOT / "data" / "raw" / "harvest_plan.json"

# 公式行：`NAME = expr`（宽松）— 行首标识符后跟 = 或 ≈ 或 ≃
FORMULA_RE = re.compile(r"^\s*[A-Za-z_][A-Za-z_0-9 \^\*\.\(\)]{0,30}\s*[=≈≃]\s*\S.{2,90}$", re.M)
IC_RE = re.compile(r"(IC|RankIC|Rank IC|ICIR|IR)\s*[:=]?\s*[−\-]?\d?\.\d{2,4}")
PERF_RE = re.compile(r"(Sharpe|annuali[sz]ed|MDD|max(imum)? drawdown|excess return)", re.I)
# 变量定义行：`x: description` / `- Name: description`（论文特征清单常用这种列举）
VAR_DEF_RE = re.compile(r"^\s*(?:[-•*]\s*)?[A-Z][A-Za-z0-9 _]{2,32}\s*[::]\s*\S.{2,80}$", re.M)
# 表格行（pipe/多列数字），因子清单表常以表格呈现
TABLE_ROW_RE = re.compile(r"^\s*\S.{0,60}(\s{2,}|\|)\s*[−\-]?\d?\.\d{2,4}(\s|\||$)", re.M)


def download(arxiv_id: str) -> Path | None:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    dst = PDF_DIR / f"{arxiv_id}.pdf"
    if dst.exists() and dst.stat().st_size > 10_000:
        return dst
    url = f"https://arxiv.org/pdf/{arxiv_id}"
    req = urllib.request.Request(url, headers={"User-Agent": "factor-db-harvest/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read()
        if not data.startswith(b"%PDF"):
            print(f"  [warn] not a PDF: {arxiv_id} ({len(data)}B)")
            return None
        dst.write_bytes(data)
        return dst
    except Exception as exc:  # noqa: BLE001
        print(f"  [warn] download failed {arxiv_id}: {exc}")
        return None


def key_pages(pdf: Path, arxiv_id: str, top_k: int = 6) -> Path | None:
    KP_DIR.mkdir(parents=True, exist_ok=True)
    out = KP_DIR / f"{arxiv_id}.md"
    if out.exists() and out.stat().st_size > 1000:
        return out
    if not EXTRACTOR.exists():
        print(f"  [warn] extractor missing: {EXTRACTOR}")
        return None
    proc = subprocess.run(
        [sys.executable, str(EXTRACTOR), "--input", str(pdf), "--output", str(out),
         "--top-k", str(top_k), "--format", "md"],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        print(f"  [warn] extractor failed {arxiv_id}: {proc.stderr[-200:]}")
        return None
    return out


def density(md_text: str) -> dict:
    n_formula = len(FORMULA_RE.findall(md_text))
    n_ic = len(IC_RE.findall(md_text))
    n_perf = len(PERF_RE.findall(md_text))
    n_var = len(VAR_DEF_RE.findall(md_text))
    n_tbl = len(TABLE_ROW_RE.findall(md_text))
    # 经验式：能抄出"可核对因子"的信号 = 公式 + 变量定义 + 表格数字 + IC/绩效
    score = n_formula * 2 + n_var * 2 + n_ic * 3 + n_perf + n_tbl // 3
    return {"formula_lines": n_formula, "var_defs": n_var, "ic_mentions": n_ic,
            "perf_mentions": n_perf, "table_rows": n_tbl, "density_score": score}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=8)
    ap.add_argument("--top-k", type=int, default=6)
    ap.add_argument("--skip-existing", action="store_true")
    args = ap.parse_args()

    triaged = json.loads(TRIAGE.read_text(encoding="utf-8"))
    plan = []
    for i, it in enumerate(triaged[: args.top], 1):
        aid = it["arxiv_id"]
        kp = KP_DIR / f"{aid}.md"
        if args.skip_existing and kp.exists():
            txt = kp.read_text(encoding="utf-8", errors="ignore")
            plan.append({**it, **density(txt), "key_pages": str(kp), "cached": True})
            print(f"[{i}/{args.top}] {aid} cached  {plan[-1]['density_score']}")
            continue
        pdf = download(aid)
        if not pdf:
            continue
        time.sleep(1)
        got = key_pages(pdf, aid, args.top_k)
        if not got:
            continue
        txt = got.read_text(encoding="utf-8", errors="ignore")
        d = density(txt)
        plan.append({**it, **d, "key_pages": str(got), "cached": False})
        print(f"[{i}/{args.top}] {aid} pdf={pdf.stat().st_size//1024}KB "
              f"formula={d['formula_lines']} ic={d['ic_mentions']} score={d['density_score']}")

    plan.sort(key=lambda x: -x.get("density_score", 0))
    OUT.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n-> {OUT}  ({len(plan)} papers)")
    print("top by density:")
    for p in plan[:6]:
        print(f"  {p['density_score']:5d}  {p['arxiv_id']:16s} {p['title'][:64]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
