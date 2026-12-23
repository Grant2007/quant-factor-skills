## nret_20

- **分类**：动量与反转因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`f08af5b84a05ad35` ｜ **冻结**：2026-12-23T06:46:40Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：隔夜收益（开盘/昨收−1）的信息含量，catalog 称 NRet20 呈动量特征且与 PLUS20 近零相关。

**定义**：NRet=开盘/昨收−1，取20日均值

**公式**

```
MEAN(open / prev_close - 1, 20)
```

- 标准化（ASCII）：`MEAN(open / prev_close - 1, 20)`（ok，面板可得：True）

- 字段：open, prev_close

- 原始式：`NRet=开盘/昨收−1，取20日均值`
- 出处：factor-library/A股中低频因子库.csv（因子ID=NRET_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| open | 开盘价（复权基准） | - |
| prev_close | 前一交易日收盘价 | - |

**数据需求**：A股日频行情（开盘价、昨收）

**自报指标出处**：catalog_dictionary_1125.csv（factor=NRET_20）: ic=-0.011, t=-2.43, icir=-0.082, net=-0.1091, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/nret_20.json` ｜ **记录 sha**：`8cb04a4e1f816a45`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：residual_ic,cost_adjusted_return,dd_vol_ratio
- 点时规则：catalog 注明「t日开盘价+前日收盘即可」
- catalog 实施注意：原文称NRet20呈动量特征且与PLUS20近零相关；隔夜信息在A股受涨跌停/停牌影响需过滤
- 与我方 momentum_12_1 / reversal_1m 同属动量族，但只用隔夜腿（open/prev_close）

