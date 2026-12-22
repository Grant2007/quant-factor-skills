# review_queue 清理（只读判定 + 一次性结案）

生成时间：2026-12-22（`scripts/close_legacy_reviews.py --apply`）

- 当前 open：**86** 行；累计已结案 **183** 行（重跑幂等，closed=0）

## 1. 历史遗留：验证器已否决（screening=rejected）仍挂 open

累计结案 **156** 行 / 80 个因子。
理由：这些因子已被 validator 硬门槛否决（缺可核对指标），人不必再逐条看；
保留字典记录（`dict_tier=dictionary_only`，宽进口径），只把队列行标 resolved=1。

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
| delta_gross_margin | ok | False | model_level_only | 八门验证未通过 / 数据字段待补（见 validation_runs） |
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

## 口径

- 只动 `review_queue.resolved`，**不改 screening_status、不改 factor_dict.json**。
- 幂等：只对 `resolved=0` 的行操作，重跑第二遍 closed=0。
- `store.upsert` 只在**插入新因子**时写 `review_queue`，重跑 pipeline 不会把这些行重新打开。
