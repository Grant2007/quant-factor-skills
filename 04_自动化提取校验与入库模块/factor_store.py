#!/usr/bin/env python3
"""
SQLite 本地候选因子库、双重去重与经验记忆引擎 (v2.5)
新增优化：
1. --export-factorlab <path.json>：直接导出仅含 A股/跨市场中低频合格因子的 FactorLab 标准输入包；
2. --check-existing <keyword>：在AI精读前快速查询某因子名或公式片段是否已入库或已记录在经验记忆中。
"""
import argparse
import csv
import json
import re
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple


DDL = """
CREATE TABLE IF NOT EXISTS papers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    norm_title TEXT NOT NULL,
    doi TEXT,
    sha256 TEXT,
    source_type TEXT,
    institution TEXT,
    source_url TEXT,
    reproducibility_score REAL,
    research_quality_score REAL,
    final_score REAL,
    grade TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_papers_sha256 ON papers(sha256) WHERE sha256 IS NOT NULL;
CREATE UNIQUE INDEX IF NOT EXISTS idx_papers_doi ON papers(doi) WHERE doi IS NOT NULL;

CREATE TABLE IF NOT EXISTS candidate_factors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    factor_name TEXT NOT NULL,
    norm_name TEXT NOT NULL,
    category TEXT NOT NULL,
    hypothesis_tag TEXT,
    source_type TEXT,
    source_title TEXT NOT NULL,
    source_url TEXT NOT NULL,
    market TEXT NOT NULL,
    frequency TEXT NOT NULL,
    raw_formula TEXT NOT NULL,
    normalized_formula TEXT NOT NULL,
    variable_tokens TEXT NOT NULL,
    screening_status TEXT NOT NULL,
    payload_json TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS exploration_memory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    factor_name TEXT NOT NULL,
    hypothesis_tag TEXT,
    source_url TEXT,
    outcome_type TEXT NOT NULL,
    reason TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
"""


def norm_text(s: str) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", s.lower())


def extract_var_tokens(record: Dict[str, Any]) -> Set[str]:
    tokens: Set[str] = set()
    for v in record.get("variables", []):
        sym = norm_text(v.get("symbol", ""))
        if sym:
            tokens.add(sym)
    for fv in record.get("formula_versions", []):
        for tok in re.findall(r"[A-Za-z_][A-Za-z0-9_]*", fv.get("normalized_formula", "")):
            tokens.add(tok.lower())
    return tokens


def jaccard(a: Set[str], b: Set[str]) -> float:
    if not a and not b:
        return 0.0
    return len(a & b) / len(a | b)


def check_factor_duplication(conn: sqlite3.Connection, record: Dict[str, Any]) -> Tuple[str, List[Dict[str, Any]]]:
    n_name = norm_text(record["factor_name"])
    primary_fv = record["formula_versions"][0]
    n_formula = norm_text(primary_fv["normalized_formula"])
    v_tokens = extract_var_tokens(record)

    rows = conn.execute(
        "SELECT id, factor_name, norm_name, category, normalized_formula, variable_tokens, source_title "
        "FROM candidate_factors"
    ).fetchall()

    matches: List[Dict[str, Any]] = []
    for row in rows:
        _, ex_name, ex_norm_name, ex_cat, ex_norm_formula, ex_vtokens_json, ex_source = row
        ex_tokens = set(json.loads(ex_vtokens_json))
        sim = jaccard(v_tokens, ex_tokens)

        if ex_norm_formula == n_formula and ex_norm_name == n_name:
            return "EXACT_DUPLICATE", [{
                "existing_name": ex_name,
                "existing_source": ex_source,
                "similarity": 1.0,
                "reason": "名称与标准化公式完全一致",
            }]

        if (ex_norm_name == n_name and ex_norm_formula != n_formula) or (
            ex_cat == record["category"] and sim >= 0.65
        ):
            matches.append({
                "existing_name": ex_name,
                "existing_source": ex_source,
                "variable_jaccard": round(sim, 3),
                "reason": "同名不同公式或同类别核心变量高度重合（疑似变体，需人工确认）",
            })

    if matches:
        return "LIKELY_VARIANT", matches
    return "NEW_FACTOR", []


def upsert_factors(db_path: Path, factors: List[Dict[str, Any]]) -> Dict[str, Any]:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.executescript(DDL)

    summary = {"inserted": [], "duplicates_skipped": [], "variants_flagged": [], "memory_logged": []}
    for rec in factors:
        if rec.get("screening_status") == "rejected":
            reason = "; ".join(rec.get("open_issues", [])) or "未通过硬门槛校验"
            conn.execute(
                "INSERT INTO exploration_memory (factor_name, hypothesis_tag, source_url, outcome_type, reason) VALUES (?, ?, ?, ?, ?)",
                (rec["factor_name"], rec.get("hypothesis_tag", ""), rec.get("source_url", ""), "rejected", reason),
            )
            summary["memory_logged"].append({"factor_name": rec["factor_name"], "reason": reason})
            continue

        dup_status, details = check_factor_duplication(conn, rec)
        if dup_status == "EXACT_DUPLICATE":
            summary["duplicates_skipped"].append({"factor_name": rec["factor_name"], "details": details})
            continue

        status_to_save = rec["screening_status"]
        if dup_status == "LIKELY_VARIANT":
            status_to_save = "needs_human_review"
            rec.setdefault("needs_human_review_reasons", []).append(
                f"疑似与既有因子重复/变体: {details[0]['existing_name']}"
            )
            rec["screening_status"] = status_to_save
            summary["variants_flagged"].append({"factor_name": rec["factor_name"], "matches": details})

        fv0 = rec["formula_versions"][0]
        v_tokens = sorted(extract_var_tokens(rec))
        conn.execute(
            """
            INSERT INTO candidate_factors (
                factor_name, norm_name, category, hypothesis_tag, source_type, source_title,
                source_url, market, frequency, raw_formula, normalized_formula,
                variable_tokens, screening_status, payload_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                rec["factor_name"],
                norm_text(rec["factor_name"]),
                rec["category"],
                rec.get("hypothesis_tag", ""),
                rec.get("source_type", "未标注"),
                rec["source_title"],
                rec["source_url"],
                rec["market"],
                rec["frequency"],
                fv0["raw_formula"],
                norm_text(fv0["normalized_formula"]),
                json.dumps(v_tokens, ensure_ascii=False),
                status_to_save,
                json.dumps(rec, ensure_ascii=False),
            ),
        )
        summary["inserted"].append({"factor_name": rec["factor_name"], "status": status_to_save})

    conn.commit()
    conn.close()
    return summary


def query_memory(db_path: Path) -> Dict[str, Any]:
    if not db_path.exists():
        return {"candidate_count": 0, "recent_exploration_memory": []}
    conn = sqlite3.connect(str(db_path))
    cnt = conn.execute("SELECT COUNT(*) FROM candidate_factors").fetchone()[0]
    mem = conn.execute(
        "SELECT factor_name, hypothesis_tag, outcome_type, reason, created_at FROM exploration_memory ORDER BY id DESC LIMIT 20"
    ).fetchall()
    conn.close()
    return {
        "candidate_count": cnt,
        "recent_exploration_memory": [
            {"factor_name": r[0], "hypothesis_tag": r[1], "outcome_type": r[2], "reason": r[3], "created_at": r[4]}
            for r in mem
        ],
    }


def check_existing(db_path: Path, keyword: str) -> Dict[str, Any]:
    if not db_path.exists():
        return {"candidates_matched": [], "memory_matched": []}
    conn = sqlite3.connect(str(db_path))
    like = f"%{keyword}%"
    cands = conn.execute(
        "SELECT factor_name, category, market, frequency, screening_status, source_title FROM candidate_factors "
        "WHERE factor_name LIKE ? OR raw_formula LIKE ? OR hypothesis_tag LIKE ?",
        (like, like, like),
    ).fetchall()
    mems = conn.execute(
        "SELECT factor_name, outcome_type, reason FROM exploration_memory WHERE factor_name LIKE ? OR hypothesis_tag LIKE ?",
        (like, like),
    ).fetchall()
    conn.close()
    return {
        "candidates_matched": [
            {"factor_name": r[0], "category": r[1], "market": r[2], "frequency": r[3], "status": r[4], "source": r[5]}
            for r in cands
        ],
        "memory_matched": [{"factor_name": r[0], "outcome": r[1], "reason": r[2]} for r in mems],
    }


def export_csv(db_path: Path, out_csv: Path) -> int:
    conn = sqlite3.connect(str(db_path))
    rows = conn.execute(
        "SELECT factor_name, category, hypothesis_tag, source_type, source_title, source_url, market, frequency, raw_formula, screening_status, payload_json FROM candidate_factors"
    ).fetchall()
    conn.close()

    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with out_csv.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow([
            "因子名称", "因子类别", "投资假设标签", "来源类型", "原始文献", "原文链接",
            "适用市场", "数据频率", "原文公式", "原文IC", "原文ICIR", "筛选状态"
        ])
        for r in rows:
            payload = json.loads(r[10])
            m = payload.get("reported_metrics", {})
            ic = m.get("ic_mean") if m.get("ic_mean") is not None else m.get("rank_ic_mean")
            writer.writerow([
                r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8],
                ic if ic is not None else "",
                m.get("icir") if m.get("icir") is not None else "",
                r[9],
            ])
    return len(rows)


def export_factorlab(db_path: Path, out_json: Path) -> int:
    conn = sqlite3.connect(str(db_path))
    rows = conn.execute(
        "SELECT payload_json FROM candidate_factors WHERE screening_status = 'qualified_candidate' "
        "AND market IN ('A股', '跨市场含A股') AND frequency != '高频/逐笔(不适用中低频)'"
    ).fetchall()
    conn.close()

    bundle = []
    for (p_str,) in rows:
        p = json.loads(p_str)
        bundle.append({
            "factor_name": p["factor_name"],
            "category": p["category"],
            "hypothesis_tag": p.get("hypothesis_tag", ""),
            "frequency": p["frequency"],
            "formula_versions": p["formula_versions"],
            "variables": p["variables"],
            "required_data": p["required_data"],
            "baseline_reported_metrics": p["reported_metrics"],
            "source_url": p["source_url"],
        })
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(bundle, ensure_ascii=False, indent=2), encoding="utf-8")
    return len(bundle)


def main():
    parser = argparse.ArgumentParser(description="SQLite 候选因子库、经验记忆与 FactorLab 导出 (v2.5)")
    parser.add_argument("--db", default="data/candidate_factors.db", help="SQLite 数据库路径")
    parser.add_argument("--insert", help="要入库的标准化因子 JSON 文件")
    parser.add_argument("--export-csv", help="导出兼容因子字典格式的 CSV 路径")
    parser.add_argument("--export-factorlab", help="导出 FactorLab 可直接读取的 A股中低频 JSON 路径")
    parser.add_argument("--query-memory", action="store_true", help="查看当前库规模与近期失败/冗余经验记忆")
    parser.add_argument("--check-existing", help="按关键词预查因子是否已入库或被拦截")
    args = parser.parse_args()

    db_path = Path(args.db)
    if args.query_memory:
        print(json.dumps(query_memory(db_path), ensure_ascii=False, indent=2))
    if args.check_existing:
        print(json.dumps(check_existing(db_path, args.check_existing), ensure_ascii=False, indent=2))
    if args.insert:
        raw = json.loads(Path(args.insert).read_text(encoding="utf-8"))
        factors = raw if isinstance(raw, list) else [raw]
        print(json.dumps(upsert_factors(db_path, factors), ensure_ascii=False, indent=2))
    if args.export_csv:
        cnt = export_csv(db_path, Path(args.export_csv))
        print(f"Exported {cnt} row(s) -> {args.export_csv}")
    if args.export_factorlab:
        cnt = export_factorlab(db_path, Path(args.export_factorlab))
        print(f"Exported {cnt} FactorLab-ready item(s) -> {args.export_factorlab}")


if __name__ == "__main__":
    main()
