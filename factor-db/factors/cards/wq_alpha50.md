## wq_alpha50

- **分类**：技术/量价相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha101 ｜ **指纹**：`de7a8ea278d73d77` ｜ **冻结**：2026-12-28T09:22:24Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：成交量截面秩与均价（成交额/成交量）截面秩的 5 日相关系数排序，取 5 日最大值取负：放量与均价走高的同步性越强，未来越弱。

**定义**：-1 * MAX(RANK(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5)), 5)

**公式**

```
-1 * MAX(RANK(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5)), 5)
```

- 标准化（ASCII）：`-1 * MAX(RANK(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5)), 5)`（ok，面板可得：True）

- 字段：volume

- 原始式：`-1 * MAX(RANK(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5)), 5)`
- 出处：Alpha101 公式表（alpha50）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| VOLUME | 成交量 | - |
| TOTAL_TURNOVER | 成交额 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_35_a101（20 日口径，本地独立重算）: rank_ic=0.030188, t=9.2569, net_annual=0.032332, coverage=0.944762

**血缘**：公开因子库《Kakushadze (2016)《101 Formulaic Alphas》/ 本地实现 libraries/alpha101》（Kakushadze (arXiv:1601.00991)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/1601.00991

**冻结文件**：`factors/wq_alpha50.json` ｜ **记录 sha**：`8562ba3918396be9`

**待解决**：
- 公式来源为 Alpha101 公开论文，本地实现已与编译器公式逐位核对（秩相关 1.0000）

