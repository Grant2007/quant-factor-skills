---
name: securities-factor-direction
description: "Use when continuously scouting broker financial-engineering reports for A-share mid/low-frequency factor leads and research directions."
version: 2.5.2
author: Hermes Agent (Optimized)
license: MIT
metadata:
  hermes:
    tags: [securities, broker-reports, factor-direction, A-share, quant, bias-check]
    category: research
related_skills: [university-paper-discovery, factor-literature-screening, grounded-citations]
---

# Securities Factor Direction Discovery (v2.0)

## When to Use
Use this skill to continuously discover securities company (券商) financial-engineering research materials, screen concrete reproducible factors, check practitioner risks (redundancy, look-ahead bias, decay), and recommend prioritized research directions for A-share mid/low-frequency factor modeling.

## Core Research & Source Principles
- **Phase 1: Free / Public Sources Only**: Currently search only free, publicly accessible broker pages and aggregators (新浪财经研报中心、东方财富研报中心、发现报告、未来智库、萝卜投研公开页、慧博免费页、券商官网公开页、公众号转载). Do not log into or bypass Wind/iFinD/Choice or VIP paywalls. (Phase 2 paid sources can be enabled later by updating this policy block and cron prompt.)
- **实测信源优先级（2026-12 实测，省掉重复试错）**：
  1. **慧博投研「金融工程」分类页** `https://www.hibor.com.cn/microns_18.html` — 免费、不登录、整类就是金工；
     每页 20 条、`microns_18_<n>.html` 可翻页。**实测上限 11 页 / 200 条**（`_0`~`_10` 有货，`_11` 起 0 条）：
     这是**滚动窗口约 5 周**，不保留历史，url 里的 64 是模板最大值而非有效页数 → 想扩样本要换维度，
     不是多翻页。列表每条含 机构/标题/日期/作者/页数/摘要（~120 字）。
  2. **慧博详情页长摘要** `POST /hiborweb/DocDetail/NewContent`（表单 `ncid`，从详情页 `var ncid=` 取，
     用一次性 cookie jar）→ 摘要扩到 ~200–400 字，含「投资要点/核心观点」。**PDF 下载需登录**（`loginLayer`），
     所以慧博侧证据停在 `public_prose_archive` / `prose_archive`。
  3. **东财研报 list API**（`reportapi.eastmoney.com/report/list?qType=2` 策略）— 免费、含 `infoCode`
     → PDF 直链 `https://pdf.dfcfw.com/pdf/H3_<infoCode>_1.pdf`。**但要先做过匹配测试**：
     实测东财基本不收券商金工专题（4,500 篇策略报告 vs 慧博金工标题，bigram 相似度最高仅 0.14），
     只能当"能配上才有 PDF"，配不上就留 prose，**不要伪造链接**。
  4. 东财 `search-api-web.eastmoney.com/search/jsonp` 只覆盖个股研报；慧博站内搜索页返回空壳 HTML；
     新浪/发现报告/未来智库列表结构不稳 —— 都不作主源。
- **Verify issuer & report metadata**: Confirm issuing broker, analyst team, report type (深度报告/专题报告/定期跟踪/点评), report date, and data cutoff date directly from the report or official page.
- **Claimed != Replicated**: Broker backtest results are author claims, not replicated FactorLab results. Never give individual stock recommendations.
- **Check existing assets first**: Query `data/candidate_factors.db`, `~/Desktop/factor-lit/literature.json`, and `factor-library/因子字典*.csv` before intake.

### 1.1 一键脚本（v2.5.2 新增，券商研报侧）
在仓库根目录执行（脚本用 `Path(__file__).parents[1]` 定根，所以可从任意 cwd 调用）：
```bash
python factor-db/scripts/broker_search.py 10   # 慧博金融工程前 10 页 → factor-db/data/raw/broker_candidates.json
python factor-db/scripts/broker_enrich.py      # 详情页补长摘要（只补非日报类）；加 `all` 补全部
python factor-db/scripts/broker_tracking.py    # 周报/月报 → tracking_leads.json（跟踪线索，不进因子主表）
python factor-db/scripts/ingest_round2.py      # 同一 validator + 同一 SQLite 表 → round2_broker_validated.json
# 或一条命令跑全流程（含导出）：
python factor-db/scripts/pipeline.py --broker
```


## Workflow

### 1. Define Goal, Factor Families & Weekly Cadence
Default cadence: **weekly (Mondays 09:30 Asia/Shanghai)**, aligned with `university-paper-discovery`, using >=72h overlap (or 7-day baseline on initial run).
Target factor families: 估值、盈利质量、成长、动量/反转、低波、流动性、红利、规模、分析师预期、事件驱动、机构持仓、公司治理、另类数据.
Default horizon: **A-share mid/low-frequency (日/周/月/季)**.

### 2. Multi-Platform Retrieval & Coverage Gate
Use bilingual query combinations (`因子家族 × 市场/指数 × 研报类型/指标`), and log every attempt in the search log.
- Before concluding "no eligible reports this week", verify coverage across **at least 3 free public platforms** including **at least 1 aggregator** (发现报告 / 未来智库 / 慧博).
- **Full-text / Prose fallback**: If direct PDF is unavailable behind login, do not bypass the paywall; archive the public report page (e.g., Sina `rptid` page) as `public_prose_archive` (`prose` evidence level) or record `abstract_only` / `paywalled_or_login`.
- When a PDF is obtained, run `scripts/key_page_extractor.py` to locate formula and IC/ICIR pages before AI reading.

### 3. Practitioner Risk & Quality Checks (Mandatory)
For every candidate factor and direction, explicitly audit 4 practitioner risks:
1. **因子重复性检查 (Factor Redundancy)**: Compare against existing factors in `data/candidate_factors.db` and `因子字典*.csv` to spot renamed classic factors or high-collinearity variants.
2. **未来函数与前视偏差检查 (Look-ahead / PIT Bias)**: Verify whether financial statements use announcement dates (`公告日`) rather than fiscal period ends, and whether universe filtering avoids survivorship bias, suspended stocks, and limit-up/down untradable prices.
3. **因子衰减与拥挤度检查 (Decay & Crowding)**: Check whether post-2020/post-2023 out-of-sample IC decays sharply, or if high turnover erodes net long-short alpha after transaction costs.
4. **中低频可落地性 (Mid/Low-Freq Feasibility)**: Explicitly flag factors requiring Level-2 tick/order-book data as unsuitable for the mid/low-frequency library.

### 4. Configurable Scoring & 3D Direction Evaluation
1. **Literature & Factor Scoring (`scripts/factor_scorer.py`)**: Uses `config/scoring_config.yaml` (default **Reproducibility 60% + Research Quality 40%**) and `brokers_quant_teams` in `config/rankings_cache.json`. Missing fields trigger `insufficient_evidence` renormalization instead of 0-score penalties; look-ahead bias or high-frequency dependency triggers configurable penalties.
2. **Direction Recommendation (1–5 scale with 1-line justification + falsification criteria)**:
   - **Evidence strength**: independent reports/papers, sample length, OOS checks, sign consistency.
   - **A-share applicability**: PIT availability, T+1 / price-limit / short-sale constraints.
   - **Implementation cost**: data access, compute cost, turnover/capacity.
   - Always state **what would falsify the direction** (e.g., "if rank IC turns negative post-2023 after size/industry neutralization").

### 5. Standardized Extraction, Validation & Storage
Extract factor records strictly following `config/factor_schema.json` (preserving verbatim `raw_formula` and separate `normalized_formula`, multi-version array, variables, required data, market, frequency, reported metrics, and open issues). Run:
```bash
python3 scripts/factor_validator.py --input <extracted_factors.json> --schema config/factor_schema.json
python3 scripts/factor_store.py --db data/candidate_factors.db --insert <extracted_factors.json> --export-csv <因子字典_候选_export.csv>
```
- Sync qualified entries to `scripts/add_dict_factors.py --src-type 券商研报`, archive `digests/<YYYY-MM-DD>-券商研报.md/.pdf`, and publish via `scripts/prepare_pages_bundle.py`. 一键编排：`python scripts/intake_batch.py --input <json> --src-type 券商研报`。

### 6. Practitioner Benchmark Audits (v2.4)
- **Experience Memory Check (`FactorMiner` / `RD-Agent(Q)`)**: Query `python3 scripts/factor_store.py --db data/candidate_factors.db --query-memory` before deep extraction to avoid re-investigating known redundant or look-ahead-biased concepts, and tag every factor with `hypothesis_tag`.
- **Data-Snooping Audit (`Harvey-Liu-Zhu` / `López de Prado`)**: For GP/ML broker reports claiming dozens of mined factors, verify whether trial counts, OOS decay, and transaction-cost-adjusted Sharpe are disclosed; flag unverified p-hacking risks in `open_issues`.
- **Signal Autocorrelation (`Qlib` Standard)**: Check factor rank autocorrelation / decay across 1d/5d/20d horizons to confirm mid/low-frequency holding stability.

## Quality Checklist Before Delivery
- [ ] Phase 1 free-source boundary respected; paid/login-gated sources explicitly listed as excluded.
- [ ] All 4 practitioner checks (redundancy, look-ahead/PIT, decay/crowding, mid/low-freq fit) documented.
- [ ] Direction scores include 1-line justifications, conflicts, and falsification conditions.
- [ ] `needs_human_review` items (paywalled full text, multi-version formulas, variant collisions) clearly surfaced.
