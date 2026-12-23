# review_queue 清理（只读判定 + 一次性结案）

生成时间：2026-12-22（`scripts/close_legacy_reviews.py --apply`）

- 当前 open：**40** 行 / 总 **251** 行；累计已结案 **211** 行（重跑幂等，closed=0）
- 结案分类（按规则，可重叠）：1 已定案 166、2 理由过时 27、3 疑似重复被否证 2、4 待补实证已兑现 50

## 1. 历史遗留：因子已定案（rejected / qualified_candidate）仍挂 open

累计结案 **166** 行 / 87 个因子（其中 1 行是八门跑完后升级的 nret_20）。
理由：因子已有定论（验证器否决或八门通过），人不必再逐条看；
未否决的保留字典记录，只把队列行标 resolved=1。

## 2. 复核理由已过时（写「没有显式公式」，但 std_status 已 ok）

累计结案 **27** 行（其中不属第 1 类的 4 行）。公式已由 normalizer 归一化，
这条理由不再成立，故结案；因子本身仍留在 `needs_human_review` —— 真正的卡点是
八门验证（见下表当前状态）。

| 因子 | std_status | std_in_panel | evidence_tier | 当前卡点 |
|---|---|---|---|---|
| book_to_price | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| sales_to_price | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| earnings_yield | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| dividend_yield | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| roa | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| roe | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| gross_margin | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| net_margin | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| asset_turnover | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| cfo_to_net_income | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| percent_accruals | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| receivables_to_profit | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| working_capital_to_sales | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| sales_growth | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| earnings_growth | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| asset_growth | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| delta_gross_margin | ok | True | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| standardized_earnings_surprise | ok | False | single_factor_metric | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| earnings_variability | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| market_beta | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| debt_to_asset | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| current_ratio | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| momentum_12_1 | ok | True | single_factor_metric | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| reversal_1m | ok | True | single_factor_metric | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| bollinger_zscore | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| ppo | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
| lottery_max | ok | True | single_factor_metric | 八门验证未通过 / 数据字段待补（见 validation_runs） |

## 3. 疑似重复被八门否证（指标向量不同值 → 不是同一个信号）

累计结案 **2** 行。判据：同族两条在同一面板/参数/构造下的八门指标向量
（`rank_ic_mean`, `rank_ic_t`, `net_annualized`, `style_r2`, `retention`, `coverage`）逐位比较，不同值即不重复。

- `mo_mom_6m` vs `mo_mom_3m`：rank_ic -0.007293 ≠ 0.014531
- `mo_mom_12m` vs `mo_mom_3m`：rank_ic -0.030136 ≠ 0.014531

## 4. 复核理由要「补单因子实证 / 按本地 8 门重算」—— 八门已兑现

累计结案 **50** 行。八门是 `screening_status` 的唯一 true source：
这些行的理由要求补单因子 IC / 分层检验 / 按 8 门重算，而它们在 `batch_run_2x` 里已经跑过，
要求已满足，人不必再补。仍未跑八门的（`mo_pe`/`mo_ps`/`mo_pcf` 等 12 行）保持 open。


## 口径

- 只动 `review_queue.resolved`，**不改 screening_status、不改 factor_dict.json**。
- 幂等：只对 `resolved=0` 的行操作，重跑第二遍 closed=0。
- `store.upsert` 只在**插入新因子**时写 `review_queue`，重跑 pipeline 不会把这些行重新打开。
