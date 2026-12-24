## wq_alpha3

- **分类**：技术/价量相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`d390c6f119b0a422` ｜ **冻结**：2026-12-24T10:49:11Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：开盘价与成交量的横截面秩相关性取负：开盘相对全市场的强弱与成交活跃度越同向，未来收益越低。

**定义**：-1 * correlation(rank(OPEN), rank(VOLUME), 10)

**公式**

```
-1 * RANK(CORR(RANK(OPEN), RANK(VOLUME), 10))
```

- 标准化（ASCII）：`-1 * RANK(CORR(RANK(OPEN), RANK(VOLUME), 10))`（ok，面板可得：True）

- 字段：open, volume

- 原始式：`-1 * correlation(rank(OPEN), rank(VOLUME), 10)`
- 出处：catalog_dictionary_1125.csv（factor=WorldQuant Alpha#3）p13 图表7

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| OPEN | 开盘价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（日频 OPEN/CLOSE/HIGH/LOW/VOLUME/VWAP，全A 股票池，T=20 交易日（月频）调仓）

**自报指标出处**：catalog_dictionary_1125.csv（factor=WorldQuant Alpha#3）: ic=4.96, icir=0.91, Rank IC 均值 4.96%、IC_IR（非年化）0.91、IC>0 占比 83.70%；T=20 月频、因子未中性化；样本 2010/1/4–2019/4/30

**血缘**：公开因子库《华泰证券《华泰单因子测试之海量技术因子》（华泰多因子11）2019-05-21，林晓明、陈烨、李子钰 / Kakushadze (2016)《101 Formulaic Alphas》arXiv:1601.00991》（华泰证券 / WorldQuant (Kakushadze 2016)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/pdf/1601.00991

**冻结文件**：`factors/wq_alpha3.json` ｜ **记录 sha**：`30d0c9c2e25be530`

**待解决**：
- 我方尚未自算：IC/IC_IR 为华泰研报披露值（is_author_claimed=true，2010–2019 全A、T=20 月频、未中性化），口径与本地面板（2020–2026、483,903 行）不同
- 研报口径的 T=20 月频调仓未复刻：我方按日频面板逐日重算，不做 20 日降频
- catalog 的 ic 为百分数口径（如 4.96 表示 4.96%），入库时已除以 100 记为小数 IC

