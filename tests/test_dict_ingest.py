#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""入库这一步（候选 JSON -> factor_dict.json）的护栏测试。

覆盖 SKILL 01/02 引用的 add_dict_factors.py 的三条口径：
  1) 幂等：同一批因子反复入库不产生重复条目；
  2) 去重：分子式相同即视为同一因子（与 qfdb.records.fingerprint 同一真源）；
  3) 分级：rejected 只在 --include-rejected 下收录，且 dict_tier=dictionary_only。
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

QFS = Path(__file__).resolve().parents[1]
SCRIPT = QFS / "scripts" / "add_dict_factors.py"
DICT = QFS / "factor_dict.json"

sys.path.insert(0, str(QFS / "factor-db"))
from qfdb.records import fingerprint  # noqa: E402


def run_ingest(dict_path: Path, factors: Path, *extra: str) -> str:
    cmd = [sys.executable, str(SCRIPT), "--factors", str(factors), "--dict", str(dict_path),
           "--src-type", "高校论文", *extra]
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=str(QFS))
    assert p.returncode == 0, p.stdout + p.stderr
    return p.stdout


def make_record(name: str, expr: str, raw_formula: str, status: str = "needs_human_review") -> dict:
    return {
        "factor_name": name,
        "calc_expr": expr,
        "formula_versions": [{"version_label": "paper_definition", "raw_formula": raw_formula}],
        "screening_status": status,
        "category": "测试因子",
        "_fingerprint": fingerprint(name, expr),
    }


@pytest.fixture()
def tmp_dict(tmp_path: Path) -> Path:
    d = tmp_path / "factor_dict.json"
    shutil.copy(DICT, d)
    return d


def test_dictionary_invariants():
    """字典本体的一致性：无重复、分级与状态对得上、指纹可复算。"""
    d = json.loads(DICT.read_text(encoding="utf-8"))
    # 2026-12-28 廿八期: +4 条 GTJA191 → 147
    assert len(d) == 151, f"字典条数变了: {len(d)}"
    # 143 = 141 + 2 条 weekly intake 新入库（2026-12-28 08:59 factor_intake_weekly.py 首跑成功：
    #        hibor_5009ec05 / hibor_28b302d8，均为「待公式」占位，hit_type 已补判）
    # 141 = 135 + 6 条「抓新因子补位」（2026-12-24 廿二期 round6_wq_records.py --apply：
    #        5 条 WorldQuant Alpha101（量价秩相关族）+ 1 条长期动量 mom_24_1；库存 4 条
    #        未过八门的都是自研/自抓，用户明确「不行就换新的」）
    # 135 = 130 + 4 条 K 线微结构 + 1 条 ivol_60_mkt（2026-12-23 七期 A/B）
    # 130 = 124 + 6 条「跨源对照可算缺口」（2026-12-22 五期 catalog_gaps_to_records.py --apply：
    #        Hanming-C/factor-catalog 有、我方没有、字段全在 22 列真值面板内的因子）
    # 124 = 97（119 − 22 条跟踪/观市占位改判到 tracking_leads 表）+ 27 条候选池非跟踪类研报
    # （2026-12-22 broker_pool_to_records.py --apply：is_diary=False 且不在字典的研报）
    # 97 = 119 条 − 22 条跟踪/观市类占位记录（2026-12-22 改判到 tracking_leads 表，
    # 见 factor-db/scripts/demote_tracking_records.py）；删掉的是没公式的跟踪类，不是真因子。
    fps = [r["_fingerprint"] for r in d]
    assert len(set(fps)) == len(fps), "字典内出现重复指纹"
    for r in d:
        assert r["_fingerprint"] == fingerprint(r["factor_name"], r["calc_expr"])
        want = "dictionary_only" if r["screening_status"] == "rejected" else "candidate"
        assert r["dict_tier"] == want, f"{r['factor_name']}: tier 与 status 不一致"
        # 2026-12-22 五期：新增「公开因子库」来源（factor-catalog 6 条可算缺口），
        # schema 的 source_type 枚举本来就含这三值，这里同步放开。
        assert r["source_type"] in {"高校论文", "券商研报", "公开因子库"}, r["source_type"]


def test_ingest_is_idempotent(tmp_dict: Path, tmp_path: Path):
    factors = tmp_path / "batch.json"
    factors.write_text(json.dumps([make_record("probe_factor", "probe = 1", "probe = 1")],
                                  ensure_ascii=False), encoding="utf-8")
    before = len(json.loads(tmp_dict.read_text(encoding="utf-8")))
    out1 = run_ingest(tmp_dict, factors)
    out2 = run_ingest(tmp_dict, factors)
    after = len(json.loads(tmp_dict.read_text(encoding="utf-8")))
    assert after == before + 1, out1
    assert "新增 0" in out2 and "重复跳过 1" in out2, out2


def test_dedup_by_expression_not_by_raw_formula(tmp_dict: Path, tmp_path: Path):
    """同一分子式换个写法再来一遍，应当算重复，而不是收成第二条。"""
    d = json.loads(tmp_dict.read_text(encoding="utf-8"))
    src = d[0]
    expr = src["calc_expr"]
    variant = make_record(src["factor_name"], expr, raw_formula="（来源二：写法不同）" + str(expr)[:20])
    factors = tmp_path / "dup.json"
    factors.write_text(json.dumps([variant], ensure_ascii=False), encoding="utf-8")
    out = run_ingest(tmp_dict, factors)
    assert "新增 0" in out, f"同一 calc_expr 被当成新因子入库了: {out}"


def test_rejected_needs_flag(tmp_dict: Path, tmp_path: Path):
    rec = make_record("probe_rejected", "probe = 2", "probe = 2", status="rejected")
    factors = tmp_path / "rej.json"
    factors.write_text(json.dumps([rec], ensure_ascii=False), encoding="utf-8")

    before = len(json.loads(tmp_dict.read_text(encoding="utf-8")))
    out = run_ingest(tmp_dict, factors)
    assert "新增 0" in out and "状态不符跳过 1" in out, out
    assert len(json.loads(tmp_dict.read_text(encoding="utf-8"))) == before

    out2 = run_ingest(tmp_dict, factors, "--include-rejected")
    assert "新增 1" in out2, out2
    d = json.loads(tmp_dict.read_text(encoding="utf-8"))
    added = [r for r in d if r["factor_name"] == "probe_rejected"]
    assert len(added) == 1 and added[0]["dict_tier"] == "dictionary_only"


def test_dry_run_does_not_write(tmp_dict: Path, tmp_path: Path):
    before = tmp_dict.read_bytes()
    factors = tmp_path / "dry.json"
    factors.write_text(json.dumps([make_record("probe_dry", "probe = 3", "probe = 3")],
                                  ensure_ascii=False), encoding="utf-8")
    out = run_ingest(tmp_dict, factors, "--dry-run")
    assert "新增 1" in out
    assert tmp_dict.read_bytes() == before, "--dry-run 改写了字典文件"
