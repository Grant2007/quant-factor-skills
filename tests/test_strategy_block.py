# -*- coding: utf-8 -*-
"""第 ⑧ 环（策略回测）看板块的护栏测试。

背景：看板此前只到「因子」这一层（字典 135 → 八门 48 → 合格池 1 + 候补 7），
「合格池拼成策略到底赚不赚钱」一格都看不到。二十一期补上 `strategy` 块：
真源是 am-upstream 的 `runtime/l2/strategy_run/strategy_brief.json`，
qfs 只搬运、不重算。

这 4 条测试锁住：
  1) payload 里有 `strategy`，且 headline 是合成信号（不是某一条单因子）；
  2) 每条信号都有 full + oos 两段，且 observations > 0、口径字段齐全；
  3) 净值曲线存在、起点 nav 是 1.0、日期递增、长度 = 全样本净值天数；
  4) 真源文件缺失时返回 None（不能抛异常把整个看板搞挂）。
"""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

QFS = Path(__file__).resolve().parents[1]
FD = QFS / "factor-db"
BRIEF = Path(r"C:\QuantResearch\am-upstream\runtime\l2\strategy_run\strategy_brief.json")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def sd():
    return _load("strategy_data_under_test", FD / "qfdb" / "strategy_data.py")


def test_strategy_block_is_present_and_headline_is_composite(sd):
    block = sd.build_strategy_block()
    assert block is not None, "strategy_brief.json 缺失 —— 第 ⑧ 环还没跑？"
    assert block["headline_signal"].startswith("composite"), block["headline_signal"]
    assert block["headline_label"]
    assert block["top_n"] > 0 and block["stride"] > 0
    assert block["round_trip_total"] > 0


def test_every_signal_has_both_segments_and_full_metrics(sd):
    block = sd.build_strategy_block()
    assert len(block["signals"]) >= 3
    for sig in block["signals"]:
        for seg in ("full", "oos"):
            m = sig[seg]
            assert m["observations"] and m["observations"] > 0, (sig["name"], seg)
            assert m["start_date"] and m["end_date"], (sig["name"], seg)
            assert m["annualized_return"] is not None
            assert m["benchmark_annualized"] is not None
            assert m["max_drawdown"] is not None
        # 单因子必须带方向（取自验证器实跑值）
        if sig["kind"] == "single":
            assert sig["direction_used"] in ("positive", "negative"), sig["name"]
        else:
            assert sig["members"], sig["name"]


def test_nav_curve_starts_at_one_and_is_monotonic_dates(sd):
    block = sd.build_strategy_block()
    curve = block["nav_curve"]
    assert len(curve) > 500
    assert curve[0]["nav"] == pytest.approx(1.0, abs=1e-9)
    assert curve[-1]["benchmark"] > 0
    dates = [c["date"] for c in curve]
    assert dates == sorted(dates)
    assert len(set(dates)) == len(dates)


def test_missing_source_returns_none(sd, tmp_path):
    assert sd.build_strategy_block(tmp_path / "nope.json") is None
    broken = tmp_path / "broken.json"
    broken.write_text("{ not json", encoding="utf-8")
    assert sd.build_strategy_block(broken) is None


def test_weighted_composites_carry_weights_and_dedupe_record(sd):
    """v2「先挑再合」三个信号必须在，且权重归一化、去重记录有名字。"""
    block = sd.build_strategy_block()
    by_name = {s["name"]: s for s in block["signals"]}
    for name in ("composite_icir", "composite_icir_dedup", "composite_icir_top3"):
        assert name in by_name, name
        sig = by_name[name]
        assert sig["weights"], name
        assert sum(sig["weights"].values()) == pytest.approx(1.0, abs=1e-4), name
        assert sig["weight_rule"], name
        # 有权的因子必须是 members 的子集（不能出现没参与合成的因子拿权重）
        assert set(sig["weights"]) <= set(sig["members"]), name
    dedup = by_name["composite_icir_dedup"]
    assert dedup["dropped_duplicates"], "去重那条必须留下「谁被谁顶掉」的记录"
    assert block["headline_signal"] == "composite_icir_dedup"
    # 基线等权不能有权重（它没按 IC 加权）—— 防止把「等权」误当成「加权」
    assert by_name["composite_pool"]["weights"] == {}


def test_payload_carries_the_block():
    dd = _load("dashboard_data_under_test_8", FD / "qfdb" / "dashboard_data.py")
    out = FD / "dashboard" / "factors.json"
    payload = json.loads(out.read_text(encoding="utf-8"))
    assert payload.get("strategy") is not None, "factors.json 里没有 strategy 块（export_all 没重跑？）"
    assert payload["strategy"]["nav_curve"], "净值曲线为空"
    # 导出文件与真源同源：headline 必须一致
    brief = json.loads(BRIEF.read_text(encoding="utf-8"))
    assert payload["strategy"]["headline_signal"] == brief["headline_signal"]
    assert payload["strategy"]["top_n"] == brief["top_n"]
    assert len(payload["strategy"]["nav_curve"]) == len(brief["nav_curve"])
    assert dd is not None
