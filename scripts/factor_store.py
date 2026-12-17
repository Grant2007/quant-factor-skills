#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Shim: `python3 scripts/factor_store.py ...` -> 04_自动化提取校验与入库模块/factor_store.py"""
import runpy
import sys
from pathlib import Path

CANON = Path(__file__).resolve().parents[1] / "04_自动化提取校验与入库模块" / "factor_store.py"

if __name__ == "__main__":
    sys.argv[0] = str(CANON)
    runpy.run_path(str(CANON), run_name="__main__")
