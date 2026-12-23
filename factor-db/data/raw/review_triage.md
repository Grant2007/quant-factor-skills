# 人工复核分诊（只读，确定性规则）

待复核因子：**51** 条（screening_status=needs_human_review，占字典 135 条的 38%）
review_queue 未结案行：87 行 / 45 条因子
其中真·待复核：87 行；历史遗留（已 rejected 仍挂 open）：0 行 / 0 条因子

## 主动作分布

| 主动作 | 条数 | 机器可代做 |
|---|---|---|
| 实证仅模型层 | 22 | 是 |
| 公式缺失 | 15 | 否 |
| 其他 | 9 | 否 |
| 参数不明 | 3 | 否 |
| 疑似重复 | 2 | 否 |

机器可代做：22 条；必须人工：29 条

**理由可能已过时**（公式已补齐 / 全文已拿到 / 面板已可算）：31 条 —— 这些可以直接复核结案

## 复核标准（五条判定）

| 检查项 | 通过条件 | 谁来判 |
|---|---|---|
| 1 公式可复现 | `std_status=ok` 且 `calc_expr` 非占位 | 机器（`normalize_calc_expr.py`）|
| 2 真人可算 | `std_in_panel=true`（字段全在 20 列面板）| 机器（`std_fields` 逐个查面板列）|
| 3 证据等级 | `evidence_level=full_text`（不是 prose 摘要）| 人工看原文 |
| 4 单因子实证 | 八门 `rank_ic` + `residual_ic` 通过 | 机器（`build_gate_inputs_from_panel.py`）|
| 5 不与既有重复 | 不与同族因子表达式等价 | 人工（`open_issues` 里 F 类）|

**升级路径**：`needs_human_review` → 1+2+4 过 → `qualified_candidate`；1+2 过但 4 不过 → `reference_only`（留档不入策略池）；1 或 2 不过 → 退回 `rejected`。

**结案动作**：改 `screening_status` 后跑 `score_dict.py --sync-db` → `freeze_factors.py` → `export_all.py`，并把 `review_queue.resolved` 置 1。

优先级：{'P1': 23, 'P2': 20, 'P3': 8}

## 建议执行顺序

### P1（23 条）

| 因子 | 主动作 | 机器 | 阻塞 | 门槛 |
|---|---|---|---|---|
| amihud_20 | 其他 | 否 | Z | 人工给结论 |
| amplitude_20 | 其他 | 否 | Z | 人工给结论 |
| dividend_yield_rankic | 公式缺失 | 否 | A+B | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| dw_candle_five_price_proxy | 公式缺失 | 否 | A+B | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| dw_gtr | 公式缺失 | 否 | A+B | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| dw_momentum_volume_adjusted | 公式缺失 | 否 | A+B | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| dw_rpv | 公式缺失 | 否 | A+B | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| dw_utd | 公式缺失 | 否 | A+B | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| hibor_8865bfb1 | 公式缺失 | 否 | A+B | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| hibor_d6d7fee4 | 公式缺失 | 否 | A+B | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| intraday_rev_20 | 其他 | 否 | Z | 人工给结论 |
| ivol_60_mkt | 其他 | 否 | Z | 人工给结论 |
| kdj | 参数不明 | 否 | E | 参数写入 formula_versions 或 open_issues 注销 |
| macd | 参数不明 | 否 | E | 参数写入 formula_versions 或 open_issues 注销 |
| rsi | 参数不明 | 否 | E | 参数写入 formula_versions 或 open_issues 注销 |
| turnover_20 | 其他 | 否 | Z | 人工给结论 |
| turnover_change | 其他 | 否 | Z | 人工给结论 |
| turnover_vol_60 | 其他 | 否 | Z | 人工给结论 |
| mo_log_mcap | 实证仅模型层 | 是 | C | residual_ic 通过即可升级；否则按验证结果降级 |
| mo_pb | 实证仅模型层 | 是 | C | residual_ic 通过即可升级；否则按验证结果降级 |
| mo_pcf | 实证仅模型层 | 是 | C | residual_ic 通过即可升级；否则按验证结果降级 |
| mo_pe | 实证仅模型层 | 是 | C | residual_ic 通过即可升级；否则按验证结果降级 |
| mo_ps | 实证仅模型层 | 是 | C | residual_ic 通过即可升级；否则按验证结果降级 |

### P2（20 条）

| 因子 | 主动作 | 机器 | 阻塞 | 门槛 |
|---|---|---|---|---|
| hibor_6cebfdfe | 公式缺失 | 否 | A+B | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| hibor_924f158e | 公式缺失 | 否 | A+B | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| hibor_ad6e2bdf | 公式缺失 | 否 | A+B | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| inter_max_strev | 其他 | 否 | Z | 人工给结论 |
| inter_mom_sue | 其他 | 否 | Z | 人工给结论 |
| lottery_max | 公式缺失 | 否 | A | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| momentum_12_1 | 公式缺失 | 否 | A | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| reversal_1m | 公式缺失 | 否 | A | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| standardized_earnings_surprise | 公式缺失 | 否 | A | std_status 从 unmapped/partial 变 ok，且 calc_expr 不再是占位 |
| lex_momentum | 实证仅模型层 | 是 | C+D | residual_ic 通过即可升级；否则按验证结果降级 |
| lex_price_volume_confirmation | 实证仅模型层 | 是 | C+D | residual_ic 通过即可升级；否则按验证结果降级 |
| lex_range_position | 实证仅模型层 | 是 | C+D | residual_ic 通过即可升级；否则按验证结果降级 |
| lex_realized_vol | 实证仅模型层 | 是 | C+D | residual_ic 通过即可升级；否则按验证结果降级 |
| lex_relative_volume | 实证仅模型层 | 是 | C+D | residual_ic 通过即可升级；否则按验证结果降级 |
| lex_return_balance | 实证仅模型层 | 是 | C+D | residual_ic 通过即可升级；否则按验证结果降级 |
| lex_trend_slope | 实证仅模型层 | 是 | C+D | residual_ic 通过即可升级；否则按验证结果降级 |
| lex_trend_strength | 实证仅模型层 | 是 | C+D | residual_ic 通过即可升级；否则按验证结果降级 |
| lex_updown_balance | 实证仅模型层 | 是 | C+D | residual_ic 通过即可升级；否则按验证结果降级 |
| lex_volume_trend | 实证仅模型层 | 是 | C+D | residual_ic 通过即可升级；否则按验证结果降级 |
| lex_volume_variability | 实证仅模型层 | 是 | C+D | residual_ic 通过即可升级；否则按验证结果降级 |

### P3（8 条）

| 因子 | 主动作 | 机器 | 阻塞 | 门槛 |
|---|---|---|---|---|
| mo_mom_12m | 疑似重复 | 否 | C+F | 同族重复则标 reference_only，否则留 candidate |
| mo_mom_6m | 疑似重复 | 否 | C+F | 同族重复则标 reference_only，否则留 candidate |
| mo_mom_3m | 实证仅模型层 | 是 | C | residual_ic 通过即可升级；否则按验证结果降级 |
| mo_np_margin | 实证仅模型层 | 是 | C | residual_ic 通过即可升级；否则按验证结果降级 |
| mo_return | 实证仅模型层 | 是 | C | residual_ic 通过即可升级；否则按验证结果降级 |
| mo_roe | 实证仅模型层 | 是 | C | residual_ic 通过即可升级；否则按验证结果降级 |
| mo_turnover | 实证仅模型层 | 是 | C | residual_ic 通过即可升级；否则按验证结果降级 |
| mo_volatility | 实证仅模型层 | 是 | C | residual_ic 通过即可升级；否则按验证结果降级 |

## 历史遗留结案建议

0 行 open 落在 **已 rejected** 的 0 条因子上（验证器自动否决，人不必再看）。建议在复核流程第 0 步批量标 resolved=1，理由「auto-rejected by validator」。

