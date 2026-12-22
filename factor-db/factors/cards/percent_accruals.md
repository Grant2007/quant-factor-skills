## percent_accruals

- **分类**：盈利质量因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`c53b7dad2ac15a8f` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：应计占比高者未来收益低，盈利含金量差的代理变量。

**定义**：应计占比高者未来收益低，盈利含金量差的代理变量。

**公式**

```
PACC = (NI_t - CFO_t) / |NI_t|
```

- 标准化（ASCII）：`PACC = (NI_t - CFO_t) / |NI_t|`（ok，面板可得：False）

- 原始式：`PACC = (NI_t - CFO_t) / |NI_t|`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| NI | 净利润TTM | - |
| CFO | 经营现金流TTM | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/percent_accruals.json` ｜ **记录 sha**：`1be2c9724ecde9cc`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

