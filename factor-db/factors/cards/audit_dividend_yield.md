## audit_dividend_yield

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`ab6b809d0ae2d0cd` ｜ **冻结**：2026-12-22T07:32:06Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P3 ｜ **得分**：80.2

**投资逻辑**：股息率，越大代表越高股息。 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。

**定义**：股息率，越大代表越高股息。

**公式**

```
DY = 过去12月现金分红 / 总市值
```

- 标准化（ASCII）：`DY = dividends_ttm / mkt_cap`（ok，面板可得：False）

- 字段：dividends_ttm, mkt_cap

- 原始式：`Trailing dividend yield from daily indicators`
- 出处：arXiv:2610.01213 Table 2 (p.4)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| D | 过去12月分红 | - |
| MV | 总市值 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）

**血缘**：高校论文《From language-model stock rankings to testable economic rules: A computational audit》（Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2610.01213

**冻结文件**：`factors/audit_dividend_yield.json` ｜ **记录 sha**：`a75efe08da6d5d32`

**待解决**：
- 论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR

