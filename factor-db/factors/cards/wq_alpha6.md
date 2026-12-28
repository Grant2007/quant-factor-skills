## wq_alpha6

- **分类**：技术/量价相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha101 ｜ **指纹**：`efd9abbc84fae620` ｜ **冻结**：2026-12-28T08:04:03Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：开盘价与成交量的 10 日相关系数取负：开盘价随放量同步抬升的股票，未来 20 日偏弱。

**定义**：-1 * CORR(OPEN, VOLUME, 10)

**公式**

```
-1 * CORR(OPEN, VOLUME, 10)
```

- 标准化（ASCII）：`-1 * CORR(OPEN, VOLUME, 10)`（ok，面板可得：True）

- 字段：open, volume

- 原始式：`-1 * CORR(OPEN, VOLUME, 10)`
- 出处：Alpha101 公式表（alpha6）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| OPEN | 开盘价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_35_a101（20 日口径，本地独立重算）: rank_ic=0.029582, t=5.9514, net_annual=0.082544, coverage=0.997620

**血缘**：公开因子库《Kakushadze (2016)《101 Formulaic Alphas》/ 本地实现 libraries/alpha101》（Kakushadze (arXiv:1601.00991)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/1601.00991

**冻结文件**：`factors/wq_alpha6.json` ｜ **记录 sha**：`9f807b96b3c99beb`

**待解决**：
- 公式来源为 Alpha101 公开论文，本地实现已与编译器公式逐位核对（秩相关 1.0000）

