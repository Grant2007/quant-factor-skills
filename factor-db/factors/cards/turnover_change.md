## turnover_change

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`821dd2943cfaa95c` ｜ **冻结**：2026-12-23T04:22:29Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：短期换手相对长期换手的抬升，代理交易活跃度/情绪变化。catalog 口径：20日均换手 / 252日均换手 − 1。

**定义**：过去20日平均换手率 / 过去252日平均换手率 − 1。

**公式**

```
MEAN(turnover_rate, 20) / MEAN(turnover_rate, 252) - 1
```

- 标准化（ASCII）：`MEAN(turnover_rate, 20) / MEAN(turnover_rate, 252) - 1`（ok，面板可得：True）

- 字段：turnover_rate

- 原始式：`过去20日平均换手率 / 过去252日平均换手率 − 1。`
- 出处：factor-library/A股中低频因子库.csv（因子ID=TURNOVER_CHANGE）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| turnover_rate | 日换手率（20日 / 252日两个窗口） | - |

**数据需求**：A股日频行情（成交股数、点时流通股本）

**自报指标出处**：catalog_dictionary_1125.csv（factor=TURNOVER_CHANGE）: ic=0.0341, t=7.01, icir=0.2366, net=0.0056, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/turnover_change.json` ｜ **记录 sha**：`792963456725df2b`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：residual_ic
- 点时规则：catalog 注明「截至截面时点」
- catalog 实施注意：极端事件/指数调整会导致跳升；单独做稳健性测试。

