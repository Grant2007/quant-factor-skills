## mo_pe

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`8e6ae37557bfa5cb` ｜ **冻结**：2026-12-25T08:12:13Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：85.4

**投资逻辑**：Valuation 组：低 P/E 长期跑赢（价值溢价）。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Valuation 组：低 P/E 长期跑赢（价值溢价）。

**公式**

```
P/E 月度均值
```

- 标准化（ASCII）：`P/E monthly_mean`（ok，面板可得：True）

- 字段：pe_ttm

- 原始式：`Mean P/E (monthly average of daily P/E)`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| PE | 日度市盈率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_pe.json` ｜ **记录 sha**：`ea7e16642cf5c900`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对
- 八门口径代算：字典写静态 P/E·P/S·P/CF，面板只有 TTM 报价（pe_ttm/ps_ttm/pcf_ttm），按 TTM 代算

