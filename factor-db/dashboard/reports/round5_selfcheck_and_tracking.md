# 第五轮：自验两处口径错误 + 跟踪线索入档

> 本轮不新增因子条数（仍 86 条），做的是**审计自己的记录**和**把 46 条周报/月报单独归档**。
> 结论一句话：抓到 2 类真实口径错误并已修，抓到 1 个被我自己写错的前提（慧博 64 页）。

## 1. 前提纠正：慧博「金融工程」分类页没有 64 页，只有 11 页

上一轮报告里我说"拉满 64 页"，实测不成立。

| 探测 | 结果 |
|---|---|
| `microns_18_0..10.html` | 每页 20 条，**第 10 页有货、第 11 页起 0 条** |
| 全量 | **200 条**，日期 `2026-11-11` ~ `2026-12-17`（约 **5 周**） |
| 性质 | 分类页是**滚动窗口**，不保留历史；url 里的页码 64 是模板最大值，不是有效页数 |

所以"拉到 64 页"这个目标本身不成立；**现有 200 条已经等于该窗口的全量**，没有更多可翻。
→ 想扩样本只能换维度（换分类、换日期段、或登录拿 PDF），不是"多翻几页"。

## 2. 自验一：`direction` 与论文自报的 IC 符号矛盾（4 条修掉）

规则本该是：**论文报了某因子 IC，IC 符号就是方向**。实际上一轮我用的是"按名字猜"的 `NEGATIVE_NAMES` 白名单，
和论文 §3.3 自己给出的池化 IC 符号打对不上。逐条复核 86 条后定位到 4 条：

实际被改动的记录共 **4 条**（与 `3465284` 的 CSV 逐行 diff 得出）：

| 因子 | 论文 §3.3 池化 IC | 原 `direction` | 改为 |
|---|---|---|---|
| `momentum_12_1` | **−0.029** | positive | **negative** |
| `lottery_max` | +0.08 | negative | **positive** |
| `reversal_1m` | +0.08 | negative | **positive** |
| `inter_mom_sue` | +0.022 | negative | **positive** |

（`standardized_earnings_surprise` +0.007 本来就是 positive，只是作为对照一并核了，未改动。）

论文原文（`data/key_pages/_full_2607.txt`）：「Signs are not imposed from the sources … the window-level
IC screen orients … exactly as it does base characteristics」——**符号由 IC 决定，不是由文献先验决定**。
这条一改，全库 negative 从 8 条降为 **6 条**（`percent_accruals` / `asset_growth` / `earnings_variability` /
`momentum_12_1` / `inter_max_strev` / `price_to_sales_ttm`）。

另外把 `price_to_sales_ttm` 的自相矛盾文本修了：`calc_expr` 原来写着"取倒数作正向打分"，但 `direction` 是
negative、公式是 `PS = MV/REV_TTM`（PS 越小越便宜）→ 文本与方向对不上，已统一为"直接用 PS 打分则取负"。

## 3. 自验二：每条记录都补上 `direction_basis`（86/86，之前 0 条）

"方向"这种带判断的字段，没有依据就是不可复核的。现在每条都写明依据，分三类：

| 依据 | 条数 | 原文措辞 |
|---|---|---|
| 论文自报 IC 符号 | 6 | "论文自报 pooled IC = −0.029 → negative" |
| 论文未报该因子 IC（按构造定义/文献约定） | 69 | "论文未报告该因子 IC；方向按构造定义记为正向（得分越高越优，待原文核实）" |
| 券商公开摘要（定性 / 自报 RankIC） | 11 | "摘要自报 RankIC 0.093/0.061/0.063（均为正）→ 正向" |

（6 + 69 + 11 = 86；券商侧只有 `dividend_yield_rankic` 带 RankIC 数值，其余 10 条为摘要定性措辞。）

自验脚本里的硬断言：**凡是有 `ic_mean` 的记录，`direction` 必须等于 IC 符号** → 0 条 mismatch。

## 4. 自验三：`version_label` 口径（39 条原来虚标 `paper_definition`）

`formula_versions[0].version_label` 上一轮 75 条论文记录**全标 `paper_definition`**。
但 P1（Quantum Kernels）有 39 条属于"论文只列示特征名、未给公式"，写成 `paper_definition` 是**虚标**。
已改：

| version_label | 条数 | 含义 |
|---|---|---|
| `paper_definition` | 36 | 论文正文有公式 |
| `standard_definition_from_name` | 39 | 论文只给名称，按标准定义转写 |
| `broker_public_abstract` | 11 | 券商公开摘要里的公式 |

## 5. 新增：46 条周报/月报 → `tracking_leads.json`（不进因子主表）

券商"因子跟踪周报"不给公式、不给单因子 IC，只给"本周哪个因子好"的**当期数值**，属于**市场状态观测**而非因子定义。
硬塞进 86 条因子表会稀释口径，所以单列一张表、dashboard 单开一个「跟踪线索」标签页：

| 项 | 值 |
|---|---|
| 条数 | **46**（周报 40 / 月报 6） |
| 命中因子词汇 | 45 / 46 条（如"估值""动量""反转""拥挤度"） |
| 带数值观测 | 12 条（如"中证1000 增强年内超额 19.47%""上证指数周涨 0.29%"） |
| 字段 | date / org / title / report_type / pages / url / factor_vocab / metric_quotes / abstract |

`pipeline.py` 已把 `broker_tracking.py` 纳入默认步骤 → 一键重跑仍然幂等。

## 6. 验收（ad-hoc，仓库无测试套件）

`hermes-verify-round5.py`（`%TEMP%` 下，`hermes-verify-` 前缀）**30/30 PASS**，关键项：

- `direction` 与所有自报 IC 符号一致：**0 mismatch**
- `direction_basis` 非空：**86/86**；有 IC 的记录其依据必须引用 IC
- P1 四条方向 = `{momentum_12_1: negative, …}`（按论文符号）
- `version_label` 三类桶齐、P1 名称条目不再虚标 `paper_definition`
- 跟踪线索 46 条、全为周报/月报、URL 全在 hibor、未混进因子主表（券商因子仍 11 条）
- `pipeline` exit 0、幂等（86 条不变）、`harvest_runs` 仍 2 条不增长、**dashboard 字节稳定**
- `app.js` 调用的 `renderTracking()` **确有定义**（上一轮遗留的未定义函数会导致 JS 报错）
- 浏览器实测：跟踪线索页 46 行 + 7 张 KPI，**0 JS 错误**

> 本轮首次跑验收时 3 条 FAIL 是**我断言写错**（`broker_candidates.json` 按设计只存筛后 88 条、`version_label`
> 本来就该有第三桶），已改断言后复跑 30/30。
