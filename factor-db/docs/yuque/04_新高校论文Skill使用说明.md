💡 快速上手
新高校论文Skill使用说明
分享
编辑
新高校论文Skill使用说明
# 高校论文 Skill 使用说明
**使用说明与动态学科优先级｜版本 2.4（优化升级版）**
这份 Skill 用来系统发现、核验和筛选与股票因子、横截面收益预测、实证资产定价及 A 股相关的大学与学术研究。它规定“怎么找、怎么核验、怎么评估、怎么标准化提取”，重点面向 A 股中低频因子库建设。
> **核心原则**：**因子自身质量优先于学校名气。** 原体系以 QS 综合排名为主，现已升级为“可复现与可复用性（60%）+ 因子内在质量与机构生态（40%）”的多维可配置模型，其中机构/学科生态仅占 **6%**，且严格采用同口径学科百分位与近 3 年发展加速度。
> **现行口径**：合格论文提取的因子须通过 18+ 字段 Schema 校验与“具体公式 + 可核对 IC/ICIR 或分层收益”硬门槛，再进入候选因子库与「因子字典」（`因子字典_候选.csv`）。
## 1. Skill 与自动化脚本的分工
- `university-paper-discovery`：负责五类学术信源检索、版本归并、学科匹配、证据核验与中文日报归档。
- 自动化脚本（`scripts/`）：
- `key_page_extractor.py`：计算 PDF SHA-256 指纹并定位公式/IC 关键页，大幅节省 AI Token；
- `factor_scorer.py`：读取 `scoring_config.yaml` 与 `rankings_cache.json` 自动打分；
- `factor_validator.py`：校验 18+ 必填字段并拦截不合格/高频条目；
- `factor_store.py`：SQLite 因子级去重与 `exploration_memory` 失败经验查询。
## 2. 检索与提取流程
- **01｜界定范围与双语词表**：按“主题词 × 因子类别 × 市场”组合检索，每周一北京时间 09:00 扫描（至少重叠 72 小时）。
- **02｜五类信源全覆盖**：① arXiv（按提交日全量）；② SSRN 及聚合页；③ NBER 与 RePEc/IDEAS；④ 顶刊与会议（JF/JFE/RFS/MS/JoE/AI顶会）；⑤ 中文高校与公开源。判“无新增”前必须逐类登记。
- **03｜先查记忆与关键页提取**：入库前先查 `exploration_memory` 与本地因子库避坑；下载开放 PDF 后先跑 `key_page_extractor.py` 提取关键页再交由 AI 解析。
- **04｜标准化提取与多重检验审计**：保留原文公式与标准化公式（多版本分别记录），并审计试验次数、$t$ 统计量与多重检验校正（López de Prado DSR / Harvey-Liu-Zhu）及信号自相关性（Qlib 标准）。
- **05｜校验、去重与归档发布**：运行 `factor_validator.py` 与 `factor_store.py`，同步至 `add_dict_factors.py --src-type 高校论文`，生成 `digests/<YYYY-MM-DD>-高校论文.md/.pdf` 并推送 `factor-catalog`。
## 3. 学科排名与动态生态规则（替代原 QS 综合排名）
1. **统一同口径学科百分位**：按论文主题路由至 `QS Mathematics / Statistics`（金融工程/量化/概率）、`QS CS & IS`（AI/机器学习因子）或 `QS Accounting & Finance / Economics`（实证资产定价），按榜内百分位映射，**禁止将 30 所的小众专榜与 500 所的全球榜直接混比**。
2. **近 3 年发展加速度 + 量化人才密度**：在机构生态分中，发展加速度占 **35%**（近 3 年排名跃升快的黑马高校可反超停滞老牌名校）、量化校友与人才密度占 **25%**、开源复现文化占 **15%**、学科静态基准占 **25%**。
3. **缺失不惩罚原则**：主学科未开设时按相邻定量学科 × `0.85` 回退；完全未收录或新论文零引用时**绝不打 0 分**，标为 `insufficient_evidence` 并按其余已核实维度归一化。
## 4. 筛选分级与可调整参数
- **分级阈值（`scoring_config.yaml` 可调）**：A ≥ 80（优先复现）、B 65–79（合格候选）、C 45–64（参考留存）、D < 45（不入库）。
- **人工确认队列（`needs_human_review`）**：仅摘要可访问、多版本公式取舍、纯海外市场实证待迁移、或变量高度重合的疑似变体，均自动标出供人工拍板。
​
若有收获，就点个赞吧

陈鑫昊

12-15 15:12

10

0
正文
Ctrl + B粗体
回复
1169字
关于语雀使用帮助数据安全服务协议
English
AI_Lab
投资知识库
搜索
Ctrl + J
首页
目录
实习生工作墙
何芮莹
陈鑫昊
自动化抓取因子skills的优化（day1,gemini）自动化抓取因子skills的优…
配置文件与自动化开发脚本说明配置文件与自动化开…
新高校论文Skill使用说明新高校论文Skill使用…
新证券公司因子Skill使用说明新证券公司因子Skill…
university-paper-discovery_SKILLuniversity-paper-disc…
securities-factor-direction_SKILLsecurities-factor-direc…
王宇昊
崔晗鸣
周世辉
蔡卓瑞
丁羽
郭盈含
王子成
叶泓毅
陈奕轩
SKILLS的测评和反馈
钟铭扬
徐毅杰
沈伟杰
翟天嘉
陈明