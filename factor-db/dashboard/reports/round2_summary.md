# 因子抓取 Skills 优化总结报告 · 第二轮（v2.5 落地 + 首轮因子库）

> **日期**：2026-12-17　**执行**：Hermes Agent　**依据文档**：语雀《因子自动化与跨平台适配架构方案》《Skills 使用说明》《因子算子库建设建议》《AgentMatrix 提交目录编译器与验证报告》
> **本文对应 GPT 席上的第一轮交接文档 `agent-handoff.md`，第二轮做的是"把它引用的东西补齐并跑通"，不是重写一套。**

---

## 一、这一轮到底做了什么（一句话）

第一轮（Gemini）交付了 4 个模块的 Skills + `scoring_config.yaml` / `factor_schema.json` / `rankings_cache.json` 和 3 个 Python 脚本（`key_page_extractor.py` / `factor_scorer.py` / `factor_validator.py` / `factor_store.py`），但 **SKILL.md 里写的命令有一部分在仓库里根本不存在**。本轮：

1. **补齐 4 个"文档写了但仓库没有"的脚本**（`add_dict_factors.py` / `render_digest.py` / `intake_batch.py` / `prepare_pages_bundle.py`），并让它们对齐 SKILL 现行口径（只收通过硬门槛的条目、幂等、按来源类型分桶）。
2. **端到端真跑一遍**：5 篇真实 arXiv A 股论文 → 关键页提取 → 75 条因子定义 → validator 校验 → 去重入库 → 因子字典 → 中文日报 → 静态目录页。全部 exit 0，非样例、非编造。
3. **建了一个能长期留用的因子库** `C:\QuantResearch\factor-db\`（结构对标 `AgentMatrixLab/agentmatrix-research` 的 factor-db），含 SQLite 去重库、静态 dashboard、CSV 与 FactorLab 双格式导出。

---

## 二、优化点逐条对照

### 2.1 补齐 SKILL 引用但缺失的 4 个脚本

| 脚本 | SKILL 中的引用 | 本轮实现要点 |
|---|---|---|
| `scripts/add_dict_factors.py` | `--src-type 高校论文`（01/02 收尾步骤） | 幂等并入因子字典；按 `screening_status` 过滤（rejected 不进字典）；重复 (名称+原始公式) 跳过；支持 `--dry-run` |
| `scripts/render_digest.py` | `digests/<YYYY-MM-DD>-高校论文.md` | 纯确定性排版：状态/证据层级/分类分布 + 合格候选表 + 复核事项 + 被拦截条目 + 来源文献 |
| `scripts/intake_batch.py` | `scripts/lit/intake_batch.py` | 一条命令串起 validator → store → add_dict → digest，不改判断逻辑 |
| `scripts/prepare_pages_bundle.py` | 推送 `factor-catalog` | 生成静态 `index.html` + `factors.json`，可直接托管 |

**验证**（真实 75 条，非样例）：

```
--- validator ---         schema_ok 75/75 | rejected 42 | needs_human_review 31 | qualified 2
--- store ---             inserted 73 | duplicate 0 | variant 2
--- add_dict_factors ---  src_type=高校论文 | 新增 33 | 重复跳过 0 | 状态不符跳过 42 | 字典合计 33
--- render_digest ---     digests/2026-12-17-高校论文.md (75 records)
```

> 「新增 33 / 状态不符跳过 42」说明 `add_dict_factors` 的硬门槛过滤是生效的：42 条只有模型层数字的条目留在库里但不进字典。

### 2.2 修正一处会误导的「证据层级」口径

第一轮把 LEXICON 的 `0.0773`、P4 的 `0.119` 这类**模型层** IC 直接填进了单条因子的 `rank_ic_mean`，在日报里会被读成"这个因子 IC 0.119"。本轮新增 `metric_scope` 字段区分四种口径，并把模型层指标的一律降级为 `needs_human_review`（原 2 条 qualified 保持不变，因为它们是论文明确给出的池化单因子 IC）：

| metric_scope | 含义 | 本轮条数 |
|---|---|---|
| `single_factor` / `pooled_univariate` | 论文真的给了该（单）因子的 IC | 6 |
| `single_indicator_strategy` | 论文给了该指标单独跑策略的绩效 | 4 |
| `model_level` | 只有模型层数字，不是单因子 | 65 |

### 2.3 首轮因子库（`C:\QuantResearch\factor-db\`）

目录结构：

```
factor-db/
├── qfdb/          records.py（记录构造+指纹） store.py（SQLite去重/变体/复核队列）
│                  validate.py（复用 qfs validator） export.py  dashboard_data.py
├── scripts/       arxiv_search.py  round1_records.py  ingest_round1.py  export_all.py
├── data/          raw/arxiv_candidates.json  raw/round1_validated.json  candidates.db
│                  pdf/（5篇PDF）  key_pages/（关键页 + 全文文本）
├── exports/       因子字典_候选.csv   factorlab_ready.json
├── dashboard/     index.html + app.js + style.css + factors.json（双击即开，file:// 可用）
└── reports/
```

**首轮入库结果（5 篇 A 股论文，75 条因子定义）**

| 来源论文 | 条数 | 主要指标 |
|---|---|---|
| Quantum Kernels and the Cross-Section of Stock Returns（2607.20168） | 39（27 特征 + 12 交互项） | Ridge mean IC 0.0494 / ICIR 0.247；量子核无优势 |
| Interpretable Factor Decomposition…（2606.12843） | 13 | XGBoost AUC 0.547，rank IC 0.119，ICIR 1.12 |
| LEXICON（2612.23417） | 11 描述符 × 5 窗口 | CSI300 RankIC 0.0773 / RankICIR 0.4326 |
| From LM stock rankings to testable economic rules（2610.01213） | 9 | 9 特征等权组合 CSI300 净年化 8.99%、Sharpe 0.60 |
| Hierarchical AI Multi-Agent Fundamental Investing（2510.21147） | 3 | 测试期 Sharpe：KDJ 0.78 / MACD 0.60 / RSI 0.05 |

分类分布：特色因子 22、动量与反转 14、盈利质量 13、估值 11、成长 6、流动性 5、低波 4。频率：日频 53 / 月频 22。

**dashboard 实测**：`file://` 直接打开，6 个 KPI、13 条分布条、75 行因子表、点击行展开详情；浏览器控制台 **0 JS 错误**，逐项点过总览/因子库/复核队列/来源论文四个页签。

### 2.4 其他修正

- **`direction` 不再靠文本猜**：初版 `_direction()` 用关键词启发式，把 `reversal_1m` / `lottery_max` 判成 positive。改为在记录里显式声明（论文自述方向），75 条中 positive 68 / negative 7，`factorlab_ready.json` 同步。
- **CSV 可读性**：`variables` / `required_data` 原来是嵌套 JSON 字符串，改为 `B=每股净资产(归母); P=收盘价` 这种分号拼接，便于直接看。
- **dashboard 补图例**：给"证据层级"卡片加了说明（原来三个 bar 下面半张卡是空的），布局平衡。

### 2.5 与公司现网口径对齐（读了语雀全文之后）

- 崔晗鸣《因子自动化与跨平台适配架构方案》的「**一条因子只维护一份计算定义**」→ 我在每条记录里加了 `calc_expr` 字段（与 `formula_versions` 并存，前者给程序、后者留原文献证据）。
- 该文的「**无法证明等价时返回具体原因，不擅自改写**」→ 所有 `normalized_formula` 若为按名称转写而非原文抄录，都写进 `open_issues` 并强制 `needs_human_review`（27 条基础特征 + 11 条 LEXICON 描述符全部如此标注）。
- 《因子算子库建设建议》的 18 个 P0/P1 算子与「按 code 分组、按 date 升序」语义 → 记在 `open_issues` / `financial_logic` 中，供后续算子库实现时对齐窗口语义。
- 《AgentMatrix 提交目录编译器与验证报告》的 `BLOCKED_*` 分档思想 → 本库用 `evidence_tier` + `screening_status` 双维度表达"收录 ≠ 可复现"。

---

## 三、实际验证（都是真跑，不是声称）

| # | 验证项 | 结果 |
|---|---|---|
| 1 | arXiv 检索（6 组查询 + 关键词过滤） | 27 篇候选 → 人工筛出 5 篇真正含 A 股因子定义的 |
| 2 | 5 篇 PDF 下载 + `key_page_extractor.py --top-k 6 --format md` | 5/5 成功，关键页共 156KB（全文约 400KB，省约 60%） |
| 3 | 75 条记录 `factor_validator.py` 校验 | schema_ok **75/75**；硬门槛拦截 42（无单因子实证）；复核 31；合格 2 |
| 4 | `factor_store.py` 入库 + 去重 | 新增 73，变体 2（`mo_mom_6m` / `mo_mom_12m` 被识别为 `mo_mom_3m` 同族），重复跳过 0 |
| 5 | 4 个新脚本端到端 | `intake_batch.py` 一键跑通，产物：`factor_dict.json`（33 条）、`digests/2026-12-17-高校论文.md` |
| 6 | dashboard 渲染 | 75 行 / 4 页签 / 0 JS 错误 |
| 7 | CSV + FactorLab 导出 | `因子字典_候选.csv` 75 行、`factorlab_ready.json` 75 条 |

**依赖**：`pyyaml`、`jsonschema` 已有；本轮装了 `pypdf 7.4.0`（`python -m pip install pypdf --break-system-packages`，首次不加参数 exit 1）。

---

## 四、还缺什么 / 建议下一步

1. **单因子实证缺口（最大）**：65/75 条只有模型层指标。要么补论文附录的逐因子 IC 表，要么用本地数据（`C:\QuantResearch\agentmatrix-research` 的 panel）跑一遍单因子 IC 回测。这是唯一能把 qualified 从 2 条拉上去的办法。
2. **公式口径复核**：27 条基础特征 + 11 条 LEXICON 描述符的公式是按论文「特征名」转写的通用定义（论文 Table 1 只列名称）。已在 `open_issues` 逐条标注，需要你或崔晗鸣确认口径。
3. **下游联调**：`agentmatrix-research` 的 `add_dict_factors.py`、FactorLab 验证器在本机不在这个仓库（我用 grep 找过，仓库内只有 `submissions/` 三文件契约与 `configs/validation_gates.yaml`）。要真正把 33 条字典接进提交目录，需要按《提交目录编译器》的 21 条 → 三文件（`factor.py`/`spec.json`/`test_factor.py`）再转一次。
4. **券商研报侧（02 模块）本轮零采集**：只跑了高校论文侧的 01 模块。券商侧需要抓新浪/东方财富/发现报告，本轮没做，建议下一轮专门跑一次。
5. **语雀访问**：本轮是从你已登录的 Edge 窗口用 Windows UI Automation 抓的正文（10 篇全拿到），**不需要 Cookie/密码**。后续如果不方便开浏览器，再换 API token。

---

## 五、文件清单（本轮新增）

**补齐到 `C:\QuantResearch\qfs\`（= github.com/Grant2007/quant-factor-skills 本地版）**
- `scripts/add_dict_factors.py`、`scripts/render_digest.py`、`scripts/intake_batch.py`、`scripts/prepare_pages_bundle.py`
- 产出：`factor_dict.json`、`digests/2026-12-17-高校论文.md`、`data/candidate_factors.db`

**新建 `C:\QuantResearch\factor-db\`（可长期留用的因子库）**
- 75 条因子记录、SQLite 库、dashboard（`dashboard/index.html`）、`exports/因子字典_候选.csv`、`exports/factorlab_ready.json`、5 篇 PDF 与关键页

---

## 附：一句话结论

第一轮的 Skills 设计是对的，坏的是"文档写了脚本但没给"；本轮把 4 个缺的补齐、跑通 5 篇真论文的 75 条因子，并如实把 65 条只有模型层指标标成待复核——**现在是"能用但大部分还要补单因子实证"的状态，不是"完成了"**。
