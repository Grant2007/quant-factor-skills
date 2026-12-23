## audit_low_turnover

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`7627f523cb9a203b` ｜ **冻结**：2026-12-23T05:01:45Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：85.0

**投资逻辑**：低换手：越大代表当前换手越低。 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。

**定义**：低换手：越大代表当前换手越低。

**公式**

```
LOWTO = -turnover_t
```

- 标准化（ASCII）：`LOWTO = -turnover_t`（ok，面板可得：True）

- 字段：turnover_rate

- 原始式：`Negative turnover rate on the signal date`
- 出处：arXiv:2610.01213 Table 2 (p.4)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| TO | 当日换手率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）

**血缘**：高校论文《From language-model stock rankings to testable economic rules: A computational audit》（Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2610.01213

**冻结文件**：`factors/audit_low_turnover.json` ｜ **记录 sha**：`0ea3462538d9c05e`

**待解决**：
- 论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR

