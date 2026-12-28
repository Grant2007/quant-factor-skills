## a158_corr5

- **分类**：技术/量价相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`2f94b2b08aebc471` ｜ **冻结**：2026-12-28T09:22:24Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：价格与成交量对数的 5 日相关（CORR 族最短窗口），取负。

**定义**：CORR(CLOSE, LOG(1 + VOLUME), 5)

**公式**

```
CORR(CLOSE, LOG(1 + VOLUME), 5)
```

- 标准化（ASCII）：`CORR(CLOSE, LOG(1 + VOLUME), 5)`（ok，面板可得：True）

- 字段：close, volume

- 原始式：`CORR(CLOSE, LOG(1 + VOLUME), 5)`
- 出处：因子清单（a158_corr5）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_37_libs2（20 日口径，本地独立重算）: rank_ic=0.033312, t=7.0882, net_annual=-0.008420, coverage=0.998955, style_r2=0.058868, retention=0.674830

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_corr5.json` ｜ **记录 sha**：`9e3b05f9717cde51`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式对账（秩相关 0.9936~1.0000）

