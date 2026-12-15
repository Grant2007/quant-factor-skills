# A股中低频量化因子发现与筛选 Skills（模块化交付包 v2.4）

本目录按功能拆分为 **4 个独立模块**，每个模块均配有专属 `README.md` 说明文档与对应交付文件，方便逐模块审阅与部署。

## 目录结构与模块职责

| 模块目录 | 说明文档 | 交付文件 | 核心职责 |
|---|---|---|---|
| `01_高校论文发现模块/` | `README.md` | `SKILL.md` | 高校/学术五类信源周扫、版本归并、学科匹配与标准化提取流程 |
| `02_券商研报方向模块/` | `README.md` | `SKILL.md` | Phase 1 免费券商研报检索、三维方向推荐、四大实务风险审计 |
| `03_评分体系与标准规范模块/` | `README.md` | `scoring_config.yaml`, `rankings_cache.json`, `factor_schema.json`, `factor_scorer.py` | 60/40 可配置打分、学科百分位、3年加速度、量化人才密度与 18+ 字段 Schema |
| `04_自动化提取校验与入库模块/` | `README.md` | `key_page_extractor.py`, `factor_validator.py`, `factor_store.py` | PDF 关键页提取（降 Token）、硬门槛校验、SQLite 因子级去重与经验记忆 |
| 根目录 | `高校论文与券商因子Skill优化报告.md` | — | 整体优化背景、架构设计、真实样本实测结果与后续计划 |
