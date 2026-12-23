## reversal_1m

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`ffd8c5a70f5caeb5` ｜ **冻结**：2026-12-23T02:51:57Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：84.4

**投资逻辑**：最近1个月涨跌的短期反转，流动性冲击与过度反应修正。

**定义**：最近1个月涨跌的短期反转，流动性冲击与过度反应修正。

**公式**

```
REV1M = -(股价_t / 股价_{t-21} - 1)
```

- 标准化（ASCII）：`REV1M = -(close_t / close_{t-21} - 1)`（ok，面板可得：True）

- 字段：close

- 原始式：`REV1M = -(股价_t / 股价_{t-21} - 1)`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| P | 复权收盘价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§3.3 池化IC（成分参照值）：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/reversal_1m.json` ｜ **记录 sha**：`88e94952dc410a35`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

