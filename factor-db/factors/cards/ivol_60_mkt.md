## ivol_60_mkt

- **分类**：低波动因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`bc40bcbd821c8d70` ｜ **冻结**：2026-12-23T06:46:40Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：市场模型特质波动率：个股日收益对沪深300日收益回归，取过去60日 OLS 残差的标准差并年化（×√252）。残差波动越小时，个股特有风险越小。catalog 口径：std60(OLS残差: daily_return ~ index_return)×√252。

**定义**：std60(OLS残差: r_i ~ r_CSI300)×√252

**公式**

```
STD(RESIDUAL(daily_return, index_return, 60), 60) * 252 ^ 0.5
```

- 标准化（ASCII）：`STD(RESIDUAL(daily_return, index_return, 60), 60) * 252 ^ 0.5`（ok，面板可得：True）

- 字段：daily_return

- 原始式：`std60(OLS残差: r_i ~ r_CSI300)×√252`
- 出处：factor-library/A股中低频因子库.csv（因子ID=IVOL_60_MKT）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| daily_return | 复权日收益率 | - |
| index_return | 沪深300指数日收益率 | - |

**数据需求**：A股日频行情（个股日收益、沪深300指数日收益）

**自报指标出处**：catalog_dictionary_1125.csv（factor=IVOL_60_MKT）: ic=0.0705, t=8.42, icir=0.2844, net=0.0364, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/ivol_60_mkt.json` ｜ **记录 sha**：`01b14f1e6afb9d99`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：style_r2,residual_ic
- 点时规则：catalog 注明「t日收盘后可得」
- catalog 实施注意：单因子市场模型口径（非FF3）；用于补全库内缺数据源的IVOL_60；高风格暴露预期

