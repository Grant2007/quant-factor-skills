## wq_alpha24

- **分类**：技术/趋势与反转 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha101 ｜ **指纹**：`9ce93ffc8d15ef2f` ｜ **冻结**：2026-12-28T09:22:24Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：100 日均线的 100 日变化率 ≤5% 时取 -(收盘价 − 100 日最低价)，否则取 -(3 日价格变化)：趋势平缓时押注离底部近的股票，趋势明显时押注短期回落。

**定义**：IF(SAFE_DIV(DELTA(MEAN(CLOSE, 100), 100), DELAY(CLOSE, 100)) <= 0.05, -(CLOSE - MIN(CLOSE, 100)), -DELTA(CLOSE, 3))

**公式**

```
IF(SAFE_DIV(DELTA(MEAN(CLOSE, 100), 100), DELAY(CLOSE, 100)) <= 0.05, -(CLOSE - MIN(CLOSE, 100)), -DELTA(CLOSE, 3))
```

- 标准化（ASCII）：`IF(SAFE_DIV(DELTA(MEAN(CLOSE, 100), 100), DELAY(CLOSE, 100)) <= 0.05, -(CLOSE - MIN(CLOSE, 100)), -DELTA(CLOSE, 3))`（ok，面板可得：True）

- 字段：close

- 原始式：`IF(SAFE_DIV(DELTA(MEAN(CLOSE, 100), 100), DELAY(CLOSE, 100)) <= 0.05, -(CLOSE - MIN(CLOSE, 100)), -DELTA(CLOSE, 3))`
- 出处：Alpha101 公式表（alpha24）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_35_a101（20 日口径，本地独立重算）: rank_ic=0.056422, t=10.2618, net_annual=0.071193, coverage=0.999231

**血缘**：公开因子库《Kakushadze (2016)《101 Formulaic Alphas》/ 本地实现 libraries/alpha101》（Kakushadze (arXiv:1601.00991)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/1601.00991

**冻结文件**：`factors/wq_alpha24.json` ｜ **记录 sha**：`3515304e28466d6d`

**待解决**：
- 公式来源为 Alpha101 公开论文，本地实现已与编译器公式逐位核对（秩相关 1.0000）

