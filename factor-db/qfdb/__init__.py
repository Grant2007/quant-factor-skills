# -*- coding: utf-8 -*-
"""Factor-DB module: a long-lived, harvest-first factor library for A-share mid/low-freq research.

Design mirrors AgentMatrixLab/agentmatrix-research factor-db with v2.5 cal_expr single-record
definitions from the internal Skills docs (一张表 = 一条因子定义, formula in a single field).

Layers
  factors/            one JSON per factor (cal_expr record, schema-validated)
  data/raw/           raw harvest output (arxiv candidates, key page extracts)
  data/candidates.db  SQLite: dedupe + review queue + provenance
  docs/factors.json   dashboard data (generated)
  dashboard/          static HTML/JS, opens with file://
  reports/            per-run summary reports
"""
