## dividend_yield

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`8c2520a29f4731e5` ｜ **冻结**：2026-12-22T05:31:19Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：高股息率公司分红可持续且信息质量更高，长期超额收益来源。

**定义**：高股息率公司分红可持续且信息质量更高，长期超额收益来源。

**公式**

```
DY = 近12个月现金分红总额 / 总市值
```

- 标准化（ASCII）：`DY = dividends_ttm / mkt_cap`（ok，面板可得：False）

- 字段：dividends_ttm, mkt_cap

- 原始式：`DY = 近12个月现金分红总额 / 总市值`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| D | 近12月现金分红 | - |
| MV | 总市值 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/dividend_yield.json` ｜ **记录 sha**：`ef06c74739523cb3`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

