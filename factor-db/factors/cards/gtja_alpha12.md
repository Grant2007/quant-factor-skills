## gtja_alpha12

- **分类**：技术/均价偏离 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：gtja191_alpha ｜ **指纹**：`c3a44c0fae34c33c` ｜ **冻结**：2026-12-28T09:22:24Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：开盘价相对 10 日均价的偏离度排序，乘以收盘价与当日均价（VWAP）距离排序的负值：开盘偏离大、且收盘贴近均价的股票更优。

**定义**：RANK(OPEN - MEAN(TOTAL_TURNOVER / VOLUME, 10)) * (-1 * RANK(ABS(CLOSE - TOTAL_TURNOVER / VOLUME)))

**公式**

```
RANK(OPEN - MEAN(TOTAL_TURNOVER / VOLUME, 10)) * (-1 * RANK(ABS(CLOSE - TOTAL_TURNOVER / VOLUME)))
```

- 标准化（ASCII）：`RANK(OPEN - MEAN(TOTAL_TURNOVER / VOLUME, 10)) * (-1 * RANK(ABS(CLOSE - TOTAL_TURNOVER / VOLUME)))`（ok，面板可得：True）

- 字段：close, open, volume

- 原始式：`RANK(OPEN - MEAN(TOTAL_TURNOVER / VOLUME, 10)) * (-1 * RANK(ABS(CLOSE - TOTAL_TURNOVER / VOLUME)))`
- 出处：Alpha191 公式表（alpha12）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| OPEN | 开盘价 | - |
| CLOSE | 收盘价 | - |
| TOTAL_TURNOVER | 成交额 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_34_gtja（20 日口径，本地独立重算）: rank_ic=0.049787, t=8.6760, net_annual=0.036892, coverage=0.997620

**血缘**：公开因子库《国泰君安《Alpha191：短周期价量特征 191 个选股因子》/ 开源复现 wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191》（国泰君安证券金融工程团队，metadata） ← `add_dict_factors.py` ｜ https://github.com/wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191

**冻结文件**：`factors/gtja_alpha12.json` ｜ **记录 sha**：`71ae32ed48a912e6`

**待解决**：
- 公式来源为国泰君安 Alpha191 公开研报，本地按公开开源实现复现（秩相关核对 1.0000）

