---
name: university-paper-discovery
description: "Use when searching university and academic papers on equity factors, especially for A-share mid/low-frequency factor discovery."
version: 2.5.1
author: Hermes Agent (Optimized)
license: MIT
metadata:
  hermes:
    tags: [academic-research, paper-search, discipline-rankings, A-share, factors]
    category: research
related_skills: [securities-factor-direction, factor-literature-screening, grounded-citations]
---

# University Paper Discovery for Equity-Factor Research (v2.0)

## When to Use
Use this skill for systematic or recurring discovery of university-authored and academic research related to equity factors, stock-return prediction, empirical asset pricing, quantitative investing, or China/A-share markets. It focuses on **retrieval, source verification, discipline-matched prioritization, key-page extraction, and standardized factor output**, delegating deterministic scoring, schema validation, and SQLite deduplication to `scripts/`.

## Core Research Principles
- **No fabrication**: Never fabricate papers, authors, formulas, sample periods, or IC/ICIR figures.
- **Traceable evidence**: Distinguish `metadata / abstract / key_pages / full_text`. Verify core claims against the original paper page or PDF.
- **Claimed != Replicated**: Author-reported IC/ICIR is an empirical claim, not a replicated FactorLab result.
- **Overseas != A-share valid**: Foreign-market evidence is a transferable hypothesis for A shares, never direct A-share validation.
- **Lawful public access**: Respect paywalls and logins; record `paywalled_or_login` access limits rather than bypassing them.
- **Check existing assets first**: Before deep reading or intake, query `data/candidate_factors.db`, `~/Desktop/factor-lit/literature.json`, and `~/Desktop/quant_research/factor-library/因子字典*.csv`.

## Workflow

### 1. Define Scope & Bilingual Query Matrix
Fix topic, asset/geography (prioritize A-share mid/low-frequency; label overseas transferable methods explicitly), publication types, and time window (weekly scan: Mondays 09:00 Asia/Shanghai with >=72h overlap; initial baseline: 7 days).

Mix bilingual seed terms across **topic × factor family × market**:
- **Factor families**: 估值 (value)、盈利质量 (profitability/accruals)、成长 (growth)、动量与反转 (momentum/reversal)、低波动 (low volatility)、流动性 (liquidity/turnover)、分析师预期 (analyst revision/earnings surprise)、事件驱动 (event-driven)、特色因子 (sentiment/ownership/alternative data).
- **Market & method**: `A股 / 沪深 / 中证 / China A-share / cross-sectional stock returns / factor model / empirical asset pricing`.

### 2. Multi-Tier Source Retrieval (Weekly 5-Class Coverage)
A recurring weekly sweep must cover **all 5 source classes** before concluding "no eligible additions":
1. **arXiv** (pull by submission date across `q-fin.*`, `stat.*`, `cs.LG`, not just keyword hits)
2. **SSRN** & quant aggregators (`ml-quant`, etc.)
3. **NBER working papers** & **RePEc/IDEAS**
4. **Journals & Proceedings** (JF / JFE / RFS / Management Science / Journal of Econometrics / China-focused journals / KDD / NeurIPS / ICAIF)
5. **Chinese public academic & quant sources** (Chinese university working-paper series, open institutional repositories, CNKI/Wanfang open abstracts, public quant blogs/WeChat mirrors)

Also query **Crossref / OpenAlex / Semantic Scholar** APIs for DOI, venue, and metadata verification.

### 3. PDF Caching & Key-Page Extraction (Token Cost Reduction)

**一键自动化（推荐，v2.5.1 新增）**：整个「发现 → 排序 → 下载 → 关键页 → 压块 → 校验 → 入库 → 看板」已经串成脚本，
跑一条命令即可，不用逐篇手动操作、也不用把摘要/全文塞进上下文：

```bash
cd factor-db
python scripts/pipeline.py                     # 入库+导出（用已有记录，幂等）
python scripts/pipeline.py --discover          # 重新检索 arXiv → 摘要打分 → 压块 → 入库 → 导出
python scripts/pipeline.py --harvest --top 8   # 再自动下 PDF + 抽关键页 + 量因子密度（慢）
```

各步脚本（都可单独跑）：

| 脚本 | 作用 | 实测效果 |
|---|---|---|
| `factor-db/scripts/arxiv_search.py` | arXiv 6 组查询 + 关键词过滤 | 27 篇候选（已去噪） |
| `factor-db/scripts/auto_triage.py` | 摘要打分排序（枚举句式 +6，方法论句式 -4） | 替代"人读 27 条摘要挑 5 篇" |
| `factor-db/scripts/auto_harvest.py` | 自动下 PDF + 调 `key_page_extractor` + 量"因子密度" | 密度分可判哪篇真有因子清单 |
| `factor-db/scripts/extract_candidate_blocks.py` | 关键页 → 只留"因子定义块"（表格/公式/逗号清单） | 199,714 → 33,284 字符（**-83%**） |

> 读论文时**只读 `data/raw/blocks/<id>.md`（0.4-13KB），不要读整篇 key_pages（10-45KB）**。
> 只有 `blocks` 里查不到某个因子时，才回退读 `data/key_pages/<id>.md` 或 `_full_*.txt`。

单篇手动跑时：
```bash
python3 scripts/key_page_extractor.py --input <paper.pdf> --output <paper_key_pages.json> --top-k 8
```
- Automatically computes `sha256` for literature-level deduplication.
- Locates pages with mathematical formulas, variable definitions, sample periods, and IC/ICIR evaluation tables.

### 4. Discipline-Matched World Ranking & Configurable Scoring
Replace generic overall university rankings with **research-domain-matched discipline world rankings** (`config/scoring_config.yaml` + `config/rankings_cache.json`):
- **金融工程 / 数学 / 量化 / 统计 / 概率 (`quant_math_fe`)**: QS Mathematics, QS Statistics & OR, QuantNet MFE.
- **计算机 / AI / 机器学习因子 (`cs_ai_ml`)**: QS Computer Science & Information Systems, CSRankings, QS Statistics & OR.
- **金融学 / 经济学 / 实证资产定价 (`finance_econ`)**: QS Accounting & Finance, QS Economics & Econometrics.

Run the configurable scorer (default **Reproducibility 60% + Research Quality 40%**, tunable in `config/scoring_config.yaml`):
```bash
python3 scripts/factor_scorer.py --input <candidates.json> --config config/scoring_config.yaml --cache config/rankings_cache.json --output <scored.json>
```
- **Missing-data rule**: If an institution/discipline rank or metric is unverified, **never assign 0** or fabricate a rank. The scorer flags `insufficient_evidence`, renormalizes over verified sub-weights, and reports `evidence_completeness`.
- **Thresholds**: A >=80 (优先复现), B 65–79 (合格候选), C 45–64 (参考留存), D <45 (低优先级). 
  **口径（2026-12-21 实测修正）**：评分只排**复核优先级**（P1/P2/P3/P4），**不做准入闸**——86 条实测中
  score_final 与「过了 validator」呈弱负相关（r=-0.311；A 级 32% 过、B 级 79% 过），因为分数衡量的是
  「论文写得多完整」而非「因子在 A 股能否用」。所有 D 档仍入库，只是排在复核队列末尾。

### 5. Standardized Factor Extraction & Hard-Gate Validation
Extract factors strictly preserving **original mathematical formulas** (separate `raw_formula` vs `normalized_formula`, and record multiple versions as separate items in `formula_versions`). Output JSON conforming to `config/factor_schema.json` (18+ fields), then validate:
```bash
python3 scripts/factor_validator.py --input <extracted_factors.json> --schema config/factor_schema.json --output <validation_report.json>
```
**Hard gates enforced automatically**:
- Reject if missing verifiable source URL, concrete formula, or verifiable empirical metrics (`IC / Rank IC / ICIR / long-short return`).
- Reject high-frequency/tick-only factors from the A-share mid/low-frequency library.
- Flag `needs_human_review` when: `access_status` is paywalled/abstract-only, multiple formula versions exist, empirical evidence is overseas-only, or required data is not publicly available.

### 6. Factor-Level Deduplication, Storage & Downstream Sync
Store validated factors in SQLite (`data/candidate_factors.db`) with variable-token + formula-structure similarity checking:
```bash
python3 scripts/factor_store.py --db data/candidate_factors.db --insert <extracted_factors.json> --export-csv <因子字典_候选_export.csv>
```
- Exact duplicates (`EXACT_DUPLICATE`) are skipped; same-name-different-formula or high-Jaccard-overlap factors (`LIKELY_VARIANT`) are flagged `needs_human_review` rather than blindly merged.
- Sync qualified items to existing downstream pipelines (`scripts/intake_batch.py`, `scripts/add_dict_factors.py --src-type 高校论文`, `digests/<YYYY-MM-DD>-高校论文.md/.pdf`, and `scripts/prepare_pages_bundle.py`).
  - `rejected` (缺单因子实证) 不进因子字典；`needs_human_review` 进字典但必须带 `needs_human_review_reasons`。
  - 每条因子记录应带 `calc_expr`（程序可读的单一计算定义，见《因子自动化与跨平台适配架构方案》）与 `evidence_tier`（`single_factor_metric` / `single_factor_portfolio` / `model_level_only`）。**模型层 IC 不得当作单因子实证**填写。
- Verify cron execution via `~/.hermes/cron/executions.db` (`executions` table) and report `finished_at` accurately.

### 7. Academic & Industry Benchmark Audits (v2.4)
- **Experience Memory Check (`FactorMiner` / `RD-Agent(Q)`)**: Before deep-reading a candidate paper, run `python3 scripts/factor_store.py --db data/candidate_factors.db --query-memory` to inspect previously rejected/redundant hypotheses (`exploration_memory`) and tag each new factor with a clear `hypothesis_tag`.
- **Multiple-Testing & Overfitting Audit (`López de Prado DSR` / `Harvey-Liu-Zhu`)**: Record `t_stat`, `num_trials_disclosed`, and `multiple_testing_corrected` when extracting ML/GP-mined factors; flag studies reporting many trials without OOS or Holm/FDR/DSR correction in `open_issues`.
- **Signal Autocorrelation (`Qlib` Standard)**: Record `signal_autocorrelation` or holding-period decay alongside turnover whenever disclosed.

## Quality Checklist Before Delivery
- [ ] All 5 source classes logged in the search-log table (distinguish empty vs failed/paywalled).
- [ ] Discipline rank reflects the matched field, edition, and cache/verification note; no guessed ranks.
- [ ] All formulas retain verbatim notation; multi-version formulas are listed separately.
- [ ] Overseas evidence is explicitly separated from A-share evidence; `needs_human_review` queue is surfaced clearly.
