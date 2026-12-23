## turnover_20

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`52e30528a4c420d2` ｜ **冻结**：2026-12-23T05:48:24Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：换手率越高说明交易活跃/拥挤。catalog 口径：过去20个交易日每日换手率均值。

**定义**：过去20个交易日每日换手率均值。

**公式**

```
MEAN(turnover_rate, 20)
```

- 标准化（ASCII）：`MEAN(turnover_rate, 20)`（ok，面板可得：True）

- 字段：turnover_rate

- 原始式：`过去20个交易日每日换手率均值。`
- 出处：factor-library/A股中低频因子库.csv（因子ID=TURNOVER_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| turnover_rate | 日换手率 | - |

**数据需求**：A股日频行情（成交股数、流通股本）

**自报指标出处**：catalog_dictionary_1125.csv（factor=TURNOVER_20）: ic=0.0493, t=5.31, icir=0.1792, net=-0.0883, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/turnover_20.json` ｜ **记录 sha**：`564c65e30213af92`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：residual_ic,cost_adjusted_return
- 点时规则：catalog 注明「使用点时流通股本」
- catalog 实施注意：高换手可能同时代表投机和拥挤；作为选股因子需中性化。
- 与我方 audit_low_turnover 同族不同式：那条只用当日换手（-turnover_t），本条是 20 日均值

