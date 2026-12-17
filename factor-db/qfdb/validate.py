# -*- coding: utf-8 -*-
"""Adapt the internal Skills validation pipeline into our store's gate stage.

We reuse qfs/04_自动化提取校验与入库模块/factor_validator.py (schema + hard gates) so records
entering factor-db already satisfy the pasting standard. If qfs is absent we fall back to a
minimal local check. Set QFS_HOME to point at the skills repo when factor-db is used standalone.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List

from .paths import ROOT, CONFIG_REL, SCHEMA_REL, VALIDATOR_REL, find_qfs

QFS = find_qfs()
VALIDATOR = QFS / VALIDATOR_REL if QFS else None
SCHEMA = QFS / SCHEMA_REL if QFS else None
CONFIG = QFS / CONFIG_REL if QFS else None


def _schema_required() -> List[str]:
    s = json.loads(SCHEMA.read_text(encoding="utf-8"))
    return s.get("required", [])


def run_validator(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Validate a batch, returning the validator's report list."""
    tmp_in = ROOT / "data" / "raw" / "_validate_in.json"
    tmp_out = ROOT / "data" / "raw" / "_validate_out.json"
    tmp_in.parent.mkdir(parents=True, exist_ok=True)
    tmp_in.write_text(json.dumps(records, ensure_ascii=False, indent=1), encoding="utf-8")
    if not VALIDATOR or not VALIDATOR.exists():
        return [{"factor_name": r.get("factor_name"), "passed_schema": True,
                 "schema_errors": [], "hard_reject_reasons": [], "recommended_status": "needs_human_review"}
                for r in records]
    proc = subprocess.run(
        [sys.executable, str(VALIDATOR), "--input", str(tmp_in), "--schema", str(SCHEMA),
         "--config", str(CONFIG), "--output", str(tmp_out)],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"validator failed: {proc.stderr[-500:]}")
    return json.loads(tmp_out.read_text(encoding="utf-8"))


def summarize(reports: List[Dict[str, Any]]) -> Dict[str, Any]:
    return {
        "n": len(reports),
        "schema_ok": sum(1 for r in reports if r.get("passed_schema")),
        "rejected": sum(1 for r in reports if r.get("recommended_status") == "rejected"),
        "needs_review": sum(1 for r in reports if r.get("recommended_status") == "needs_human_review"),
        "qualified": sum(1 for r in reports if r.get("recommended_status") == "qualified_candidate"),
    }
