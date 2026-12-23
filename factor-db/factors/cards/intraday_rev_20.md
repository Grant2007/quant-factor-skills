## intraday_rev_20

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`f0660f6da00d72d2` ｜ **冻结**：2026-12-23T05:01:45Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：日内收益（收盘/开盘−1）的后续反转，catalog 口径取 20 日均值并加负号。

**定义**：−mean20(收盘/开盘−1)

**公式**

```
-MEAN(close / open - 1, 20)
```

- 标准化（ASCII）：`-MEAN(close / open - 1, 20)`（ok，面板可得：True）

- 字段：close, open

- 原始式：`−mean20(收盘/开盘−1)`
- 出处：factor-library/A股中低频因子库.csv（因子ID=INTRADAY_REV_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| open | 开盘价（复权基准） | - |
| close | 收盘价（复权基准） | - |

**数据需求**：A股日频行情（开盘、收盘）

**自报指标出处**：catalog_dictionary_1125.csv（factor=INTRADAY_REV_20）: ic=0.017, t=2.5, icir=0.0845, net=-0.0986, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/intraday_rev_20.json` ｜ **记录 sha**：`88accfef81f1d6e4`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：cost_adjusted_return
- 点时规则：catalog 注明「t日收盘后可得」
- catalog 实施注意：天风双周报称近一周1个月日内反转表现最优；日内收益与隔夜收益信息结构不同
- 与我方 reversal_1m 同属反转族，但只用日内腿（close/open）

