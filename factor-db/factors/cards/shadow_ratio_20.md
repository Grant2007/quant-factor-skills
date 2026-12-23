## shadow_ratio_20

- **分类**：技术/收盘位置 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`df72649d6ee2e729` ｜ **冻结**：2026-12-23T02:18:18Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：收盘价在当日区间中的位置，越靠近最高说明买盘越强。catalog 口径：过去20日 mean((close−low)/(high−low))。

**定义**：mean20((收盘−最低)/(最高−最低))

**公式**

```
MEAN((close - low) / (high - low), 20)
```

- 标准化（ASCII）：`MEAN((close - low) / (high - low), 20)`（ok，面板可得：True）

- 字段：close, high, low

- 原始式：`mean20((收盘−最低)/(最高−最低))`
- 出处：factor-library/A股中低频因子库.csv（因子ID=SHADOW_RATIO_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| high | 最高价（复权基准） | - |
| low | 最低价（复权基准） | - |
| close | 收盘价（复权基准） | - |

**数据需求**：A股日频行情（最高、最低、收盘）

**自报指标出处**：catalog_dictionary_1125.csv（factor=SHADOW_RATIO_20）: ic=0.013, t=1.91, icir=0.0645, net=-0.0101, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/shadow_ratio_20.json` ｜ **记录 sha**：`0114c731f2af86b2`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：residual_ic,cost_adjusted_return
- 点时规则：catalog 注明「t日收盘后可得」
- catalog 实施注意：与PLUS同源但为比率口径，可检验'影线相减优于相加'的说法

