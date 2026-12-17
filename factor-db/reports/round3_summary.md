# 因子抓取流水线优化报告 · 第三轮（自动化 + 降 token + 入库并库）

> 日期：2026-12-17　执行：Hermes Agent　仓库：`https://github.com/Grant2007/quant-factor-skills`
> 上一轮报告：`factor-db/reports/round2_summary.md`

---

## 一、做了什么（按用户要求逐项说清）

### 1. 因子库已并入同一个仓库并推上 GitHub

| 项 | 值 |
|---|---|
| 仓库 | `https://github.com/Grant2007/quant-factor-skills`（branch `main`） |
| 本地路径 | `C:\QuantResearch\qfs\factor-db\`（= 仓库内）；`C:\QuantResearch\factor-db` 已改为指向它的 Junction，两个入口是同一份 |
| commit | 见文末「提交记录」 |
| 里面放了啥 | `qfdb/`（记录器/存储/校验/导出/看板数据）、`scripts/`（流水线 8 个脚本）、`data/`（候选、PDF 关键页、SQLite 库、triage/blocks 产物）、`exports/`（因子字典 CSV + FactorLab JSON）、`dashboard/`（静态看板）、`docs/yuque/`（语雀 7 篇公司文档归档）、`reports/` |
| 入库数据 | 75 条因子记录（5 篇 arXiv A 股论文），status 2 / 31 / 42 |
| 是否含 PDF | **不含**（`data/pdf/` 已 gitignore，共 9.8MB）；脚本可重下，`data/key_pages/` 的关键页 md 已入库 |
| 备注 | `factor-db/README.md` 写明了路径、跑法、状态定义；根 `README.md` 增加了 `factor-db/` 与 `config/` 的说明；push 用你 Windows 凭证管理器里已有的 GitHub 凭据（`git config --global credential.helper wincred`），未新增凭据 |

### 2. Skills 进一步优化（v2.4.0 → v2.5.1）

修的是一类真问题：**SKILL.md 里写的命令在仓库里跑不起来**。

| 修的东西 | 之前 | 现在 |
|---|---|---|
| `scripts/factor_validator.py` 等 4 个命令 | 不存在（真身在 `04_*/` 里） | 加了 4 个 shim（转发到唯一实现，不复制代码，避免两份漂移） |
| `config/factor_schema.json` / `scoring_config.yaml` / `rankings_cache.json` | 不存在 | 真实存在（副本，SKILL 命令可直接复制执行） |
| 自动化流水线 | 全手动 | `factor-db/scripts/pipeline.py` 一条命令串起 6 步 |
| 读论文的 token 成本 | 读整篇关键页 | 只读「因子定义块」，**199,714 → 33,284 字符（-83%）** |

验证：SKILL 01/02 引用的 **25 个脚本/配置路径现在 100% 真实存在**（之前 5 处缺失 + 3 个 config 缺失）。

### 3. 自动化 + 降 token（核心思想落地为 4 个新脚本）

| 脚本 | 替代掉的人工 | 实测 |
|---|---|---|
| `auto_triage.py` | 人读 27 条摘要、凭感觉挑 5 篇 | 摘要打分 → `data/raw/triage.json`；枚举句式 +6、方法论句式 -4 |
| `auto_harvest.py` | 手动下 PDF、手动跑 extractor、手动判断哪篇有因子表 | 自动下 PDF + 关键页 + 算「因子密度」；`--skip-existing` 不重复下 |
| `extract_candidate_blocks.py` | 读整篇关键页（10-45KB/篇） | 只抽表格/公式/逗号清单块 → 0.4-13KB/篇，**-83%** |
| `pipeline.py` | 记 6 条命令、按顺序敲 | 一条命令；幂等（重跑 75 条全 duplicate） |

一个具体的正确性证据：`auto_harvest.py` 的密度分把 LEXICON（真有 11 个带定义的描述符）排第 1（53 分），
而纯方法论论文 listwise learn-to-rank 被压到第 5（20 分）——这条排序以前是靠人肉判断的。

---

## 二、做了哪些测试

| # | 测试 | 结果 |
|---|---|---|
| 1 | ad-hoc 验证脚本 15 项（非测试套件，仓库没有测试套件） | **15/15 PASS** |
| ├ | SKILL 引用路径可解析 | 25/25 存在 |
| ├ | 4 个 shim 指向 canonical 实现 | 通过 |
| ├ | 根目录执行 README 里的 validator 命令 | exit 0 |
| ├ | factor-db 无硬编码 `C:\` 路径（可移植） | 通过 |
| ├ | `pipeline.py` exit 0 且幂等 | 75 duplicate / 0 inserted |
| ├ | triage 27 条 + harvest 密度分 + blocks 压缩 ≥70% | 83% |
| └ | 数据未被重构破坏 | 75 条、2/31/42 不变 |
| 2 | 端到端实跑 `pipeline.py`（两次） | 均 `PIPELINE OK` |
| 3 | dashboard（file:// 打开） | 75 行 / 4 页签 / 0 JS 错误（上一轮目视 + console 验过，本轮数据未变） |
| 4 | `intake_batch.py` + `add_dict_factors.py` 幂等 | 第二次「新增 0 / 重复跳过 33 / 状态不符 42」 |

---

## 三、记录是否保存

| 记录 | 位置 | 是否进 git |
|---|---|---|
| 因子库 SQLite | `factor-db/data/candidates.db` | ✅ |
| 75 条校验后记录 | `factor-db/data/raw/round1_validated.json` | ✅ |
| 自动排序结果 | `factor-db/data/raw/triage.json` + `.md` | ✅ |
| 抓取计划 + 密度分 | `factor-db/data/raw/harvest_plan.json` | ✅ |
| 定义块 + 压缩报告 | `factor-db/data/raw/blocks/` + `blocks_report.json` | ✅ |
| 关键页文本 | `factor-db/data/key_pages/*.md` | ✅ |
| PDF 原文 | `factor-db/data/pdf/*.pdf` (9.8MB) | ❌（gitignore，可重下） |
| 导出 CSV / FactorLab | `factor-db/exports/` | ✅ |
| 看板 | `factor-db/dashboard/` | ✅ |
| 语雀 7 篇归档 | `factor-db/docs/yuque/` | ✅ |
| 本轮报告 | `factor-db/reports/round3_summary.md` | ✅ |

---

## 四、需要你拍板的（逐项）

1. **PDF 要不要进 git？** 现在 8 篇 PDF 共 9.8MB 已 gitignore（可重下）。仓库目前很小，塞进去也才 10MB；
   若你希望 clone 下来就能离线复读原文，我改成提交。
2. **券商研报侧（02 模块）这轮还没跑。** 要不要下一轮专门跑一次券商研报（新浪/东财/发现报告）？
   需要你告诉我优先信源，或授权我用某个免费源。
3. **65/75 条只有模型层指标**（`evidence_level=model_layer`），核心里「qualified」只有 2 条。
   要不要我用 `agentmatrix-research` 里的 A 股面板数据，补跑单因子 IC 回测把证据升一级？
   这是唯一能把合格候选从 2 条拉高的事。
4. **公式口径待确认**：27 条基础特征 + 11 条 LEXICON 描述符的公式是按论文「特征名」转写的通用定义
   （论文只列名字没给公式），已在 `open_issues` 逐条标注。是否按崔晗鸣的口径再复核一遍？
5. **`direction` 有 7 条标为 negative**（reversal_1m / lottery_max / percent_accruals / asset_growth /
   earnings_variability 等），是我按论文自述方向填的，不是你确认过的。要不要你扫一眼？

---

## 提交记录

- `factor-db` 并入 `quant-factor-skills`：`v2.5.1: add factor-db (75 factors) + automation pipeline + SKILL/config path fixes`
- 上一轮（脚本补齐）：`cf23030`
