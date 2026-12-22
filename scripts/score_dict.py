#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 factor_dict.json 的记录喂给 03 模块的 factor_scorer.py（字段对的桥接层）。

背景（字段差异）：
  skills 文档写的是 `python3 scripts/factor_scorer.py --input candidates.json ...`，
  输入要求 `title / abstract / institution / reproducibility_inputs{4} /
  research_quality_inputs{4}`；而字典里存的是 `source_title /
  authors_institution / calc_expr / formula_versions / variables / required_data /
  reported_metrics / sample_period / frequency / evidence_level`——两套名字。
  故 scorer 此前从未跑过，86 条 score_100 全是 null。

本脚本只做「确定性映射」：从字典已有字段推导 8 个子项（0-10），
绝不编造；推不出来的子项留 None，由 scorer 的 renormalize_and_flag 处理。

映射规则（全部可复核）：
  reproducibility（权重 0.6）
    formula_clarity             多版本公式 7 / 含运算符 9 / 纯文字 6 / 空 None
    data_and_availability       全部「常规公开/本地库可得」9 / 有付费 6 / 空 None
    reusability_and_modularity  变量均有释义且单一定义 9 / 否则 6 / 无变量 None
    verifiable_metrics          自报指标 ≥2 个 9 / 1 个 7 / 0 个 None
  research_quality（权重 0.4）
    periodicity_and_stability   sample_period 含年份 8 / 否则 None
    capacity_and_tradability    有换手率 8 / 日频 7 / 周月 6 / 高频 4 / 否则 None
    bias_and_rigor_control      披露试验数且已校正 9 / 有样本外 8 / 否则 None
    institution_ecosystem       不在本层推导，交给 scorer 用 rankings_cache 自动匹配

用法：
  python3 scripts/score_dict.py --dict factor_dict.json            # 写回并打印分布
  python3 scripts/score_dict.py --dict factor_dict.json --dry-run  # 只看分布
"""
import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

QFS_ROOT = Path(__file__).resolve().parents[1]
SCORER_DIR = QFS_ROOT / "03_评分体系与标准规范模块"
CONFIG = QFS_ROOT / "config" / "scoring_config.yaml"
CACHE = QFS_ROOT / "config" / "rankings_cache.json"

METRIC_KEYS = ("ic_mean", "rank_ic_mean", "icir", "t_stat",
               "long_short_annual_return", "rank_ic_by_universe")
OPS = re.compile(r"[=+\-*/()]|mean|std|rank|corr", re.I)
YEAR = re.compile(r"(19|20)\d{2}")


def _num_metrics(m: Dict[str, Any]) -> int:
    return sum(1 for k in METRIC_KEYS if m.get(k) not in (None, "", False))


def _score_formula_clarity(r: Dict[str, Any]) -> Optional[float]:
    expr = (r.get("calc_expr") or "").strip()
    if not expr:
        return None
    fvs = r.get("formula_versions") or []
    if len(fvs) > 1:
        return 7.0
    if not OPS.search(expr):
        return 5.0          # 纯文字描述，不可计算
    return 9.0 if expr.isascii() else 7.0   # 中文/符号公式需映射层，差一档


def _score_data_availability(r: Dict[str, Any]) -> Optional[float]:
    rows = r.get("required_data") or []
    if not rows:
        return None
    av = [str(x.get("availability") or "") for x in rows]
    paid = any(("付费" in a) or ("终端" in a) or ("另类" in a) for a in av)
    return 6.0 if paid else 9.0


def _score_reusability(r: Dict[str, Any]) -> Optional[float]:
    vs = r.get("variables") or []
    if not vs:
        return None
    ok = all((v.get("symbol") and v.get("meaning")) for v in vs)
    single_def = bool((r.get("calc_expr") or "").strip())
    return 9.0 if (ok and single_def) else 6.0


def _score_verifiable_metrics(r: Dict[str, Any]) -> Optional[float]:
    n = _num_metrics(r.get("reported_metrics") or {})
    if n >= 2:
        return 9.0
    if n == 1:
        return 7.0
    return None


def _score_periodicity(r: Dict[str, Any]) -> Optional[float]:
    return 8.0 if YEAR.search(str(r.get("sample_period") or "")) else None


def _score_capacity(r: Dict[str, Any]) -> Optional[float]:
    m = r.get("reported_metrics") or {}
    if m.get("turnover"):
        return 8.0
    f = str(r.get("frequency") or "")
    if f.startswith("高频"):
        return 4.0
    if f == "日频":
        return 7.0
    if f in ("周频", "月频"):
        return 6.0
    return None


def _score_bias_control(r: Dict[str, Any]) -> Optional[float]:
    m = r.get("reported_metrics") or {}
    if m.get("num_trials_disclosed") and m.get("multiple_testing_corrected"):
        return 9.0
    if m.get("oos_verified"):
        return 8.0
    return None


def _institution(r: Dict[str, Any]) -> str:
    """字典里没有单独的机构字段：券商研报取作者串里空格前的券商名，论文留空。"""
    raw = str(r.get("authors_institution") or "")
    if r.get("source_type") == "券商研报":
        head = re.split(r"[\s,，;；]", raw.strip())[0] if raw.strip() else ""
        return head
    return ""


def build_input(r: Dict[str, Any]) -> Dict[str, Any]:
    """字典记录 -> factor_scorer 输入条目。"""
    return {
        "title": r.get("source_title") or r.get("factor_name"),
        "abstract": (r.get("abstract") or " ").strip() or " ".join(str(x) for x in [
            r.get("financial_logic") or "", r.get("definition") or "",
            r.get("calc_expr") or "",
        ]),
        "category": r.get("category"),
        "financial_logic": r.get("financial_logic"),
        "source_type": r.get("source_type"),
        "institution": _institution(r),
        "reproducibility_inputs": {
            "formula_clarity": _score_formula_clarity(r),
            "data_and_availability": _score_data_availability(r),
            "reusability_and_modularity": _score_reusability(r),
            "verifiable_metrics": _score_verifiable_metrics(r),
        },
        "research_quality_inputs": {
            "periodicity_and_stability": _score_periodicity(r),
            "capacity_and_tradability": _score_capacity(r),
            "bias_and_rigor_control": _score_bias_control(r),
            # institution_ecosystem 留空 -> scorer 用 rankings_cache 自动匹配
        },
        # 域修正项：字典可判定的事实，不猜
        "is_a_share_empirical": r.get("market") == "A股",
        "is_mid_low_frequency": not str(r.get("frequency") or "").startswith("高频"),
        "is_high_frequency": str(r.get("frequency") or "").startswith("高频"),
        "has_lookahead_risk": False,
    }


def load_scorer():
    """按路径导入 03 模块的 factor_scorer（目录名含中文，用 importlib 显式加载）。"""
    import importlib.util
    import sys
    import yaml  # noqa: F401  (scorer 需要)
    path = SCORER_DIR / "factor_scorer.py"
    spec = importlib.util.spec_from_file_location("factor_scorer_canon", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["factor_scorer_canon"] = mod
    spec.loader.exec_module(mod)
    return mod


def score_record(mod, item: Dict[str, Any], config: Dict[str, Any], cache: Dict[str, Any]) -> Dict[str, Any]:
    return mod.score_candidate(item, config, cache)


def write_back(r: Dict[str, Any], res: Dict[str, Any]) -> None:
    """把分数写回字典记录的两个评估块（schema 允许 score_100 为 number|null）。"""
    rep = res.get("reproducibility_score")
    rq = res.get("research_quality_score")
    r.setdefault("reproducibility_eval", {})
    r.setdefault("research_quality_eval", {})
    r["reproducibility_eval"]["score_100"] = rep
    r["reproducibility_eval"]["summary"] = (
        f"factor_scorer v2.3 打分：{rep}（缺失项：{res.get('missing_fields', {}).get('reproducibility') or '无'}）"
        if rep is not None else
        "factor_scorer v2.3：可复现性子项全部缺证据（不留 0 分）"
    )
    r["research_quality_eval"]["score_100"] = rq
    r["research_quality_eval"]["summary"] = (
        f"factor_scorer v2.3 打分：{rq}（缺失项：{res.get('missing_fields', {}).get('research_quality') or '无'}）"
        if rq is not None else
        "factor_scorer v2.3：研究质量子项全部缺证据（不留 0 分）"
    )
    r["score_grade"] = res.get("grade")
    r["score_final"] = res.get("final_score")
    r["score_evidence_completeness"] = res.get("evidence_completeness")


def backfill_review_priority(records: List[Dict[str, Any]]) -> int:
    """打分后重跑 validator，只把 review_priority 回填进记录。

    为什么要重跑：`broker_pool_to_records.py` 等入库路径是「先 validator 后打分」，
    跑 validator 时 `score_100` 还是 None -> review_priority 算不出来。
    分打完之后，同一条记录的 review_priority 才可确定。
    不在这里重新实现优先级规则：validator 是唯一真源，这里只回填。
    """
    import subprocess
    import sys as _sys
    import tempfile
    validator = QFS_ROOT / "04_自动化提取校验与入库模块" / "factor_validator.py"
    schema = QFS_ROOT / "config" / "factor_schema.json"
    if not validator.exists():
        return 0
    with tempfile.TemporaryDirectory(prefix="hermes-verify-") as td:
        tin, tout = Path(td) / "in.json", Path(td) / "out.json"
        tin.write_text(json.dumps(records, ensure_ascii=False, indent=1), encoding="utf-8")
        proc = subprocess.run([_sys.executable, str(validator), "--input", str(tin),
                               "--schema", str(schema), "--config", str(CONFIG),
                               "--output", str(tout)], capture_output=True, text=True)
        if proc.returncode != 0:
            print("[warn] validator 重跑失败，review_priority 未回填:", proc.stderr[-300:])
            return 0
        reports = json.loads(tout.read_text(encoding="utf-8"))
    by_name = {rep.get("factor_name"): rep for rep in reports}
    n = 0
    for r in records:
        rep = by_name.get(r.get("factor_name"))
        if rep and rep.get("review_priority") and r.get("review_priority") != rep["review_priority"]:
            r["review_priority"] = rep["review_priority"]
            n += 1
        # 2026-12-22：vocab 快照也要跟着真源走，否则 validator_report 里留的是打分前的旧值
        if rep and rep.get("review_priority"):
            vr = r.get("validator_report")
            if isinstance(vr, dict) and vr.get("review_priority") != rep["review_priority"]:
                vr["review_priority"] = rep["review_priority"]
    return n


def sync_db(records: List[Dict[str, Any]]) -> None:
    """把打分后的记录写回 factor-db/data/candidates.db（看板读的是这个库）。

    复用 qfdb.store.Store.upsert（按 slug/fingerprint 匹配，内容变了才刷新），
    不自己写 SQL —— 保持「单一写入路径」。
    """
    import sys as _sys
    db_dir = QFS_ROOT / "factor-db"
    if str(db_dir) not in _sys.path:
        _sys.path.insert(0, str(db_dir))
    from qfdb.store import Store  # noqa: E402

    store = Store(db_dir / "data" / "candidates.db")
    n = {"inserted": 0, "duplicate": 0, "variant": 0}
    for r in records:
        status = store.upsert(r)          # 只调一次：upsert 有写副作用
        n[status] = n.get(status, 0) + 1
    print("sync_db ->", n)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dict", default=str(QFS_ROOT / "factor_dict.json"))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--sync-db", action="store_true",
                    help="把打分后的记录同步回 factor-db/data/candidates.db（看板读的是这个库）")
    args = ap.parse_args()

    import collections
    import yaml

    mod = load_scorer()
    config = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    cache = json.loads(CACHE.read_text(encoding="utf-8"))
    dict_path = Path(args.dict)
    records: List[Dict[str, Any]] = json.loads(dict_path.read_text(encoding="utf-8"))

    grades = collections.Counter()
    finals: List[float] = []
    comps: List[float] = []
    for r in records:
        res = score_record(mod, build_input(r), config, cache)
        grades[res.get("grade")] += 1
        if res.get("final_score") is not None:
            finals.append(res["final_score"])
        comps.append(res.get("evidence_completeness") or 0.0)
        if not args.dry_run:
            write_back(r, res)

    if not args.dry_run:
        n_pri = backfill_review_priority(records)
        print("review_priority backfilled:", n_pri)
        # 与仓库既有格式一致：indent=1 + LF + 末尾换行（否则 diff 全是格式噪音）
        with dict_path.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(records, ensure_ascii=False, indent=1) + "\n")
        if args.sync_db:
            sync_db(records)
    print("graded", len(records), "| grades:", dict(grades))
    if finals:
        print("final_score min/median/max: %.2f / %.2f / %.2f" % (
            min(finals), sorted(finals)[len(finals) // 2], max(finals)))
    print("evidence_completeness min: %.3f" % (min(comps) if comps else 0))
    print("dry_run" if args.dry_run else f"written -> {dict_path}")


if __name__ == "__main__":
    main()
