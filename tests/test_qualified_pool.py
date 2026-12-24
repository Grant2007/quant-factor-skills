# -*- coding: utf-8 -*-
"""合格因子池 + 八门实测看板的护栏测试（用户 2026-12-24 要求）。

背景：看板此前只展示「因子字典」全量（135 条），既没有展示我们自己重算的
八门实测数据，也没有单独列出「八门全过、可作策略基础」的合格因子池。
2026-12-24 二十期补上：dashboard payload 增 `gate`（逐因子实测）、`gates`（实测汇总）、
`pool`（合格因子池），并单独导出 exports/qualified_pool.json。

这 4 条测试锁住：
  1) 八门全过的因子（gate_validation.status == validated）与合格池条目完全一致，
     不多不少（池子不能掺未全过的因子，也不能漏掉全过的）；
  2) 合格池每条的实测指标与 factor_dict.json 里的 gate_validation 逐字段同值
     （池子只是搬运，不重算不改口径）；
  3) 字典里「能进面板但还没跑八门」的因子，必须出现在 gates.pending_names 里；
  4) exports/qualified_pool.json 与 payload["pool"] 一致（单独落盘那份没走样）。
"""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

QFS = Path(__file__).resolve().parents[1]
FD = QFS / "factor-db"
DICT = QFS / "factor_dict.json"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def dd():
    return _load("dashboard_data_under_test", FD / "qfdb" / "dashboard_data.py")


@pytest.fixture(scope="module")
def records():
    return json.loads(DICT.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def payload(dd, records, tmp_path_factory):
    out = tmp_path_factory.mktemp("dash") / "factors.json"
    return dd.build_payload(records, {"n_review_open": 0}, out, [])


def _gate_status(r):
    gv = r.get("gate_validation")
    return gv.get("status") if isinstance(gv, dict) else None


def test_pool_equals_validated_set(payload, records):
    """入池 = 八门全过，不多不少。"""
    validated = {r["factor_name"] for r in records if _gate_status(r) == "validated"}
    pool = {e["name"] for e in payload["pool"]["entries"]}
    assert pool == validated, (pool - validated, validated - pool)
    assert payload["pool"]["n"] == len(validated)


def test_pool_metrics_carry_over_verbatim(payload, records):
    """池子里的数字就是字典里的实测值，不许再加工。"""
    by_name = {r["factor_name"]: r for r in records}
    for e in payload["pool"]["entries"]:
        gv = by_name[e["name"]]["gate_validation"]
        for key in ("rank_ic_mean", "rank_ic_t", "net_annualized",
                    "style_r2", "retention", "coverage"):
            assert e[key] == gv.get(key), (e["name"], key, e[key], gv.get(key))
        assert e["direction_used"] == gv.get("direction_used")
        assert len(e["failed_gates"]) == 0


def test_pending_names_cover_in_panel_ungated(payload, records):
    """能进面板却没跑八门的，必须点名列出，不能悄悄消失。"""
    want = {r["factor_name"] for r in records
            if r.get("std_in_panel") is True and _gate_status(r) is None}
    assert set(payload["gates"]["pending_names"]) == want
    assert payload["gates"]["n_pending"] == len(want)


def test_qualified_pool_export_matches_payload(payload):
    """单独落盘的 qualified_pool.json 与 payload 里那份一致。

    注意：生产路径（scripts/export_all.py）会先把 factors/LINEAGE.json 的冻结信息
    投影进记录，再 build_payload；本测试的 payload 是直接从 factor_dict.json 建的，
    所以两边只差 frozen_* 四个字段（下面对账时排除，并另行核对冻结值来自 LINEAGE）。
    """
    p = FD / "exports" / "qualified_pool.json"
    assert p.is_file(), "exports/qualified_pool.json 缺失（export_all 没跑？）"
    exported = json.loads(p.read_text(encoding="utf-8"))

    frozen_keys = ("frozen_version", "frozen_at", "record_sha256", "frozen_file")
    strip = lambda d: {k: v for k, v in d.items() if k not in frozen_keys}
    strip_pool = lambda p: {**{k: v for k, v in p.items() if k not in ("entries", "near_pass")},
                            "entries": [strip(e) for e in p.get("entries", [])],
                            "near_pass": [strip(e) for e in p.get("near_pass", [])]}
    assert strip_pool(exported) == strip_pool(payload["pool"])

    # 冻结信息必须真的来自 LINEAGE.json（不是编的）
    lin = json.loads((FD / "factors" / "LINEAGE.json").read_text(encoding="utf-8"))
    by_name = {e["factor_name"]: e for e in lin.get("entries", [])}
    for e in exported["entries"]:
        src = by_name[e["name"]]
        assert e["record_sha256"] == src["record_sha256"], e["name"]
        assert e["frozen_file"] == src["frozen_file"], e["name"]
