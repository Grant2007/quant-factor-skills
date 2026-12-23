## amihud_20

- **分类**：流动性因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`b696b3e0c87144ff` ｜ **冻结**：2026-12-23T05:30:33Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：单位成交额能推动多少价格变化：非流动性越高越难交易。catalog 口径：过去20日 mean(|日收益|/日成交额)。

**定义**：过去20日 mean(|日收益| / 日成交额)；成交额用同一货币单位。

**公式**

```
MEAN(ABS(daily_return) / total_turnover, 20)
```

- 标准化（ASCII）：`MEAN(ABS(daily_return) / total_turnover, 20)`（ok，面板可得：True）

- 字段：total_turnover, daily_return

- 原始式：`过去20日 mean(|日收益| / 日成交额)；成交额用同一货币单位。`
- 出处：factor-library/A股中低频因子库.csv（因子ID=AMIHUD_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| daily_return | 复权日收益率 | - |
| total_turnover | 日成交额 | - |

**数据需求**：A股日频行情（复权日收益、成交额）

**自报指标出处**：catalog_dictionary_1125.csv（factor=AMIHUD_20）: ic=-0.0122, t=-2.57, icir=-0.0869, net=-0.0561, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/amihud_20.json` ｜ **记录 sha**：`875b026334d82b00`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：cost_adjusted_return
- 点时规则：catalog 注明「截至决策时点」
- catalog 实施注意：成交额近零、停牌需处理；量纲取log或按截面缩放。

