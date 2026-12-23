## amplitude_20

- **分类**：低波动因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`ec003f030915dbfb` ｜ **冻结**：2026-12-23T05:30:33Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：高低价振幅：日内最高最低区间相对昨收的宽度，振幅越大代表当日价格发现越剧烈。catalog 口径：过去20日 mean((high−low)/prev_close)。

**定义**：mean20((最高−最低)/昨收)

**公式**

```
MEAN((high - low) / prev_close, 20)
```

- 标准化（ASCII）：`MEAN((high - low) / prev_close, 20)`（ok，面板可得：True）

- 字段：high, low, prev_close

- 原始式：`mean20((最高−最低)/昨收)`
- 出处：factor-library/A股中低频因子库.csv（因子ID=AMPLITUDE_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| high | 最高价（复权基准） | - |
| low | 最低价（复权基准） | - |
| prev_close | 前一交易日收盘价 | - |

**数据需求**：A股日频行情（最高、最低、昨收）

**自报指标出处**：catalog_dictionary_1125.csv（factor=AMPLITUDE_20）: ic=0.0739, t=7.99, icir=0.2697, net=-0.0367, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/amplitude_20.json` ｜ **记录 sha**：`86afbc4ddf93a0da`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：residual_ic,cost_adjusted_return
- 点时规则：catalog 注明「t日收盘后可得」
- catalog 实施注意：东吴指出振幅=两影线相加会混合方向相反信息；本因子用作对照，预期高风格暴露

