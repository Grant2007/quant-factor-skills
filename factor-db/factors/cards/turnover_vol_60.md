## turnover_vol_60

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`461a616c92e0ea03` ｜ **冻结**：2026-12-23T03:35:08Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：换手率的波动性（活跃度稳定性）。catalog 口径：60日换手率标准差 / 均值。

**定义**：过去60日换手率标准差 / max(均值, epsilon)。

**公式**

```
STD(turnover_rate, 60) / MEAN(turnover_rate, 60)
```

- 标准化（ASCII）：`STD(turnover_rate, 60) / MEAN(turnover_rate, 60)`（ok，面板可得：True）

- 字段：turnover_rate

- 原始式：`过去60日换手率标准差 / max(均值, epsilon)。`
- 出处：factor-library/A股中低频因子库.csv（因子ID=TURNOVER_VOL_60）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| turnover_rate | 日换手率 | - |

**数据需求**：A股日频行情（每日换手率）

**自报指标出处**：catalog_dictionary_1125.csv（factor=TURNOVER_VOL_60）: ic=0.0206, t=3.91, icir=0.1322, net=-0.0398, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/turnover_vol_60.json` ｜ **记录 sha**：`c8d5210d2dc09f5b`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：residual_ic,cost_adjusted_return
- 点时规则：catalog 注明「截至决策时点」
- catalog 实施注意：均值接近0时失稳；要设最小成交额/上市天数门槛。

