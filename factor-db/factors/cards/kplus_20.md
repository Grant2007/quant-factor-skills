## kplus_20

- **分类**：技术/K线微结构 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`2bf7155e3ab36f01` ｜ **冻结**：2026-12-23T09:50:22Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：K 线复合因子 KPLUS = PLUS − NRet，同时刻画影线承接与隔夜跳空的相对强弱。catalog 口径：过去20日 mean((2·close−high−low)/prev_close − (open/prev_close−1))。

**定义**：KPLUS=PLUS−NRet；PLUS=(2·收盘−最高−最低)/昨收，NRet=开盘/昨收−1；取20日均值（原文再作市值中性化）

**公式**

```
MEAN((2 * close - high - low) / prev_close - (open / prev_close - 1), 20)
```

- 标准化（ASCII）：`MEAN((2 * close - high - low) / prev_close - (open / prev_close - 1), 20)`（ok，面板可得：True）

- 字段：close, open, high, low, prev_close

- 原始式：`KPLUS=PLUS−NRet；PLUS=(2·收盘−最高−最低)/昨收，NRet=开盘/昨收−1；取20日均值（原文再作市值中性化）`
- 出处：factor-library/A股中低频因子库.csv（因子ID=KPLUS_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| high | 最高价（复权基准） | - |
| low | 最低价（复权基准） | - |
| close | 收盘价（复权基准） | - |
| prev_close | 前一交易日收盘价 | - |
| open | 开盘价（复权基准） | - |

**数据需求**：A股日频行情（开盘、最高、最低、收盘、昨收）

**自报指标出处**：catalog_dictionary_1125.csv（factor=KPLUS_20）: ic=-0.0037, t=-0.63, icir=-0.0213, net=-0.1119, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/kplus_20.json` ｜ **记录 sha**：`60e48f32381c85f4`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：rank_ic,cost_adjusted_return,parameter_perturbation
- 点时规则：catalog 注明「仅用当日及前一日价量，t日收盘后可得，无点时问题」
- catalog 实施注意：原文样本为全体A股（IC -0.049）；第三方复现纯多头含成本仅+6.7%，收益偏空头端，A股做空受限；沪深300大盘股上信号弱

