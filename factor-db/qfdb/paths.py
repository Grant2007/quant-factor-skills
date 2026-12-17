# -*- coding: utf-8 -*-
"""Path resolution that works both in-repo (qfs/factor-db) and standalone."""
from __future__ import annotations

import os
from pathlib import Path

# factor-db/  (= this package's parent)
ROOT = Path(__file__).resolve().parents[1]
# qfs/  (= the skills repo; factor-db lives inside it)
QFS = ROOT.parent
VALIDATOR_REL = Path("04_自动化提取校验与入库模块") / "factor_validator.py"
SCHEMA_REL = Path("03_评分体系与标准规范模块") / "factor_schema.json"
CONFIG_REL = Path("03_评分体系与标准规范模块") / "scoring_config.yaml"


def find_qfs() -> Path | None:
    """Locate the skills repo: env override, then walk upwards for the validator."""
    env = os.environ.get("QFS_HOME")
    cands = [Path(env)] if env else []
    cands += [ROOT, *ROOT.parents]
    for c in cands:
        if c and (c / VALIDATOR_REL).exists():
            return c
    return None
