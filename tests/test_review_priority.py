# -*- coding: utf-8 -*-
"""打分「降级为复核优先级」的护栏测试（用户 2026-12-21 拍板）。

背景：86 条实测 score_final 与「过了 validator」呈弱负相关（r=-0.311；
A 级 71 条仅 32% 过、B 级 14 条 79% 过）。分数衡量的是「论文写得多完整」，
不是「因子在 A 股能不能用」。故 validator 不再拿分数拒收，只输出
review_priority（P1..P4）当复核排序。

这 4 条测试锁住：
  1) 低分记录不会被分数单独判 rejected / reference_only；
  2) 分数只影响 review_priority，不影响 recommended_status；
  3) 字典 86 条都带 review_priority，且值域合法；
  4) 阈值缺失时不低于 C_reference 的记录也不会被拒。
"""
import importlib.util
import json
from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator

QFS = Path(__file__).resolve().parents[1]
VALIDATOR = QFS / "04_自动化提取校验与入库模块" / "factor_validator.py"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def fv():
    return _load("factor_validator_under_test", VALIDATOR)


@pytest.fixture(scope="module")
def schema():
    return json.loads((QFS / "config" / "factor_schema.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def thresholds():
    cfg = yaml.safe_load((QFS / "config" / "scoring_config.yaml").read_text(encoding="utf-8"))
    return cfg["grading_thresholds"]


@pytest.fixture(scope="module")
def records():
    return json.loads((QFS / "factor_dict.json").read_text(encoding="utf-8"))


def _low_score_record(records, composite=20.0):
    """拿一条本身能过校验的记录，把分压到 C_reference 以下。"""
    r = json.loads(json.dumps(records[0]))
    r["reproducibility_eval"]["score_100"] = composite
    r["research_quality_eval"]["score_100"] = composite
    return r


def test_low_score_is_not_rejected_by_score_alone(fv, schema, thresholds, records):
    """打 20 分（远低于 C_reference=45）也不得因此被判 rejected。"""
    r = _low_score_record(records)
    rep = fv.validate_factor(r, Draft202012Validator(schema), thresholds)
    assert rep["recommended_status"] != "rejected", rep
    assert rep["recommended_status"] in ("qualified_candidate", "needs_human_review")


def test_score_only_moves_review_priority(fv, schema, thresholds, records):
    """同一记录、只改分数：status 不变，priority 变化。"""
    hi = _low_score_record(records, 95.0)
    lo = _low_score_record(records, 20.0)
    v = Draft202012Validator(schema)
    a, b = fv.validate_factor(hi, v, thresholds), fv.validate_factor(lo, v, thresholds)
    assert a["recommended_status"] == b["recommended_status"]
    assert a["review_priority"] != b["review_priority"]
    assert a["review_priority"] == "P1" and b["review_priority"] == "P4"


def test_dict_records_all_have_review_priority(records):
    """130 条字典记录都带 review_priority，值域 P1..P4 或 None。"""
    assert len(records) == 135   # 130 + 4 条 K 线微结构 + 1 条 ivol_60_mkt（2026-12-23 七期 A/B）
    vals = {r.get("review_priority") for r in records}
    assert vals <= {"P1", "P2", "P3", "P4", None}, vals
    assert all(r.get("review_priority") for r in records), "有记录没有 priority"


def test_no_reference_only_status_left(fv, schema, thresholds, records):
    """降级后分数不再产生 reference_only（该状态原本只由分数触发）。"""
    v = Draft202012Validator(schema)
    statuses = {fv.validate_factor(r, v, thresholds)["recommended_status"] for r in records}
    assert "reference_only" not in statuses, statuses
