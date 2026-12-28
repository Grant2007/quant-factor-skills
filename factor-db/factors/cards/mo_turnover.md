## mo_turnover

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`bb63e6a8d83d2ecc` ｜ **冻结**：2026-12-28T07:24:13Z
- **状态**：reference_only ｜ **dict_tier**：candidate ｜ **复核优先级**：P3 ｜ **得分**：81.8

**重复关系**：与 `turnover_20` 八门指标向量逐位同值（batch_run_32+batch_run_31+batch_run_33_rpv：rank_ic 0.061566 / t 6.553527 / net -0.088098）→ 本行只是留档副本，不入策略池。

**投资逻辑**：Behavioral 组：SHAP 排名第1（16.5%），高换手伴随后续低收益。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Behavioral 组：SHAP 排名第1（16.5%），高换手伴随后续低收益。

**公式**

```
月度平均换手率
```

- 标准化（ASCII）：`monthly_meanturnover_rate`（ok，面板可得：True）

- 字段：turnover_rate

- 原始式：`Mean turnover (%)`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| TO | 日换手率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_turnover.json` ｜ **记录 sha**：`29044ff12e3ed582`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对

