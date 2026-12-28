# -*- coding: utf-8 -*-
"""apply_gate_results.py — 把八门实测结果回写进 factor_dict.json。

真源：am-upstream 的 `runtime/l2/batch_run_13/batch_summary.csv`
（由 `scripts/build_gate_inputs_from_panel.py` + `run_batch` 产出）。

规则（确定性，只按字段值，不做语义判断）：
  * 每个在 batch_summary 里出现的因子，都写 `gate_validation`（状态/失败门/指标/来源）。
  * `status == validated` 且 `screening_status == needs_human_review`
    → 按复核标准升级路径（1+2+4 过）改为 `qualified_candidate`，
       `validator_report.recommended_status` 同步，理由清空。

幂等：内容不变则不写盘（比较序列化结果）；写盘 indent=1 + LF + 末尾换行。
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QFS = ROOT.parent
DICT = QFS / "factor_dict.json"
DEFAULT_BATCH = Path(r"C:\QuantResearch\am-upstream\runtime\l2\batch_run_13\batch_summary.csv")

# 2026-12-25 廿四期：正式口径切到 20 日（primary_horizon=20 / rebalance_stride=20）。
# 结果目录与配置名成对出现：48 条主批走 validation_gates_h20.yaml（train_start 2020-01-02），
# 6 条 Alpha101/24 月动量走 validation_gates_h20_wq.yaml（train_start 2020-01-06，否则窗口不够）。
# 10 日口径的目录/批次保留，可追溯、可切回（见 docs/HOLDING_PERIOD_20D_TRIAL.md）。
# 2026-12-28 廿八期: 加 h20_gtja（GTJA191 alpha5/10/12/16，train_start 挪到 2020-01-07）。
# 注意 test_gate_batch_selection 里硬编码的 55 → 已同步改为 59。
OFFICIAL_CONFIGS = ("validation_gates_h20.yaml", "validation_gates_h20_wq.yaml",
                    "validation_gates_h20_rpv.yaml", "validation_gates_h20_utd.yaml",
                    "validation_gates_h20_gtja.yaml", "validation_gates_h20_a101.yaml",
                    "validation_gates_h20_libs.yaml", "validation_gates_h20_libs2.yaml",
                    "validation_gates_h20_libs3.yaml", "validation_gates_h20_libs4.yaml")
RUNS = Path(r"C:\QuantResearch\am-upstream\data\factor_lab\validation_runs_h20")


def _training_direction(fid: str):
    """Direction the validator actually applied, plus the train-segment IC.

    deterministic_validation.py:830 does `direction = 1.0 if train_mean >= 0
    else -1.0`, i.e. the sign comes from the training segment and neither the
    dictionary `direction` nor SPECS.direction is the source of truth (they
    disagree on 7 factors; SPECS matches the applied sign on 16/32).  Record
    what was really used, otherwise a reader reads `direction: positive` and
    assumes the long/short legs were built that way.
    """
    p = RUNS / fid / "validation_result.json"
    if not p.is_file():
        return None, None
    tr = json.loads(p.read_text(encoding="utf-8")).get("training") or {}
    return tr.get("direction"), tr.get("primary_rank_ic_mean")


def _official_batches() -> list[Path]:
    """Official batches: newest one per official config (h20/h20_wq), oldest config first.

    2026-12-22 六期 A: 原来写死 batch_run_13 会让新批次的结果永远写不进字典。
    2026-12-25 廿三期: 口径试验批（*_trial / *_h20*）混进来之后不能按 mtime 取最新，
    否则试验标签会覆盖正式标签 → 只认 `OFFICIAL_CONFIGS` 里的配置。
    2026-12-25 廿四期: 正式口径切 20 日后，官方口径是**两批**（48 条主批 + 6 条需挪
    train_start 的新因子），必须合并写，不能只取其中一批。
    没有 manifest 的老批次按 `validation_gates.yaml` 认（历史批次不失效）。
    """
    root = DEFAULT_BATCH.parents[1]
    per_cfg: dict[str, Path] = {}
    for p in sorted(root.glob("batch_run*/batch_summary.csv"), key=lambda p: p.stat().st_mtime):
        manifest = p.parent / "batch_manifest.json"
        cfg = "validation_gates.yaml"
        if manifest.is_file():
            try:
                cfg = json.loads(manifest.read_text(encoding="utf-8")).get("configuration_file") or cfg
            except (ValueError, OSError):
                pass
        if cfg in OFFICIAL_CONFIGS:
            per_cfg[cfg] = p          # later mtime wins, per config
    return [per_cfg[c] for c in OFFICIAL_CONFIGS if c in per_cfg]


def _latest_batch() -> Path:
    """Newest official batch (kept for single-path callers / tests)."""
    batches = _official_batches()
    return max(batches, key=lambda p: p.stat().st_mtime) if batches else DEFAULT_BATCH

GATE_KEYS = {
    "status": "status",
    "failed_gates": "failed_gates",
    "rank_ic_mean": "rank_ic_mean_primary",
    "rank_ic_t": "rank_ic_t_stat_primary",
    "net_annualized": "net_annualized",
    "style_r2": "style_r2_mean",
    "retention": "retention",
    "coverage": "coverage_mean",
}


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", action="append", default=None,
                    help="explicit batch summary (repeatable); default = official batches")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    batches = [Path(b) for b in args.batch] if args.batch else _official_batches()
    if not batches:
        batches = [DEFAULT_BATCH]
    for b in batches:
        if not b.is_file():
            print("no batch summary:", b)
            return 1
    rows: dict[str, dict] = {}
    source_names: list[str] = []
    for b in batches:
        rows.update({r["factor_id"]: r for r in csv.DictReader(b.open(encoding="utf-8-sig"))})
        source_names.append(b.parent.name)
    source_label = " + ".join(source_names)

    recs = json.loads(DICT.read_text(encoding="utf-8"))
    before = json.dumps(recs, ensure_ascii=False, sort_keys=True)

    hit = upgraded = downgraded = 0
    for rec in recs:
        row = rows.get(rec["factor_name"])
        if not row:
            continue
        hit += 1
        failed = [g for g in (row.get("failed_gates") or "").split(";") if g]
        gate = {
            "source": f"am-upstream {source_label}/batch_summary.csv (8 gates, primary_horizon=20)",
            "status": row["status"],
            "failed_gates": failed,
        }
        # 2026-12-24 八期: record the sign the validator really applied
        # (training-segment IC sign), not the dictionary's declared direction.
        used, train_ic = _training_direction(rec["factor_name"])
        if used is not None:
            gate["direction_used"] = "positive" if used > 0 else "negative"
            gate["train_rank_ic"] = round(float(train_ic), 6)
            declared = (rec.get("direction") or "").strip().lower()
            if declared and declared != gate["direction_used"]:
                gate["direction_declared"] = declared
        for k, col in GATE_KEYS.items():
            if k in ("status", "failed_gates"):
                continue
            v = _num(row.get(col))
            if v is not None:
                gate[k] = round(v, 6)
        rec["gate_validation"] = gate

        if row["status"] == "validated" and rec.get("screening_status") == "needs_human_review":
            rec["screening_status"] = "qualified_candidate"
            rec["needs_human_review_reasons"] = []
            rep = rec.get("validator_report")
            if isinstance(rep, dict):
                rep["recommended_status"] = "qualified_candidate"
                rep["gate_evidence"] = gate["source"]
            upgraded += 1

        # 2026-12-22 六期 A: the mirror case — a factor already marked
        # qualified_candidate ("no human review needed") whose 8 gates now say
        # rejected must be downgraded, otherwise the dict contradicts the
        # validator (the single source of truth).  Only gate-rejected + QC.
        if row["status"] == "rejected" and rec.get("screening_status") == "qualified_candidate":
            rec["screening_status"] = "needs_human_review"
            rec["needs_human_review_reasons"] = [
                "本地八门实测未通过（失败门：" + "、".join(failed) + "），需按验证结果降级复核"
            ]
            rep = rec.get("validator_report")
            if isinstance(rep, dict):
                rep["recommended_status"] = "needs_human_review"
                rep["gate_evidence"] = gate["source"]
            downgraded += 1

    print(f"matched={hit} upgraded={upgraded} downgraded={downgraded}")
    after = json.dumps(recs, ensure_ascii=False, sort_keys=True)
    if after == before:
        print("no change (idempotent)")
        return 0
    if args.apply:
        with DICT.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(recs, ensure_ascii=False, indent=1) + "\n")
        print("wrote", DICT)
    else:
        print("dry-run only (use --apply)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
