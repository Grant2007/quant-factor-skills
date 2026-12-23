## plus_20

- **分类**：技术/K线微结构 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`50813253ecfd7caa` ｜ **冻结**：2026-12-23T04:22:29Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：影线差 PLUS：下影线减上影线（以今收为参照），衡量下影线代表的承接强度。catalog 口径：过去20日 mean((2·close−high−low)/prev_close)。

**定义**：PLUS=(2·收盘−最高−最低)/昨收，20日均值（下影线−上影线，以今收为参照）

**公式**

```
MEAN((2 * close - high - low) / prev_close, 20)
```

- 标准化（ASCII）：`MEAN((2 * close - high - low) / prev_close, 20)`（ok，面板可得：True）

- 字段：close, high, low, prev_close

- 原始式：`PLUS=(2·收盘−最高−最低)/昨收，20日均值（下影线−上影线，以今收为参照）`
- 出处：factor-library/A股中低频因子库.csv（因子ID=PLUS_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| high | 最高价（复权基准） | - |
| low | 最低价（复权基准） | - |
| close | 收盘价（复权基准） | - |
| prev_close | 前一交易日收盘价 | - |

**数据需求**：A股日频行情（最高、最低、收盘、昨收）

**自报指标出处**：catalog_dictionary_1125.csv（factor=PLUS_20）: ic=0.0012, t=0.18, icir=0.006, net=-0.0519, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/plus_20.json` ｜ **记录 sha**：`510cfde1ab106286`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：rank_ic,residual_ic,cost_adjusted_return,parameter_perturbation
- 点时规则：catalog 注明「t日收盘后可得」
- catalog 实施注意：原文PLUS20月度IC约-0.05；呈反转特征，与NRet20相关性近零，可作KPLUS的分解对照

