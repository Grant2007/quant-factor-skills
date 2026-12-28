## gtja_alpha5

- **分类**：技术/量价相关性 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：gtja191_alpha ｜ **指纹**：`60a934cc997fd668` ｜ **冻结**：2026-12-28T08:04:03Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：成交量 5 日时序秩与最高价 5 日时序秩的 5 日相关系数，取 3 日最大值再取负：量价短期同向共振越强的股票，未来 20 日越弱。

**定义**：-1 * MAX(CORR(TS_RANK(VOLUME, 5), TS_RANK(HIGH, 5), 5), 3)

**公式**

```
-1 * MAX(CORR(TS_RANK(VOLUME, 5), TS_RANK(HIGH, 5), 5), 3)
```

- 标准化（ASCII）：`-1 * MAX(CORR(TS_RANK(VOLUME, 5), TS_RANK(HIGH, 5), 5), 3)`（ok，面板可得：True）

- 字段：high, volume

- 原始式：`-1 * MAX(CORR(TS_RANK(VOLUME, 5), TS_RANK(HIGH, 5), 5), 3)`
- 出处：Alpha191 公式表（alpha5）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| VOLUME | 成交量 | - |
| HIGH | 最高价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_34_gtja（20 日口径，本地独立重算）: rank_ic=0.035780, t=8.1287, net_annual=0.069630, coverage=0.898235

**血缘**：公开因子库《国泰君安《Alpha191：短周期价量特征 191 个选股因子》/ 开源复现 wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191》（国泰君安证券金融工程团队，metadata） ← `add_dict_factors.py` ｜ https://github.com/wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191

**冻结文件**：`factors/gtja_alpha5.json` ｜ **记录 sha**：`9950919bf7128a93`

**待解决**：
- 公式来源为国泰君安 Alpha191 公开研报，本地按公开开源实现复现（秩相关核对 1.0000）

