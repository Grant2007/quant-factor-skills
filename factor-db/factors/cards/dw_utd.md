## dw_utd

- **分类**：动量与反转因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`b9f90f562dcf2094` ｜ **冻结**：2026-12-22T06:17:28Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：87.4

**投资逻辑**：东吴量化价量类选股因子月度更新：2026 上半年多数价量因子回撤，下半年已收复失地，多空对冲净值创新高；RPV、GTR、UTD 三个价量因子几乎未发生回撤。本期更新 STR、TPS 等因子。

**定义**：换手率分布均匀度 UTD：日内分钟换手率标准差的20日均值调整后水平（20日std / 20日均值），市值中性化后的月度选股因子。

**公式**

```
UTD = neutralize_mv( std_20d(TurnVol_daily) / mean_20d(TurnVol_daily) ); TurnVol_daily = std( 分钟成交量 / 流通股本 )（当日分钟换手率的标准差，月末回溯20交易日）
```

- 标准化（ASCII）：`UTD = neutralize_mv( std_20d(TurnVol_daily) / mean_20d(TurnVol_daily) ); TurnVol_daily = std( 分钟volume / circulation_a )（当日分钟turnover_rate的标准差，月末回溯20交易日）`（partial，面板可得：False）

- 字段：circulation_a, volume, turnover_rate

- 原始式：`每日用分钟成交量除以当日流通股本得到分钟换手率；计算当日分钟换手率的标准差得TurnVol_daily；每月月底回溯过去20个交易日，分别计算TurnVol_daily的均值和标准差，用20日标准差除以20日均值，并在月末横截面上做市值中性化，得到UTD。`
- 出处：东吴证券《“技术分析拥抱选股因子”2026年10月更新：收复失地，再创新高》PDF p20-21 §13.1 因子构造

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| TurnVol_daily | 当日分钟换手率（分钟成交量/流通股本）的标准差 | - |
| mean_20d / std_20d | 过去20个交易日的均值 / 标准差（月末回溯） | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）, A股分钟行情（分钟成交量/成交额，用于分钟换手率）

**自报指标出处**：表12 换手率分布均匀度 UTD 标准回测绩效指标（2014年1月至2026年10月）：月度IC均值 -0.041、年化ICIR -2.63、月度RankIC均值 -0.069、年化RankICIR -3.91、年化收益19.83%、最大回撤7.88%

**血缘**：券商研报《东吴证券-“技术分析拥抱选股因子”2026年10月更新：收复失地，再创新高》（东吴证券 高子剑，full_text） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/6cd16d7a23cc3e03a933be55ef165534.html

**冻结文件**：`factors/dw_utd.json` ｜ **记录 sha**：`74d59a99e8a3c35c`

**待解决**：
- 公式已从 PDF 正文补齐；依赖分钟级成交量，本地真值面板目前仅日频，需另取分钟数据

