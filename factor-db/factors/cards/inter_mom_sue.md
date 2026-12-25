## inter_mom_sue

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`feaecccec6ae34ed` ｜ **冻结**：2026-12-25T01:46:43Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：84.4

**投资逻辑**：Momentum × earnings surprise 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Chan et al. (1996)）。

**定义**：Momentum × earnings surprise：两个标准化特征的横截面乘积（momentum_12_1 × standardized_earnings_surprise）

**公式**

```
z(momentum_12_1 × standardized_earnings_surprise)
```

- 标准化（ASCII）：`z(momentum_12_1 × standardized_earnings_surprise)`（ok，面板可得：True）

- 字段：close, sue

- 原始式：`mom × sue`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§3.3：momentum×surprise 池化 IC +0.022（成分 -0.029 / +0.007）；lottery×reversal -0.021（成分 +0.08 / +0.08）

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_mom_sue.json` ｜ **记录 sha**：`7e75a5c0675f8939`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

