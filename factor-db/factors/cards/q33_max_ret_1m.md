## q33_max_ret_1m

- **分类**：技术/极端收益 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：quant_api_33 ｜ **指纹**：`4312ab404d0076b2` ｜ **冻结**：2026-12-28T08:52:03Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：近 21 个交易日里最大的单日涨幅：近一月出过极端大涨的股票（彩票效应），未来 20 日偏弱。

**定义**：MAX(CLOSE / DELAY(CLOSE, 1) - 1, 21)

**公式**

```
MAX(CLOSE / DELAY(CLOSE, 1) - 1, 21)
```

- 标准化（ASCII）：`MAX(CLOSE / DELAY(CLOSE, 1) - 1, 21)`（ok，面板可得：True）

- 字段：close

- 原始式：`MAX(CLOSE / DELAY(CLOSE, 1) - 1, 21)`
- 出处：因子清单（q33_max_ret_1m）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_36_libs（20 日口径，本地独立重算）: rank_ic=0.094974, t=12.3075, net_annual=0.103344, coverage=0.994382

**血缘**：公开因子库《公开量化 API 因子清单 quant_api_33 / 本地实现 libraries/quant_api_33》（公开量化 API 因子清单，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/q33_max_ret_1m.json` ｜ **记录 sha**：`2ccd311de122ccd5`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式逐位对账（秩相关 0.999~1.000）

