#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""add_dict_factors.py — 把校验通过的候选因子并入「因子字典」。

SKILL 01/02 的入库步骤引用本脚本（`add_dict_factors.py --src-type 高校论文`），但原仓库未附。
本实现严格按 SKILL 的现行口径：

  * 默认只收 `screening_status in {qualified_candidate, needs_human_review}` 的条目；
    `--include-rejected` 时连 rejected 一并收录（容纳性优先：字典求全，验证门再严筛），
    并用 `dict_tier` 标注层级：candidate（有可核对指标） / dictionary_only（仅结构化收录）；
  * 同一「因子名称 + 计算表达式」已存在 -> 跳过，保留首次记录（幂等，可反复跑）。
    去重键与 qfdb.records.fingerprint（sha256(name||calc_expr)[:16]）同一真源：
    原文写得不一样、但 calc_expr 相同的，算同一个因子，不重复收录。
  * 支持按来源类型增量入库：`--src-type 高校论文|券商研报|公开因子库`。

用法:
  python add_dict_factors.py --factors data/round1_validated.json --dict factor_dict.json \
        --src-type 高校论文
  python add_dict_factors.py --factors x.json --dict factor_dict.json --src-type 高校论文 --dry-run
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Dict, List

KEEP_STATUS = {"qualified_candidate", "needs_human_review", "reference_only"}


def key_of(r: Dict[str, Any]) -> str:
    """去重键：与 qfdb.records.fingerprint 同一真源（name + calc_expr）。"""
    name = r.get("factor_name", "")
    expr = r.get("calc_expr")
    if not expr:
        fv = (r.get("formula_versions") or [{}])[0]
        expr = fv.get("raw_formula") or ""
    h = hashlib.sha256()
    h.update((name + "||" + str(expr)).encode("utf-8"))
    return h.hexdigest()[:16]


def load_json_any(path: Path) -> List[Dict[str, Any]]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, dict) and "factors" in raw:
        return raw["factors"]
    return raw if isinstance(raw, list) else [raw]


def main() -> None:
    ap = argparse.ArgumentParser(description="候选因子并入因子字典 (幂等)")
    ap.add_argument("--factors", required=True, nargs="+", help="一个或多个标准化因子 JSON（列表或单条）")
    ap.add_argument("--dict", default="factor_dict.json", help="因子字典 JSON 路径（作为追加目标）")
    ap.add_argument("--src-type", default="高校论文", help="来源类型：高校论文 / 券商研报 / 公开因子库")
    ap.add_argument("--include-rejected", action="store_true",
                    help="连 rejected 一并收录（容纳性优先：字典求全，用 dict_tier 标注层级）")
    ap.add_argument("--dry-run", action="store_true", help="只报告将新增/跳过的数量，不写文件")
    args = ap.parse_args()

    keep_status = KEEP_STATUS | ({"rejected"} if args.include_rejected else set())

    dict_path = Path(args.dict)
    existing: List[Dict[str, Any]] = load_json_any(dict_path) if dict_path.exists() else []
    seen = {key_of(r): r for r in existing}

    added: List[Dict[str, Any]] = []
    refreshed = 0
    skipped_dup = 0
    skipped_status = 0
    for f in args.factors:
        for rec in load_json_any(Path(f)):
            if rec.get("screening_status") not in keep_status:
                skipped_status += 1
                continue
            k = key_of(rec)
            if k in seen:
                # 幂等：不新增，但把上游后来补的溯源字段回填（direction 是本轮补的，
                # 旧字典里 33 条缺它，导致负向因子在看板里看不出方向）
                tgt = seen[k]
                for field in ("direction", "direction_basis"):
                    if rec.get(field) and not tgt.get(field):
                        tgt[field] = rec[field]
                        refreshed += 1
                skipped_dup += 1
                continue
            seen[k] = rec = dict(rec)
            rec.setdefault("source_type", args.src_type)
            rec["source_type"] = args.src_type
            rec["added_by"] = "add_dict_factors.py"
            rec["dict_tier"] = (
                "dictionary_only" if rec.get("screening_status") == "rejected" else "candidate"
            )
            added.append(rec)

    print(
        f"src_type={args.src_type} | 新增 {len(added)} | 重复跳过 {skipped_dup} | "
        f"状态不符跳过 {skipped_status} | 字典合计 {len(existing) + len(added)}"
    )
    if args.dry_run:
        for r in added[:10]:
            print("  +", r.get("factor_name"), "|", r.get("category"))
        return

    out = existing + added
    dict_path.parent.mkdir(parents=True, exist_ok=True)
    dict_path.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"写入 {dict_path}")


if __name__ == "__main__":
    main()
