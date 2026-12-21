# Factor DB · 首轮因子库（A股中低频）

> 首轮抓取因子存取库。结构对齐 [`AgentMatrixLab/agentmatrix-research`](https://github.com/AgentMatrixLab/agentmatrix-research) 的 factor-db（记录 → 校验 → 入库 → dashboard），
> 记录字段对齐公司 Skills v2.5 的 `factor_schema.json` 与《因子自动化与跨平台适配架构方案》的 `calc_expr` 单定义口径。

## 快速开始

```bash
cd C:\QuantResearch\qfs\factor-db
python scripts/pipeline.py              # 入库 + 导出（两轮都跑）
python scripts/pipeline.py --discover   # 重新检索 arXiv + 排序 + 压块 + 入库 + 导出
python scripts/pipeline.py --broker     # 重新抓券商研报（慧博金融工程）+ 补长摘要 + 入库
python scripts/pipeline.py --harvest --top 8   # 再下载 PDF + 抽关键页（慢）
# 看板：直接双击 dashboard/index.html（无需起服务）
```

## 自动化流水线（降 token 的关键）

| 步骤 | 脚本 | 省掉的人工/成本 | 实测 |
|---|---|---|---|
| 1 发现 | `arxiv_search.py` | 手动搜 arXiv | 6 组查询 → 27 篇候选 |
| 2 排序 | `auto_triage.py` | 人读 27 条摘要挑论文 | 摘要打分 → `triage.json` |
| 3 抓取 | `auto_harvest.py` | 手动下 PDF、手动跑 extractor | 自动下载 + `--top-k 6` 关键页 |
| 4 压缩 | `extract_candidate_blocks.py` | 读整篇关键页 | 关键页 199,714 → **33,284 字符（-83%）** |
| 5 入库 | `ingest_round1.py` | 手动对 schema | validator 75/75，SQLite 去重幂等 |
| 6 导出 | `export_all.py` | 手动整理 CSV/看板 | CSV + FactorLab + dashboard 三份同源 |

**第二轮（券商研报）新增**：`broker_search.py`（慧博「金融工程」分类页 → 200 条 → 关键词筛 88 条）
→ `broker_enrich.py`（详情页补长摘要，88/88 成功）→ `ingest_round2.py`（同一 validator + 同一张表，11 条）。

`auto_harvest.py` 还会用正则量「因子密度」（公式行/变量定义/IC 数字/表格行），
把「227 篇里哪几篇真有因子清单」这件事变成脚本可判的排序；`--skip-existing` 保证重复跑不重下。
`--harvest --top 8` 在 2612 上的实测：密度分为 53（有 11 个带定义的描述符）排第 1，
而纯方法论论文（listwise learn-to-rank）被压到第 5。

重新做一轮抓取（arXiv → PDF → 关键页）：

```bash
python scripts/arxiv_search.py                      # 写 data/raw/arxiv_candidates.json
# 人工挑出真正含 A 股因子定义的论文，下载 PDF 到 data/pdf/
python "C:/QuantResearch/qfs/04_自动化提取校验与入库模块/key_page_extractor.py" \
  --input data/pdf/xxxx.pdf --output data/key_pages/xxxx.md --top-k 6 --format md
```

## 目录

| 路径 | 内容 |
|---|---|
| `qfdb/records.py` | 记录构造器（`calc_expr` / `formula_versions` / `evidence_tier` / 指纹） |
| `qfdb/store.py` | SQLite：名称+公式去重、同族变体识别、人工复核队列、`exploration_memory` |
| `qfdb/validate.py` | 复用 `C:\QuantResearch\qfs\04_自动化提取校验与入库模块\factor_validator.py` |
| `qfdb/export.py` | `因子字典_候选.csv` + `factorlab_ready.json` |
| `qfdb/dashboard_data.py` | 生成 `dashboard/factors.json` + `factors.js`（file:// 兜底） |
| `scripts/round1_records.py` | 首轮 75 条记录的来源（逐条注明页码/表号） |
| `scripts/pipeline.py` | 一键编排（发现→排序→抓取→压缩→入库→导出） |
| `scripts/auto_triage.py` | 摘要打分排序，替代人工挑论文 |
| `scripts/auto_harvest.py` | 自动下载 PDF + 关键页 + 因子密度测量 |
| `scripts/extract_candidate_blocks.py` | 关键页 → 因子定义块（-83% 字符） |
| `scripts/broker_search.py` | 券商研报候选（慧博「金融工程」分类页，免费不登录） |
| `scripts/broker_enrich.py` | 补详情页长摘要（仍免费，不登录） |
| `scripts/broker_tracking.py` | 46 条周报/月报 → `data/raw/tracking_leads.json`（跟踪线索，不进因子主表） |
| `scripts/round2_broker_records.py` | 第二轮 11 条券商因子记录的来源 |
| `qfdb/broker_seeds.py` | 券商记录构造器（prose 级，evidence_tier 与论文侧同口径） |
| `data/` | `pdf/` 原文献、`key_pages/` 关键页、`candidates.db`、`raw/*.json` |
| `exports/` | 双格式导出 |
| `dashboard/` | 静态看板（总览 / 因子库 / 复核队列 / 来源论文 / 本轮报告） |
| `docs/yuque/` | 语雀 7 篇公司文档正文归档 |
| `reports/round2_summary.md` | 本轮优化总结报告 |

## 状态定义

| screening_status | 含义 |
|---|---|
| `qualified_candidate` | 通过 schema + 硬门槛，且**有该单因子的可核对实证**，无需人工复核 |
| `needs_human_review` | 通过 schema 与硬门槛，但有复核事项（公式口径待确认 / 模型层指标 / 参数缺失等） |
| `rejected` | 未过硬门槛：缺 IC/ICIR/分层收益等可核对指标（仍留在库里，不进因子字典） |

`evidence_tier`（本轮新增，用于区分"指标属于谁"）：

| 值 | 含义 |
|---|---|
| `single_factor_metric` | 论文给出的该（单）因子的 IC/池化 IC |
| `single_factor_portfolio` | 该指标单独跑策略的组合绩效（如 KDJ/MACD/RSI） |
| `model_level_only` | 只有模型层数字，不能当单因子实证 |

## 首轮结果

75 条来自 5 篇 arXiv A 股论文；schema 通过 75/75；`qualified_candidate` 2、`needs_human_review` 31、`rejected` 42。
分类：特色 22 / 动量反转 14 / 盈利质量 13 / 估值 11 / 成长 6 / 流动性 5 / 低波 4。

## 第二轮结果（券商研报）

11 条来自 慧博「金融工程」分类页公开摘要（**prose 级**，PDF 需登录故未取全文）。
schema 通过 11/11；`needs_human_review` 1、`rejected` 10；证据层级 `model_level_only` 10 / `single_factor_metric` 1。
库合计 **86 条**（高校论文 75 / 券商研报 11）；证据层级 `full_text 75` / `prose_archive 11`。
详见 `reports/round4_broker_direction.md`（含信源实测结论、4 项 practitioner 检查、6 个方向评分）。

## 第五轮结果（自验 + 跟踪线索）

不改因子条数（仍 86 条），做的是**审计自己的记录**：

- **`direction` 与论文自报 IC 符号矛盾 4 条**（规则应为"IC 符号即方向"，之前用名称白名单猜）：`momentum_12_1` −0.029 → negative、`lottery_max` → positive、`reversal_1m` → positive；全库 negative 8 → **6**。
- **`direction_basis` 从 0 → 86 条**：每条写明方向依据（论文自报 IC / 论文未报按构造定义 / 券商摘要定性）。
- **`version_label` 虚标修掉**：P1 有 39 条"论文只给名称"却标 `paper_definition` → 改 `standard_definition_from_name`；现分布 36 / 39 / 11（含券商 `broker_public_abstract`）。
- **46 条周报/月报**（周报 40 / 月报 6）→ `data/raw/tracking_leads.json`，**不进因子主表**，dashboard 单开「跟踪线索」标签页。
- 前提纠正：慧博「金融工程」分类页**只有 11 页 / 200 条**（滚动窗口 5 周），"64 页"不成立。

详见 `reports/round5_selfcheck_and_tracking.md`。

## 口径约定（来自《因子自动化与跨平台适配架构方案》）

- **一条因子只维护一份计算定义**：程序读 `calc_expr`，人读 `formula_versions[].raw_formula`，两者都可追溯到页码/表号。
- **无法证明等价时返回原因，不擅自改写**：若 `normalized_formula` 是按论文特征名转写（论文只列名称、未给公式），
  一律写入 `open_issues` 并强制 `needs_human_review`。
- **模型层 IC ≠ 单因子实证**：`metric_scope` 标记口径，`model_level` 不得升级为 `qualified_candidate`。
- **方向 `direction` 以论文自述的方向为准**：在 `round1_records.py` 里显式声明（不按因子名猜）。跟踪论文的"larger percentile
  代表什么"口径；若某篇论文以打分方向定义（如 `audit_low_volatility = -std(...)`，越大代表越低波动），按原文的方向记录。
