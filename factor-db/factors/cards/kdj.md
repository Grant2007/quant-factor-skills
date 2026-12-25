## kdj

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`70f1c309e16c72cc` ｜ **冻结**：2026-12-25T01:46:43Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：86.0

**投资逻辑**：随机指标：刻画收盘价在近期高低区间的位置以识别反转。 该文仅将其作为 Technical agent 的日度输入（原文只列名称，未给参数细节），需人工确认窗口口径。

**定义**：随机指标：刻画收盘价在近期高低区间的位置以识别反转。

**公式**

```
RSV = (close - LLV(low,n)) / (HHV(high,n) - LLV(low,n)) * 100; K = SMA(RSV,3,1); D = SMA(K,3,1); J = 3K - 2D
```

- 标准化（ASCII）：`RSV = (close - LLV(low,n)) / (HHV(high,n) - LLV(low,n)) * 100; K = SMA(RSV,3,1); D = SMA(K,3,1); J = 3K - 2D`（ok，面板可得：True）

- 字段：close, high, low

- 原始式：`KDJ: RSV, K, D, J stochastic oscillator`
- 出处：arXiv:2510.21147 §2.1 (p.10)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| high | 最高价 | - |
| low | 最低价 | - |
| close | 收盘价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§2.1 列名；Table 3 单指标策略测试期绩效（CSI300，训练/测试划分见 §4）

**血缘**：高校论文《Hierarchical AI Multi-Agent Fundamental Investing: Evidence from China's A-Share Market》（Chujun He; Zhonghao Huang; Xiangguo Li; Ye Luo; Kewei Ma; Yuxuan Xiong (HKU); Xiaowei Zhang; Mingyang Zhao (HKUST)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2510.21147

**冻结文件**：`factors/kdj.json` ｜ **记录 sha**：`e14073bc00d0dc23`

**待解决**：
- 原文只列指标名称，参数（14日RSI / 9,12,26 MACD / 9,3,3 KDJ）为通用默认值，需人工确认

