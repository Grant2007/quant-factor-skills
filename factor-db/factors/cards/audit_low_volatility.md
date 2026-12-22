## audit_low_volatility

- **分类**：低波动因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`4f75f592502eed2f` ｜ **冻结**：2026-12-22T05:31:19Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P2 ｜ **得分**：85.0

**投资逻辑**：低波动：越大代表越低历史波动。 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。

**定义**：低波动：越大代表越低历史波动。

**公式**

```
LOWVOL = -std(ret_63) * sqrt(252)
```

- 标准化（ASCII）：`LOWVOL = -std(ret_63) * sqrt(252)`（ok，面板可得：False）

- 原始式：`-63日日收益标准差 × sqrt(252)`
- 出处：arXiv:2610.01213 Table 2 (p.4)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| ret | 日收益率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）

**血缘**：高校论文《From language-model stock rankings to testable economic rules: A computational audit》（Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2610.01213

**冻结文件**：`factors/audit_low_volatility.json` ｜ **记录 sha**：`59124b838f80790b`

**待解决**：
- 论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR

