# -*- coding: utf-8 -*-
"""SQLite store: dedupe by name+calc_expr, variant detection, review queue, provenance."""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List

from .records import fingerprint, slug

DDL = """
CREATE TABLE IF NOT EXISTS factors (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    factor_slug  TEXT UNIQUE NOT NULL,
    factor_name  TEXT NOT NULL,
    category     TEXT,
    calc_expr    TEXT NOT NULL,
    fingerprint  TEXT NOT NULL,
    source_title TEXT,
    source_url   TEXT,
    screening    TEXT,
    record_json  TEXT NOT NULL,
    first_seen   TEXT NOT NULL,
    last_seen    TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS history (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    factor_id INTEGER,
    action    TEXT,
    detail    TEXT,
    ts        TEXT
);
CREATE TABLE IF NOT EXISTS review_queue (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    factor_id INTEGER,
    reason    TEXT,
    resolved  INTEGER DEFAULT 0,
    ts        TEXT
);
CREATE TABLE IF NOT EXISTS exploration_memory (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    key    TEXT UNIQUE,
    action TEXT,
    detail TEXT,
    ts     TEXT
);
CREATE TABLE IF NOT EXISTS harvest_runs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT, source TEXT, query TEXT, n_found INTEGER, n_kept INTEGER, note TEXT
);
"""


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Store:
    def __init__(self, db_path: Path):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(DDL)
        self.conn.commit()

    # ---------- writes ----------
    def log(self, action: str, detail: str = "", factor_id: int | None = None) -> None:
        self.conn.execute(
            "INSERT INTO history(factor_id, action, detail, ts) VALUES (?,?,?,?)",
            (factor_id, action, detail, now()),
        )

    def log_run(self, source: str, query: str, n_found: int, n_kept: int, note: str = "") -> None:
        # 同一 (source, query) 只记一次：重跑 pipeline 是幂等的，不能让 n_runs 每次都涨
        # （否则 dashboard stats 每次都变，git 又脏了）
        seen = self.conn.execute(
            "SELECT 1 FROM harvest_runs WHERE source=? AND query=?", (source, query)
        ).fetchone()
        if seen:
            return
        self.conn.execute(
            "INSERT INTO harvest_runs(ts, source, query, n_found, n_kept, note) VALUES (?,?,?,?,?,?)",
            (now(), source, query, n_found, n_kept, note),
        )
        self.conn.commit()  # 之前漏 commit：进程退出即回滚，harvest_runs 一直是 0 条

    def upsert(self, rec: Dict[str, Any]) -> str:
        """Insert or skip. Returns 'inserted' | 'duplicate' | 'variant'."""
        name, calc = rec["factor_name"], rec["calc_expr"]
        fp = rec.get("_fingerprint") or fingerprint(name, calc)
        s = slug(name)
        row = self.conn.execute(
            "SELECT id, factor_name, calc_expr, fingerprint, record_json FROM factors WHERE factor_slug=? OR fingerprint=?",
            (s, fp),
        ).fetchone()
        if row:
            # 同指纹视为同一因子：记录内容变了才刷新（让上游 bugfix / 重新校验结果能传播）；
            # 内容一致就真 no-op —— 不写 last_seen / 不记 history，保证重跑后 DB 字节不变。
            new_json = json.dumps(rec, ensure_ascii=False)
            if row["record_json"] != new_json:
                # 重跑 ingest 写的是「未打分种子」（无 score_final）——它只是库内已打分记录的
                # 旧版本。此时沿用库内记录（仍有列漂移修复），否则每轮 pipeline 都会掉字段 +
                # 多写一条 history（实测 +172 行/轮），candidates.db 越长越大。
                stored = json.loads(row["record_json"])
                if isinstance(stored, dict) and "score_final" in stored and "score_final" not in rec:
                    new_json = row["record_json"]
            if row["record_json"] == new_json:
                # 列漂移修复：以 record_json 为真源对齐冗余列（不能用种子里的 calc_expr——
                # 种子是旧版，拿它比对会每轮都改回旧值并记一条 column_repair）
                eff = json.loads(new_json)
                eff_calc = eff.get("calc_expr", calc)
                eff_fp = eff.get("_fingerprint") or fingerprint(name, eff_calc)
                if row["calc_expr"] != eff_calc or row["fingerprint"] != eff_fp:
                    self.conn.execute(
                        "UPDATE factors SET calc_expr=?, fingerprint=? WHERE id=?",
                        (eff_calc, eff_fp, row["id"]),
                    )
                    self.log("column_repair", f"{name} calc_expr/fingerprint 列已对齐 record_json", row["id"])
                    self.conn.commit()
                return "duplicate"
            self.conn.execute(
                "UPDATE factors SET record_json=?, calc_expr=?, fingerprint=?, category=?, screening=?, last_seen=? WHERE id=?",
                (new_json, calc, fp, rec.get("category"), rec.get("screening_status"), now(), row["id"]),
            )
            self.log("duplicate_refresh", f"{name} refreshed", row["id"])
            self.conn.commit()
            return "duplicate"

        # variant: same slug prefix (base name) but different expression
        base = re_base(name)
        like = self.conn.execute(
            "SELECT id, factor_name, calc_expr FROM factors WHERE lower(factor_slug) LIKE ?",
            (base + "%",),
        ).fetchall()
        status = "variant" if like else "inserted"

        cur = self.conn.execute(
            """INSERT INTO factors(factor_slug, factor_name, category, calc_expr, fingerprint,
                                   source_title, source_url, screening, record_json, first_seen, last_seen)
               VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
            (
                s, name, rec.get("category"), calc, fp,
                rec.get("source_title"), rec.get("source_url"),
                rec.get("screening_status"), json.dumps(rec, ensure_ascii=False), now(), now(),
            ),
        )
        fid = cur.lastrowid
        self.log("insert" if status == "inserted" else "insert_variant", name, fid)
        if status == "variant":
            self.conn.execute(
                "INSERT INTO review_queue(factor_id, reason, ts) VALUES (?,?,?)",
                (fid, f"疑似与既有 {like[0]['factor_name']} 变体（同族名不同表达式）", now()),
            )
        for r in rec.get("needs_human_review_reasons", []):
            self.conn.execute(
                "INSERT INTO review_queue(factor_id, reason, ts) VALUES (?,?,?)", (fid, r, now())
            )
        self.conn.commit()
        return status

    def remember(self, key: str, action: str, detail: str = "") -> None:
        self.conn.execute(
            "INSERT OR REPLACE INTO exploration_memory(key, action, detail, ts) VALUES (?,?,?,?)",
            (key, action, detail, now()),
        )
        self.conn.commit()

    # ---------- reads ----------
    def by_id(self, fid: int) -> Dict[str, Any]:
        row = self.conn.execute("SELECT record_json FROM factors WHERE id=?", (fid,)).fetchone()
        return json.loads(row["record_json"])

    def all_records(self) -> List[Dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, record_json FROM factors ORDER BY id"
        ).fetchall()
        out = []
        for r in rows:
            rec = json.loads(r["record_json"])
            rec["_id"] = r["id"]
            out.append(rec)
        return out

    def stats(self) -> Dict[str, Any]:
        c = self.conn.execute
        return {
            "n_factors": c("SELECT COUNT(*) FROM factors").fetchone()[0],
            "n_categories": c("SELECT COUNT(DISTINCT category) FROM factors").fetchone()[0],
            "n_sources": c("SELECT COUNT(DISTINCT source_title) FROM factors").fetchone()[0],
            "n_review_open": c("SELECT COUNT(*) FROM review_queue WHERE resolved=0").fetchone()[0],
            "n_runs": c("SELECT COUNT(*) FROM harvest_runs").fetchone()[0],
        }

    def to_records_list(self) -> List[Dict[str, Any]]:
        return self.all_records()


def re_base(name: str) -> str:
    """Base name for family matching: strip trailing window/version suffixes."""
    import re as _re
    b = _re.sub(r"(?i)[_\-\s]?(v\d+|\d+d|\d+m|\d+y|\d+d月|\d+月)$", "", name)
    return slug(b)[:24]
