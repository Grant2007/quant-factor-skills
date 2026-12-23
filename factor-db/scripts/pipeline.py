#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pipeline.py — 一条命令跑完「发现 → 排序 → 下载 → 关键页 → 压缩 → 入库 → 看板」。

自动化等级（越往下越少人工/token）：
  1. arxiv_search.py            必跑：拉候选（脚本，0 token）
  2. auto_triage.py             必跑：摘要打分为"含因子清单"的概率，省掉人读 27 条摘要
  3. auto_harvest.py            选跑（--harvest）：下 PDF + 抽关键页 + 量因子密度
  4. extract_candidate_blocks.py 选跑（--blocks）：关键页压成"定义块"（-83% token）
  5. broker_pool_to_records.py   必跑（--apply）：候选池非跟踪类 → 标准记录 → 字典
  6. ingest_round1.py           必跑：validator → SQLite 去重 → round1_validated.json
  7. ingest_round2.py           必跑：券商研报种子记录（round2_broker_records）校验入库
  8. normalize_calc_expr.py     必跑：中文变量 → ASCII 字段名（--apply）
  9. score_dict.py              必跑：打分并回写字典 + --sync-db 同步看板库
 10. export_all.py              必跑：CSV / FactorLab / dashboard

只用已有脚本编排，不加新判断逻辑。每步失败即停并标出是哪步。

用法:
  python scripts/pipeline.py                  # 4/5/6（用已有 recorded 记录）
  python scripts/pipeline.py --discover       # 1+2+4+5+6
  python scripts/pipeline.py --harvest --top 8  # 1+2+3+4+5+6
  python scripts/pipeline.py --dry-run        # 只列要跑什么
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "scripts"

STEPS = {
    "discover": ("arxiv_search.py", []),
    "triage": ("auto_triage.py", []),
    "harvest": ("auto_harvest.py", ["--top", "8", "--skip-existing"]),
    "blocks": ("extract_candidate_blocks.py", []),
    "broker": ("broker_search.py", ["10"]),
    "broker_enrich": ("broker_enrich.py", []),
    "broker_tracking": ("broker_tracking.py", []),
    # 2026-12-22：候选池里 is_diary=False 的研报 → 标准记录 → 因子字典（--apply）
    "broker_pool": ("broker_pool_to_records.py", ["--apply"]),
    "ingest": ("ingest_round1.py", []),
    "ingest2": ("ingest_round2.py", []),
    # 2026-12-22：把「标准化」「打分回写」接进主流水线（原来只能手动跑）
    # 注意：normalize/score 住在 qfs/scripts/（上一级），不在 factor-db/scripts/
    "normalize": ("../../scripts/normalize_calc_expr.py", ["--apply"]),
    # 2026-12-22 五期：跨源对照里「外部有、我方没有、且字段全在 22 列面板内」的缺口因子
    # （factor-catalog 的 6 条）→ 标准记录 → 字典。幂等：按 factor_name 判重。
    "catalog_gaps": ("catalog_gaps_to_records.py", ["--apply"]),
    # 2026-12-22：文献命中类型（因子挖掘 / 复现 / 跟踪 / 观市 / 方法论…）。张老师反馈候选里混了
    # 宏观/行研/观点类，纯浪费 token；这一步把类别写进字典，下游只看 is_factor_research=true。
    # 必须排在 score --sync-db 之前：sqlite 是导出真源，标签要先进字典再进库。
    "hit_type": ("classify_hit_type.py", ["--apply", "--dict", "../factor_dict.json", "--report"]),
    # 2026-12-22 六期：八门实测结果回写（am batch_summary.csv -> gate_validation + 升级
    # needs_human_review -> qualified_candidate）。真源是验证器，必须排在 score --sync-db 之前。
    "gate_results": ("apply_gate_results.py", ["--apply"]),
    # 2026-12-23 七期 A：成本门诊断（只读八门结果 → data/raw/gate_cost_diagnosis.md）。
    # 结论：net = gross − 换手·成本，gross≤0 的降换手数学上救不了，14 条成本失败里 12 条 gross≤0。
    # 只写报告、不改库，放在 gate_results 之后（依赖八门结果）即可。
    "cost_diag": ("gate_cost_diagnosis.py", []),
    # 2026-12-23 七期 A 复核：分位收益剖面（只读 panel + factor_values → data/raw/
    # gate_quantile_profile.md）。回答「rank_ic>0 却 gross<0 是不是信号挤在中段」。
    "quantile_profile": ("gate_quantile_profile.py", []),
    # 2026-12-23 七期 A 收尾：构造实验（等权/市值加权/只做多头/去规模中性化）。
    # 实测：市值加权全线更差，只做多头能救 3/12 条 -> 空头腿是主要亏损来源。
    "construction_probe": ("gate_construction_probe.py", []),
    # 2026-12-24 十期：八门实测重复扫描（只读 batch_summary → data/raw/gate_duplicate_scan.md）。
    # 用指标向量逐位同值找「同一信号的不同写法」，实测 42 条里 3 组 6 条重复。
    # --apply：副本写 duplicate_of + screening_status=reference_only（留档不入策略池），幂等。
    # 必须排在 score --sync-db 之前：状态要先进字典再进库。
    "dup_scan": ("gate_duplicate_scan.py", ["--apply"]),
    "score": ("../../scripts/score_dict.py", ["--sync-db"]),
    # 2026-12-22 五期：review_queue 卫生（已 rejected 因子仍挂 open 的遗留行 + 理由已过时的行）
    # 只动 review_queue.resolved，不改字典；幂等（只对 resolved=0 操作）。放在 freeze/export
    # 之前，这样看板 stats.n_review_open 拿到的是清理后的数字。
    "review_clean": ("close_legacy_reviews.py", ["--apply"]),
    # 2026-12-22：⑥ 正式入库三件交付物（冻结版本 / 血缘 / 因子卡）。幂等：记录未变则沿用旧 frozen_at
    "freeze": ("freeze_factors.py", []),
    "export": ("export_all.py", []),
}


def run(name: str, extra: list[str] | None = None) -> int:
    script, args = STEPS[name]
    cmd = [sys.executable, str(S / script), *(extra if extra is not None else args)]
    print(f"\n=== [{name}] {' '.join(cmd[1:])}")
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True)
    tail = (p.stdout or "").strip().splitlines()[-8:]
    for line in tail:
        print("   " + line)
    if p.returncode != 0:
        print("   STDERR:", (p.stderr or "")[-600:])
        print(f"   FAILED exit={p.returncode}")
        return p.returncode
    print(f"   ok ({(time.time()-t0):.1f}s)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--discover", action="store_true", help="重新跑 arXiv 检索")
    ap.add_argument("--harvest", action="store_true", help="下 PDF + 抽关键页（慢）")
    ap.add_argument("--broker", action="store_true", help="跑券商研报（慧博金融工程）检索 + 长摘要")
    ap.add_argument("--top", type=int, default=8)
    ap.add_argument("--blocks", action="store_true", help="重抽定义块")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    plan = []
    if args.discover:
        plan += ["discover", "triage"]
    if args.harvest:
        plan += ["harvest"]
    if args.blocks or args.harvest or args.discover:
        plan += ["blocks"]
    if args.broker:
        plan += ["broker", "broker_enrich"]
    plan += ["broker_tracking", "broker_pool", "ingest", "ingest2", "normalize",
             "catalog_gaps", "hit_type", "gate_results", "cost_diag", "quantile_profile",
             "construction_probe", "dup_scan",
             "score", "review_clean", "freeze", "export"]

    print("plan:", " -> ".join(plan))
    if args.dry_run:
        return 0

    for step in plan:
        extra = None
        if step == "harvest":
            extra = ["--top", str(args.top), "--skip-existing"]
        rc = run(step, extra)
        if rc:
            return rc
    print("\nPIPELINE OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
