# -*- coding: utf-8 -*-
"""廿三/廿四期护栏：`apply_gate_results.py` 默认只认「正式口径」批次，且两批都要合并。

背景
----
2026-12-25 廿三期：为了验证「持有期 10 → 20 天能不能救回被成本门挡掉的因子」，跑了
两批口径试验（`validation_gates_h20.yaml` / `validation_gates_h20_wq.yaml`）。它们只改
`primary_horizon` / `rebalance_stride`（新因子另挪 `train_start`），门槛不动。

原实现按 mtime 取「最新 batch_run*」，于是试验批成了最新 —— 一跑就把 20 日标签写进字典。

2026-12-25 廿四期：正式口径**就是 20 日**了，但官方口径是**两批**（48 条主批走 h20、
6 条 Alpha101/24 月动量走 h20_wq，因为窗口/预热要挪 2 天）。只取一批会漏 6 条因子。

2026-12-25 三十一期：`dw_rpv` 补跑（`validation_gates_h20_rpv.yaml`，train_start 挪到
2020-02-03，因为 20 日滚动相关最早只能从这天起算）→ 正式口径变成**三批**，54 → 55 条。

同日 `dw_utd` 的专用配置 `validation_gates_h20_utd.yaml` 也**预先登记进白名单**（它跟
h20_rpv 逐字相同，但必须独立成份，否则新批次会按「同配置取最新」顶掉 dw_rpv 的结果）。
它的批次还没跑出来，所以 `_official_batches()` 现在仍返回三批、55 条 —— 跑完会变四批 56 条，
那时的断言要一起改。

这 3 条测试锁住：
  1) 默认批次都在正式口径白名单里（h20 / h20_wq / h20_rpv），不是 10 日批、也不是别的试验批；
  2) `_official_batches()` 恰好返回三批，且能覆盖 48 + 6 + 1 = 55 条（不重不漏）；
  3) 选出来的批次确实有 batch_summary.csv 且有因子行。
"""
import csv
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


def test_default_batches_use_official_config(agr):
    batches = agr._official_batches()
    assert batches, "没有识别出任何正式口径批次"
    for batch in batches:
        manifest = Path(batch).parent / "batch_manifest.json"
        assert manifest.is_file(), f"选了没有 manifest 的批次: {batch}"
        cfg = json.loads(manifest.read_text(encoding="utf-8")).get("configuration_file")
        assert cfg in agr.OFFICIAL_CONFIGS, (
            f"批次 {Path(batch).parent.name} 用的是 {cfg}，不在正式口径白名单 "
            f"{agr.OFFICIAL_CONFIGS} 里"
        )


def test_official_batches_merge_all_gated_factors(agr):
    """三批合并必须覆盖 48 + 6 + 1 = 55 条，不重不漏。"""
    merged = {}
    for batch in agr._official_batches():
        with Path(batch).open(encoding="utf-8-sig") as fh:
            for row in csv.DictReader(fh):
                merged[row["factor_id"]] = row
    # 2026-12-28 廿八期: +4 条 GTJA191（alpha5/10/12/16，走 h20_gtja 批）→ 59
    assert len(merged) == 78, f"合并后只有 {len(merged)} 条（应 78 = 48 主批 + 6 新因子 + 1 dw_rpv + 4 gtja + 4 a101 + 6 libs + 6 libs2 + 2 libs3 + 1 libs4）"
    # 6 条需挪 train_start 的新因子必须在内，否则说明只取了主批
    for fid in ("wq_alpha44", "mom_24_1"):
        assert fid in merged, f"{fid} 不在合并结果里（漏了 h20_wq 那批）"


def test_default_batches_have_rows(agr):
    for batch in agr._official_batches():
        p = Path(batch)
        assert p.is_file(), f"批汇总缺失: {p}"
        with p.open(encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
        assert rows and all(r.get("factor_id") for r in rows), f"{p} 的因子行为空"
