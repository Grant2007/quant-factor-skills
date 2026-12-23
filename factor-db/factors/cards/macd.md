## macd

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`09b02706c0591bc1` ｜ **冻结**：2026-12-23T07:52:42Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：86.0

**投资逻辑**：趋势跟踪：快慢指数均线差，捕捉中期动量转折。 该文仅将其作为 Technical agent 的日度输入（原文只列名称，未给参数细节），需人工确认窗口口径。

**定义**：趋势跟踪：快慢指数均线差，捕捉中期动量转折。

**公式**

```
MACD = EMA_12(close) - EMA_26(close); SIGNAL = EMA_9(MACD); HIST = MACD - SIGNAL
```

- 标准化（ASCII）：`MACD = EMA_12(close) - EMA_26(close); SIGNAL = EMA_9(MACD); HIST = MACD - SIGNAL`（ok，面板可得：True）

- 字段：close

- 原始式：`MACD = EMA(12) - EMA(26); signal = EMA(MACD, 9)`
- 出处：arXiv:2510.21147 §2.1 (p.10)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| close | 收盘价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§2.1 列名；Table 3 单指标策略测试期绩效（CSI300，训练/测试划分见 §4）

**血缘**：高校论文《Hierarchical AI Multi-Agent Fundamental Investing: Evidence from China's A-Share Market》（Chujun He; Zhonghao Huang; Xiangguo Li; Ye Luo; Kewei Ma; Yuxuan Xiong (HKU); Xiaowei Zhang; Mingyang Zhao (HKUST)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2510.21147

**冻结文件**：`factors/macd.json` ｜ **记录 sha**：`3b87b1ddf3008645`

**待解决**：
- 原文只列指标名称，参数（14日RSI / 9,12,26 MACD / 9,3,3 KDJ）为通用默认值，需人工确认

