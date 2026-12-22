## inter_sue_epsvol

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`8644632edc330794` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：Surprise × uncertainty 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Francis et al. (2007)）。

**定义**：Surprise × uncertainty：两个标准化特征的横截面乘积（standardized_earnings_surprise × earnings_variability）

**公式**

```
z(standardized_earnings_surprise × earnings_variability)
```

- 标准化（ASCII）：`z(standardized_earnings_surprise × earnings_variability)`（ok，面板可得：False）

- 原始式：`sue × epsvol`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_sue_epsvol.json` ｜ **记录 sha**：`a34b3abd71949a15`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

