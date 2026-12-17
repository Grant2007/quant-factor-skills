#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Shim: `python3 scripts/factor_scorer.py ...` -> 03_评分体系与标准规范模块/factor_scorer.py"""
import runpy
import sys
from pathlib import Path

CANON = Path(__file__).resolve().parents[1] / "03_评分体系与标准规范模块" / "factor_scorer.py"

if __name__ == "__main__":
    sys.argv[0] = str(CANON)
    runpy.run_path(str(CANON), run_name="__main__")
