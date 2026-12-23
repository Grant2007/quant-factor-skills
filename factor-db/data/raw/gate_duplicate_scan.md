# 八门实测重复扫描（验证器确认的等价因子）

数据源：`C:\QuantResearch\am-upstream\runtime\l2\batch_run_25\batch_summary.csv`（41 条）只读，不改任何库/字典。
判据：指标向量逐位同值（同一面板 / 同一参数 / 同一构造）⇒ 在这份数据上是同一个信号。
**只证明「我们数据上等价」，不证明原文公式等价** —— 请照 calc_expr 人工确认。

## 一、重复组（3 组，覆盖 6 条）

| 组 | 因子 | 结论 | 指标（rank_ic / t / net） | 同时失败的八门 |
|---|---|---|---|---|
| 2 条 | `dw_candle_five_price_proxy`、`kplus_20` | rejected | 0.002688976535 / 0.4598243811 / -0.02089714888 | rank_ic;cost_adjusted_return;parameter_perturbation |
| 2 条 | `mo_return`、`reversal_1m` | rejected | 0.009344807006 / 1.290002566 / -0.07088843318 | rank_ic;cost_adjusted_return |
| 2 条 | `mo_turnover`、`turnover_20` | rejected | 0.04879960201 / 5.218872682 / -0.09043831331 | residual_ic;cost_adjusted_return |

## 二、各组的两条公式（写法差异 or 实现巧合）

### dw_candle_five_price_proxy vs kplus_20

- `dw_candle_five_price_proxy`（`needs_human_review`）
  - calc_expr: `KPLUS = [(2*C_t - H_t - L_t) - (O_t - C_{t-1})] / C_{t-1}; 月度因子 = neutralize_mv( mean_20d(KPLUS) )`
  - std_formula: `KPLUS = [(2*C_t - H_t - L_t) - (O_t - C_{t-1})] / C_{t-1}; 月度因子 = neutralize_mv( mean_20d(KPLUS) )`
  - std_fields: `['close', 'high', 'low', 'open', 'prev_close']`
- `kplus_20`（`rejected`）
  - calc_expr: `MEAN((2 * close - high - low) / prev_close - (open / prev_close - 1), 20)`
  - std_formula: `MEAN((2 * close - high - low) / prev_close - (open / prev_close - 1), 20)`
  - std_fields: `['close', 'open', 'high', 'low', 'prev_close']`

### mo_return vs reversal_1m

- `mo_return`（`needs_human_review`）
  - calc_expr: `月内累计收益率（剔除<10交易日的股票月）`
  - std_formula: `monthly_cum_return(drop months with <10 trading days)`
  - std_fields: `['close']`
- `reversal_1m`（`needs_human_review`）
  - calc_expr: `REV1M = -(股价_t / 股价_{t-21} - 1)`
  - std_formula: `REV1M = -(close_t / close_{t-21} - 1)`
  - std_fields: `['close']`

### mo_turnover vs turnover_20

- `mo_turnover`（`needs_human_review`）
  - calc_expr: `月度平均换手率`
  - std_formula: `monthly_meanturnover_rate`
  - std_fields: `['turnover_rate']`
- `turnover_20`（`needs_human_review`）
  - calc_expr: `MEAN(turnover_rate, 20)`
  - std_formula: `MEAN(turnover_rate, 20)`
  - std_fields: `['turnover_rate']`

## 三、能直接结案的「疑似重复」待办

五条判定里第 5 条（不与既有重复）是人工卡点（`review_triage.py` 的 F 类）。下面这些组已经被验证器判成同值，可人工确认后按结案动作处理：

- `mo_return`、`reversal_1m` → ['needs_human_review', 'needs_human_review']
- `mo_turnover`、`turnover_20` → ['needs_human_review', 'needs_human_review']
- `dw_candle_five_price_proxy`、`kplus_20` → ['needs_human_review', 'rejected']

## 四、口径提醒

- 用指标向量分组只是**必要条件**：同一份数据 + 同一参数 + 同一构造下，两条不同因子也可能撞出同值
  （例如互为相反数但八门取了各自训练段方向）。所以本报告的结论是「值得人工确认的重复」，不是自动判定。
- 已知的相反数情形：`mo_return` 的 `direction_used=negative`、`reversal_1m` 的 `direction_used=positive`，
  两者训练段 IC 恰好一正一负（±0.01906），八门按绝对值取方向后指标相同 —— 这是**同一条公式的符号写法差异**，
  不是巧合，所以仍算重复（二者都从「月内收益」出发，只差一个负号 + `剔除<10交易日` 的筛选口径）。

