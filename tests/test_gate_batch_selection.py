# -*- coding: utf-8 -*-
"""廿三期护栏：`apply_gate_results.py` 默认只认「正式口径」批次的批汇总。

背景（2026-12-25）：为了验证「持有期从 10 天拉到 20 天能不能救回被成本门挡掉的因子」，
又跑了两批口径试验（`validation_gates_h20.yaml`、`validation_gates_h20_wq.yaml`）。
它们只改 `primary_horizon` / `rebalance_stride`（以及新因子的 `train_start`），门槛不动。

但 `apply_gate_results.py` 原来按文件 mtime 取「最新 batch_run*」，于是试验批
（batch_run_31/32）成了最新 —— 下次一跑就会把 20 日口径的标签写进正式字典，
覆盖掉 10 日的正式结果。

这 2 条测试锁住：
  1) 默认选出来的批次，`batch_manifest.json` 里的 `configuration_file` 必须是
     `validation_gates.yaml`（正式口径），不是任何 `*_trial.yaml` / `*_h20*.yaml`；
  2) 选出来的批次必须真的存在 `batch_summary.csv`，且能读到因子行（不是空壳）。
"""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

QFS = Path(__file__).resolve().parents[1]
FD = QFS / "factor-db"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def agr():
    return _load("apply_gate_results_under_test",
                 FD / "scripts" / "apply_gate_results.py")


def test_default_batch_is_official_config(agr):
    batch = agr._latest_batch()
    manifest = Path(batch).parent / "batch_manifest.json"
    assert manifest.is_file(), f"选了没有 manifest 的批次: {batch}"
    cfg = json.loads(manifest.read_text(encoding="utf-8")).get("configuration_file")
    assert cfg == "validation_gates.yaml", (
        f"默认批次 {Path(batch).parent.name} 用的是 {cfg}，不是正式口径；"
        "试验批会把 20 日标签覆盖进字典"
    )


def test_default_batch_has_rows(agr):
    batch = Path(agr._latest_batch())
    assert batch.is_file(), f"批汇总缺失: {batch}"
    import csv
    with batch.open(encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    assert rows, "批汇总是空的具体因子行"
    assert all(r.get("factor_id") for r in rows)
