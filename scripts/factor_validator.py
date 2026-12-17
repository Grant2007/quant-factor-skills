#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Thin shim so that `python3 scripts/factor_validator.py ...` (as documented in SKILL.md)
works from the repo root. The canonical implementation lives in
`04_自动化提取校验与入库模块/factor_validator.py` — single source of truth, no copy to drift.
"""
import runpy
import sys
from pathlib import Path

CANON = Path(__file__).resolve().parents[1] / "04_自动化提取校验与入库模块" / "factor_validator.py"

if __name__ == "__main__":
    sys.argv[0] = str(CANON)
    runpy.run_path(str(CANON), run_name="__main__")
