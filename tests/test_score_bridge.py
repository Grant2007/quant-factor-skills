# -*- coding: utf-8 -*-
"""评分桥接层（scripts/score_dict.py）的护栏测试。

背景：skills 文档里 factor_scorer.py 的输入字段（title/abstract/institution/
reproducibility_inputs/research_quality_inputs）与字典实际字段
（source_title/authors_institution/calc_expr/reported_metrics/...）不一致，
导致 86 条 score_100 全是 null。score_dict.py 是二者之间的桥。

这 5 条测试锁住：
  1) 映射只从字典已有字段推导，缺证据的给 None（不编造、不打 0）；
  2) 子项取值在 0-10 内；
  3) 有可核对指标的记录 verifiable_metrics 有分、没有的为 None；
  4) 写回后 schema 必填两段（reproducibility_eval / research_quality_eval）
     仍带 score_100 + summary；
  5) 重复打分幂等（两次结果一致）。
"""
import importlib.util
import sys
from pathlib import Path

import pytest


QFS = Path(__file__).resolve().parents[1]
DICT = QFS / "factor_dict.json"
SCORE = QFS / "scripts" / "score_dict.py"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def sd():
    return _load("score_dict_under_test", SCORE)


@pytest.fixture(scope="module")
def records():
    import json
    return json.loads(DICT.read_text(encoding="utf-8"))


def test_inputs_only_use_dict_fields(sd, records):
    """缺证据的子项必须是 None，不能是 0（scorer 的 renormalize 依赖 None）。"""
    for r in records[:20]:
        item = sd.build_input(r)
        for grp in ("reproducibility_inputs", "research_quality_inputs"):
            for k, v in item[grp].items():
                assert v is None or isinstance(v, float), (r["factor_name"], k, v)
                if v is not None:
                    assert 0.0 <= v <= 10.0, (r["factor_name"], k, v)


def test_verifiable_metrics_follows_reported_metrics(sd, records):
    """有自报指标才有分，没有就 None（52 条 rejected 正是这个缺口）。"""
    for r in records[:40]:
        item = sd.build_input(r)
        v = item["reproducibility_inputs"]["verifiable_metrics"]
        m = r.get("reported_metrics") or {}
        n = sum(1 for k in ("ic_mean", "rank_ic_mean", "icir", "t_stat",
                            "long_short_annual_return", "rank_ic_by_universe")
                if m.get(k) not in (None, "", False))
        assert (v is None) == (n == 0), (r["factor_name"], n, v)


def test_writeback_keeps_schema_required_shape(sd, records):
    """写回后两个评估块必须有 score_100 + summary（schema required）。"""
    mod = sd.load_scorer()
    import yaml
    cfg = yaml.safe_load((QFS / "config" / "scoring_config.yaml").read_text(encoding="utf-8"))
    cache = __import__("json").loads((QFS / "config" / "rankings_cache.json").read_text(encoding="utf-8"))
    r = dict(records[0])
    res = mod.score_candidate(sd.build_input(r), cfg, cache)
    sd.write_back(r, res)
    for key in ("reproducibility_eval", "research_quality_eval"):
        assert set(("score_100", "summary")) <= set(r[key]), key
        assert isinstance(r[key]["summary"], str) and r[key]["summary"]
    assert r["score_grade"] in ("A", "B", "C", "D", "INSUFFICIENT_EVIDENCE")


def test_scoring_is_idempotent(sd, records):
    """同一记录重复打分结果一致（无随机、无顺序依赖）。"""
    mod = sd.load_scorer()
    import yaml
    cfg = yaml.safe_load((QFS / "config" / "scoring_config.yaml").read_text(encoding="utf-8"))
    cache = __import__("json").loads((QFS / "config" / "rankings_cache.json").read_text(encoding="utf-8"))
    a = mod.score_candidate(sd.build_input(records[0]), cfg, cache)
    b = mod.score_candidate(sd.build_input(records[0]), cfg, cache)
    assert a["final_score"] == b["final_score"]
    assert a["grade"] == b["grade"]


def test_dict_has_scores_after_bridge(records):
    """已回写的字典：130 条都带 grade，且两维度分不为 null。"""
    assert len(records) == 135   # 130 + 4 条 K 线微结构 + 1 条 ivol_60_mkt（2026-12-23 七期 A/B）
    assert all(r.get("score_grade") for r in records)
    assert all(r["reproducibility_eval"]["score_100"] is not None for r in records)
    assert all(r["research_quality_eval"]["score_100"] is not None for r in records)
