#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""⑥ 正式入库的三件交付物：冻结版本 / 血缘登记 / 因子卡。

输入：factor_dict.json（唯一真源，124 条）
产出（全部由本脚本生成，不要手改）：
  factor-db/factors/<slug>.json      冻结版本：一条因子一个 JSON（record 快照 + 冻结元信息）
  factor-db/factors/LINEAGE.json     血缘登记：因子 → 来源 → 指纹 → 冻结文件 → 家族
  factor-db/factors/CARDS.md         因子卡：人可读，一条一节

幂等：record 内容（去掉 frozen_at 后）的 sha256 不变时，沿用旧 frozen_at、不重写文件，
所以重跑 pipeline 不会让 124 个文件 +3 个索引文件变脏。
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]          # factor-db/
QFS = ROOT.parent
sys.path.insert(0, str(ROOT))
from qfdb.records import slug  # noqa: E402

DICT_PATH = QFS / "factor_dict.json"
OUT_DIR = ROOT / "factors"
CARDS = OUT_DIR / "CARDS.md"
LINEAGE = OUT_DIR / "LINEAGE.json"

VOLATILE = ("frozen_at", "record_sha256")


def canon(rec: dict) -> str:
    return json.dumps(rec, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha(rec: dict) -> str:
    return hashlib.sha256(canon(rec).encode("utf-8")).hexdigest()[:16]


def family(name: str) -> str:
    b = re.sub(r"(?i)[_\-\s]?(v\d+|\d+d|\d+m|\d+y|\d+d月|\d+月)$", "", name)
    return slug(b)[:24]


def lineage_of(rec: dict) -> dict:
    return {
        "source_type": rec.get("source_type"),
        "source_title": rec.get("source_title"),
        "source_url": rec.get("source_url"),
        "authors_institution": rec.get("authors_institution"),
        "evidence_level": rec.get("evidence_level"),
        "access_status": rec.get("access_status"),
        "formula_page": (rec.get("formula_versions") or [{}])[0].get("source_page_table"),
        "added_by": rec.get("added_by"),
        "fingerprint": rec.get("_fingerprint"),
    }


def card(rec: dict, meta: dict) -> str:
    fv = (rec.get("formula_versions") or [{}])[0]
    m = rec.get("reported_metrics") or {}
    vars_ = rec.get("variables") or []
    data = rec.get("required_data") or []
    lines = [
        f"## {rec['factor_name']}",
        "",
        f"- **分类**：{rec.get('category')} ｜ **方向**：{rec.get('direction')} ｜ **频率**：{rec.get('frequency')} ｜ **市场**：{rec.get('market')}",
        f"- **版本**：{meta['frozen_version']} ｜ **指纹**：`{meta['fingerprint']}` ｜ **冻结**：{meta['frozen_at']}",
        f"- **状态**：{rec.get('screening_status')} ｜ **dict_tier**：{rec.get('dict_tier')} ｜ **复核优先级**：{rec.get('review_priority')} ｜ **得分**：{rec.get('score_final')}",
        "",
    ]
    if rec.get("duplicate_of"):
        ev = rec.get("duplicate_of_evidence") or {}
        lines += [
            f"**重复关系**：与 `{rec['duplicate_of']}` 八门指标向量逐位同值"
            f"（{ev.get('batch', '—')}：rank_ic {ev.get('rank_ic')} / t {ev.get('rank_ic_t')} / "
            f"net {ev.get('net_annualized')}）→ 本行只是留档副本，不入策略池。",
            "",
        ]
    lines += [
        f"**投资逻辑**：{rec.get('financial_logic', '').strip()}",
        "",
        f"**定义**：{rec.get('definition', '').strip()}",
        "",
        "**公式**",
        "",
        "```",
        (rec.get("calc_expr") or "").strip(),
        "```",
        "",
    ]
    if rec.get("std_formula"):
        lines += [f"- 标准化（ASCII）：`{rec['std_formula']}`（{rec.get('std_status')}，面板可得：{rec.get('std_in_panel')}）", ""]
    if rec.get("std_fields"):
        lines += [f"- 字段：{', '.join(rec['std_fields'])}", ""]
    lines += [
        f"- 原始式：`{fv.get('raw_formula', '')}`",
        f"- 出处：{fv.get('source_page_table', '')}",
        "",
    ]
    if vars_:
        lines += ["**变量**", "", "| 符号 | 含义 | 窗口/滞后 |", "|---|---|---|"]
        for v in vars_[:12]:
            lines.append(f"| {v.get('symbol', '')} | {v.get('meaning', '')} | {v.get('lookback_or_lag', '') or '-'} |")
        lines.append("")
    if data:
        fields = ", ".join(str(d.get("field")) for d in data)
        lines += [f"**数据需求**：{fields}", ""]
    if m.get("source_quote"):
        lines += [f"**自报指标出处**：{m['source_quote'].strip()[:300]}", ""]
    lines += [
        f"**血缘**：{meta['lineage']['source_type']}《{meta['lineage']['source_title']}》"
        f"（{meta['lineage']['authors_institution']}，{meta['lineage']['evidence_level']}）"
        f" ← `{meta['lineage']['added_by']}` ｜ {meta['lineage']['source_url']}",
        "",
        f"**冻结文件**：`{meta['frozen_file']}` ｜ **记录 sha**：`{meta['record_sha256']}`",
        "",
    ]
    issues = rec.get("open_issues") or []
    if issues:
        lines += ["**待解决**："] + [f"- {x}" for x in issues] + [""]
    return "\n".join(lines)


def main() -> int:
    argv = sys.argv[1:]
    dry = "--dry-run" in argv
    recs = json.loads(DICT_PATH.read_text(encoding="utf-8"))
    n = len(recs)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "cards").mkdir(exist_ok=True)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    entries: list[dict] = []
    new = kept = 0
    for rec in recs:
        nm = rec["factor_name"]
        sl = slug(nm)
        fp = rec.get("_fingerprint") or ""
        fv = (rec.get("formula_versions") or [{}])[0]
        version = fv.get("version_label") or "unspecified"
        rec_sha = sha(rec)
        fpath = OUT_DIR / f"{sl}.json"
        frozen_at = now
        if fpath.exists():
            try:
                old = json.loads(fpath.read_text(encoding="utf-8"))
                # record_sha256 / frozen_at 在 meta 下（不是顶层——写顶层会永远读不到、每轮都判 new）
                om = old.get("meta") or old
                if om.get("record_sha256") == rec_sha and om.get("frozen_at"):
                    frozen_at = om["frozen_at"]            # 未变：沿用，保证字节稳定
                    kept += 1
                else:
                    new += 1
            except Exception:
                new += 1
        else:
            new += 1

        meta = {
            "factor_name": nm,
            "slug": sl,
            "frozen_version": version,
            "frozen_at": frozen_at,
            "fingerprint": fp,
            "record_sha256": rec_sha,
            "frozen_file": f"factors/{sl}.json",
            "lineage": lineage_of(rec),
        }
        payload = {"meta": meta, "record": rec}
        if not dry:
            fpath.write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
                             encoding="utf-8", newline="\n")
            (OUT_DIR / "cards" / f"{sl}.md").write_text(
                card(rec, meta) + "\n", encoding="utf-8", newline="\n")

        entries.append({
            "slug": sl,
            "factor_name": nm,
            "family": family(nm),
            "frozen_version": version,
            "fingerprint": fp,
            "record_sha256": rec_sha,
            "frozen_file": f"factors/{sl}.json",
            "card_file": f"factors/cards/{sl}.md",
            "frozen_at": frozen_at,
            "lineage": meta["lineage"],
            # 2026-12-24 十五期：重复副本指向的正本（None = 不是副本）
            "duplicate_of": rec.get("duplicate_of"),
        })

    entries.sort(key=lambda e: e["factor_name"])
    lin = {
        "generated_from": "factor_dict.json",
        "n_factors": n,
        "note": "由 factor-db/scripts/freeze_factors.py 生成；factor_dict.json 是唯一真源，此处只登记不编辑",
        "entries": entries,
    }
    if not dry:
        LINEAGE.write_text(json.dumps(lin, ensure_ascii=False, indent=1) + "\n",
                           encoding="utf-8", newline="\n")
        head = [
            "# 因子卡（自动生成）",
            "",
            f"> 由 `factor-db/scripts/freeze_factors.py` 从 `factor_dict.json` 生成，共 {n} 条。",
            "> 单条卡：`factors/cards/<slug>.md`；冻结版本：`factors/<slug>.json`；血缘：`factors/LINEAGE.json`。",
            "",
        ]
        body = [card(r, {"frozen_version": (r.get("formula_versions") or [{}])[0].get("version_label") or "unspecified",
                         "frozen_at": next(e["frozen_at"] for e in entries if e["factor_name"] == r["factor_name"]),
                         "fingerprint": r.get("_fingerprint") or "",
                         "record_sha256": sha(r),
                         "frozen_file": f"factors/{slug(r['factor_name'])}.json",
                         "lineage": lineage_of(r)})
                for r in sorted(recs, key=lambda x: x["factor_name"])]
        CARDS.write_text("\n".join(head) + "\n" + "\n".join(body) + "\n",
                         encoding="utf-8", newline="\n")

    print(f"factors={n} new={new} unchanged={kept} lineage={LINEAGE.name} cards={CARDS.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
