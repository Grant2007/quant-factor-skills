# A股中低频量化因子发现与筛选 Skills（模块化交付包 v2.5.2）

本目录按功能拆分为 **4 个独立模块**，每个模块均配有专属 `README.md` 说明文档与对应交付文件，方便逐模块审阅与部署。

## 目录结构与模块职责

| 模块目录 | 说明文档 | 交付文件 | 核心职责 |
|---|---|---|---|
| `01_高校论文发现模块/` | `README.md` | `SKILL.md` | 高校/学术五类信源周扫、版本归并、学科匹配与标准化提取流程 |
| `02_券商研报方向模块/` | `README.md` | `SKILL.md` | Phase 1 免费券商研报检索、三维方向推荐、四大实务风险审计 |
| `03_评分体系与标准规范模块/` | `README.md` | `scoring_config.yaml`, `rankings_cache.json`, `factor_schema.json`, `factor_scorer.py` | 60/40 可配置打分、学科百分位、3年加速度、量化人才密度与 18+ 字段 Schema |
| `04_自动化提取校验与入库模块/` | `README.md` | `key_page_extractor.py`, `factor_validator.py`, `factor_store.py` | PDF 关键页提取（降 Token）、硬门槛校验、SQLite 因子级去重与经验记忆 |
| 根目录 | `高校论文与券商因子Skill优化报告.md` | — | 整体优化背景、架构设计、真实样本实测结果与后续计划 |
| `scripts/` | — | `add_dict_factors.py`, `render_digest.py`, `intake_batch.py`, `prepare_pages_bundle.py`, `factor_*.py`, `key_page_extractor.py` | 收尾步骤 + **SKILL 命令可直接执行**（4 个 shim 转发到模块内唯一实现） |
| `config/` | — | `factor_schema.json`, `scoring_config.yaml`, `rankings_cache.json` | SKILL 命令里的 `--schema config/...` 路径真实存在 |
| `factor-db/` | `README.md` | `qfdb/`, `scripts/`, `data/`, `exports/`, `dashboard/`, `docs/`, `reports/` | **可长期留用的因子库**（86 条：高校论文 75 + 券商研报 11）+ 自动化流水线（发现→排序→抓取→压块→入库→看板） |

## 目录可用性修复（v2.5.1）

之前 SKILL.md 里写的命令路径（`scripts/factor_validator.py`、`config/factor_schema.json` 等）在仓库里并不存在。
现在补成可复制的命令：

- `scripts/{factor_validator,factor_store,factor_scorer,key_page_extractor}.py` = 薄 shim，转发到 `04_*/` `03_*/` 里的唯一实现（不复制，避免漂移）。
- `config/` = 指向 `03_评分体系与标准规范模块/` 三份配置的真实副本（`factor_schema.json` / `scoring_config.yaml` / `rankings_cache.json`）。

## 自动化流水线（`factor-db/`，v2.5.2）

```bash
cd factor-db
python scripts/pipeline.py                     # 入库 + 导出（两轮都跑，幂等）
python scripts/pipeline.py --discover          # arXiv 检索 → 摘要打分 → 压块 → 入库 → 导出
python scripts/pipeline.py --broker            # 慧博「金融工程」券商研报 → 长摘要 → 入库 → 导出
python scripts/pipeline.py --harvest --top 8   # 再自动下 PDF + 抽关键页 + 量因子密度
```

降 token 实测：关键页 199,714 → **33,284 字符（-83%）**；重复跑全部 `duplicate`（幂等）。

## v2.5.2 券商研报落库（第二轮）

券商侧信源实测：**慧博「金融工程」分类页**（免费、不登录、整类金工）为主源，详情页接口补长摘要；
东财研报 API 当 PDF 直链候选，但实测东财基本不收金工专题（bigram 相似度最高 0.14）→ 只当可选。
结果：**11 条**券商因子记录，走同一 validator + 同一张表（库合计 86 条：高校论文 75 + 券商研报 11），
证据层级 `prose_archive`（慧博 PDF 需登录）。方向推荐报告见 `factor-db/reports/round4_broker_direction.md`。

## 第五轮：自验口径 + 跟踪线索（因子条数不变，仍 86）

- **`direction` 一律以论文自报 IC 符号为准**（此前用名称白名单猜，`momentum_12_1`/`lottery_max`/`reversal_1m` 三条搞反），
  negative 8 → 6；每条记录新增 **`direction_basis`（86/86 非空）** 写明依据。
- **`version_label` 不再虚标**：论文只给名称的 39 条从此前 `paper_definition` 改为 `standard_definition_from_name`；
  现分布 `paper_definition` 36 / `standard_definition_from_name` 39 / `broker_public_abstract` 11。
- **46 条周报/月报** → `data/raw/tracking_leads.json`（周报 40 / 月报 6），**不进因子主表**，
  dashboard 新增「跟踪线索」标签页。
- 前提纠正：慧博「金融工程」分类页**只有 11 页 / 200 条**（滚动窗口约 5 周），此前说的"64 页"不成立。

详见 `factor-db/reports/round5_selfcheck_and_tracking.md`。

## v2.5 补齐的下游脚本（`scripts/`）

第一轮 SKILL.md 引用了 `add_dict_factors.py --src-type`、`digests/<date>-高校论文.md`、`intake_batch.py`、`prepare_pages_bundle.py`，但仓库未附。本轮已补齐并端到端实跑：

```bash
# 一条命令跑完：validator -> store -> 因子字典 -> 中文日报
python scripts/intake_batch.py --input data/round1_validated.json \
  --db data/candidate_factors.db --dict factor_dict.json \
  --src-type 高校论文 --digest digests/2026-12-17-高校论文.md

# 单独使用
python scripts/add_dict_factors.py --factors x.json --dict factor_dict.json --src-type 高校论文 --dry-run
python scripts/render_digest.py --validated x.json --out digests/2026-12-17-高校论文.md --source-label 高校论文
python scripts/prepare_pages_bundle.py --validated x.json --outdir build/catalog --title "因子目录"
```

口径：`rejected` 不进因子字典（无单因子实证），`needs_human_review` 进字典但带复核原因；同一 (因子名称 + 原始公式) 重复出现时跳过，保留首次记录（幂等）。
