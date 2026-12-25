## dw_rpv

- **分类**：动量与反转因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`660c11de53a4ff37` ｜ **冻结**：2026-12-25T08:12:13Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：87.4

**投资逻辑**：东吴量化价量类选股因子月度更新：2026 上半年多数价量因子回撤，下半年已收复失地，多空对冲净值创新高；RPV、GTR、UTD 三个价量因子几乎未发生回撤。本期更新 STR、TPS 等因子。

**定义**：新价量相关性 RPV：日内价量相关（CCOIV）与隔夜价量相关（COV）之差，市值中性化后作为月度选股因子；因子值越低、下期收益越高（原文分组1－分组10 为正）。

**公式**

```
RPV = neutralize_mv( z(CCOIV) - z(COV) ); CCOIV = corr_20d(close-open, intraday_turnover); COV = corr_20d(open-prev_close, prev_turnover); intraday_turnover = turnover - call_auction_turnover（月末横截面计算）
```

- 标准化（ASCII）：`RPV = neutralize_mv( z(CCOIV) - z(COV) ); CCOIV = corr_20d(close-open, intraday_turnover); COV = corr_20d(open-prev_close, prev_turnover); intraday_turnover = turnover - call_auction_turnover（月末横截面计算）`（partial，面板可得：True）

- 字段：turnover_rate, close, open, prev_close

- 原始式：`每日计算日内涨跌（收盘价减开盘价）、日内换手率（全天换手率减开盘集合竞价换手率），月末回看20个交易日求二者相关系数得CCOIV；每日计算隔夜涨跌（当日开盘价减前收盘价）并取前一日全天换手率，月末回看20个交易日求相关系数得COV；月末分别横截面标准化后，以标准化CCOIV减去标准化COV，再做市值中性化，得到RPV。`
- 出处：东吴证券《“技术分析拥抱选股因子”2026年10月更新：收复失地，再创新高》PDF p10 §5.1 因子构造

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CCOIV | 日内涨跌与日内换手率的20日相关系数（月末计算） | - |
| COV | 隔夜涨跌与前一日换手率的20日相关系数（月末计算） | - |
| intraday_turnover | 全天换手率 − 开盘集合竞价换手率 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**自报指标出处**：表4 新价量相关性 RPV 标准回测绩效指标（2014年1月至2026年10月）：月度IC均值 -0.028、年化ICIR -1.83、月度RankIC均值 -0.046、年化RankICIR -2.65、年化收益15.20%、最大回撤5.52%

**血缘**：券商研报《东吴证券-“技术分析拥抱选股因子”2026年10月更新：收复失地，再创新高》（东吴证券 高子剑，full_text） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/6cd16d7a23cc3e03a933be55ef165534.html

**冻结文件**：`factors/dw_rpv.json` ｜ **记录 sha**：`bdcddb623a4f947d`

**待解决**：
- 已按本地面板落实现并跑完 20 日八门（batch_run_33_rpv，2026-12-25）：7/8 过，只卡 cost_adjusted_return（净年化 −5.52%），rank_ic 0.0213 / t=5.03 / 剔风格留存 91%
- 降级一：面板无 call_auction_turnover 列 → intraday_turnover 直接取 turnover_rate（集合竞价部分按 0）
- 降级二：外层 neutralize_mv 未做（面板无行业列，与 dw_gtr / dw_utd 同处理）
- train_start 改为 2020-02-03（20 日滚动相关最早只能从此日起算），配置 validation_gates_h20_rpv.yaml

