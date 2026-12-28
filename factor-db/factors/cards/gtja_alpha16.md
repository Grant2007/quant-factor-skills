## gtja_alpha16

- **分类**：技术/量价相关性 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：gtja191_alpha ｜ **指纹**：`31fe92571c766443` ｜ **冻结**：2026-12-28T08:04:03Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：成交量横截面秩与均价（成交额/成交量）横截面秩的 5 日相关系数，取 5 日最大值取负：放量与均价走高的同步性越强，未来越弱。

**定义**：-1 * MAX(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5), 5)

**公式**

```
-1 * MAX(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5), 5)
```

- 标准化（ASCII）：`-1 * MAX(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5), 5)`（ok，面板可得：True）

- 字段：volume

- 原始式：`-1 * MAX(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5), 5)`
- 出处：Alpha191 公式表（alpha16）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| VOLUME | 成交量 | - |
| TOTAL_TURNOVER | 成交额 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_34_gtja（20 日口径，本地独立重算）: rank_ic=0.027187, t=8.2201, net_annual=0.009646, coverage=0.908825

**血缘**：公开因子库《国泰君安《Alpha191：短周期价量特征 191 个选股因子》/ 开源复现 wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191》（国泰君安证券金融工程团队，metadata） ← `add_dict_factors.py` ｜ https://github.com/wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191

**冻结文件**：`factors/gtja_alpha16.json` ｜ **记录 sha**：`bafbaa56a1f38b25`

**待解决**：
- 公式来源为国泰君安 Alpha191 公开研报，本地按公开开源实现复现（秩相关核对 1.0000）

