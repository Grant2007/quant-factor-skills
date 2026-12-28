## a158_klen

- **分类**：技术/K 线形态 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`85cb09031bd66fc3` ｜ **冻结**：2026-12-28T08:04:03Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：当日振幅（最高价-最低价）除以开盘价：日内波动幅度越大的股票，未来 20 日越弱。

**定义**：(HIGH - LOW) / OPEN

**公式**

```
(HIGH - LOW) / OPEN
```

- 标准化（ASCII）：`(HIGH - LOW) / OPEN`（ok，面板可得：True）

- 字段：open, high, low

- 原始式：`(HIGH - LOW) / OPEN`
- 出处：因子清单（a158_klen）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| HIGH | 最高价 | - |
| LOW | 最低价 | - |
| OPEN | 开盘价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_36_libs（20 日口径，本地独立重算）: rank_ic=0.088270, t=12.6688, net_annual=0.068798, coverage=1.000000

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_klen.json` ｜ **记录 sha**：`6c0aa0121bcaeb3a`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式逐位对账（秩相关 0.999~1.000）

