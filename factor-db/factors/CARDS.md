# 因子卡（自动生成）

> 由 `factor-db/scripts/freeze_factors.py` 从 `factor_dict.json` 生成，共 166 条。
> 单条卡：`factors/cards/<slug>.md`；冻结版本：`factors/<slug>.json`；血缘：`factors/LINEAGE.json`。

## a158_beta60

- **分类**：技术/趋势强度 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`5936036638c8b1ca` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：近 60 日收盘价对时间回归斜率再除以收盘价：趋势斜率相对价格的「陡度」，斜率越陡未来 20 日越强（与 RSQR30 测的是 R²、BETA60 测的是斜率幅度，不同）。

**定义**：TS_SLOPE(CLOSE, 60) / CLOSE

**公式**

```
TS_SLOPE(CLOSE, 60) / CLOSE
```

- 标准化（ASCII）：`TS_SLOPE(CLOSE, 60) / CLOSE`（ok，面板可得：True）

- 字段：close

- 原始式：`TS_SLOPE(CLOSE, 60) / CLOSE`
- 出处：因子清单（a158_beta60）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_38_libs3（20 日口径，本地独立重算）: rank_ic=0.034459, t=4.6159, net_annual=0.036389, coverage=0.984754, style_r2=0.338932, retention=0.730072

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_beta60.json` ｜ **记录 sha**：`3192aec7700b1131`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式对账（a158_cord30 ρ=0.9984；a158_beta60 98.2% 行完全一致，余 1.8% 为库内允许窗口含空值、编译器要求整窗非空）

## a158_cord10

- **分类**：技术/量价相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`a04c20dc1df6f194` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：同 CORD20 的 10 日窗口版本（更短、信号更急）。

**定义**：CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 10)

**公式**

```
CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 10)
```

- 标准化（ASCII）：`CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 10)`（ok，面板可得：True）

- 字段：close, volume

- 原始式：`CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 10)`
- 出处：因子清单（a158_cord10）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_37_libs2（20 日口径，本地独立重算）: rank_ic=0.034475, t=6.7432, net_annual=-0.024130, coverage=0.997348, style_r2=0.072803, retention=0.682568

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_cord10.json` ｜ **记录 sha**：`597abba485cac0b6`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式对账（秩相关 0.9936~1.0000）

## a158_cord20

- **分类**：技术/量价相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`b46e1979599dca25` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：日收益与成交量放大倍数的 20 日相关系数取负：涨时同步放量的股票未来 20 日偏弱。

**定义**：CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 20)

**公式**

```
CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 20)
```

- 标准化（ASCII）：`CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 20)`（ok，面板可得：True）

- 字段：close, volume

- 原始式：`CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 20)`
- 出处：因子清单（a158_cord20）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_37_libs2（20 日口径，本地独立重算）: rank_ic=0.046849, t=9.0082, net_annual=-0.042169, coverage=0.994643, style_r2=0.087653, retention=0.659389

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_cord20.json` ｜ **记录 sha**：`29cea1b34fb48cd2`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式对账（秩相关 0.9936~1.0000）

## a158_cord30

- **分类**：技术/量价相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`b121615918a1f584` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：日收益与成交量放大倍数的 30 日相关系数取负：涨时同步放量的股票未来 20 日偏弱。窗口比已入池的 CORD60 更短（信号更急），两版互相关 0.70。

**定义**：CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 30)

**公式**

```
CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 30)
```

- 标准化（ASCII）：`CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 30)`（ok，面板可得：True）

- 字段：close, volume

- 原始式：`CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 30)`
- 出处：因子清单（a158_cord30）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_38_libs3（20 日口径，本地独立重算）: rank_ic=0.057940, t=10.3135, net_annual=0.036667, coverage=0.991950, style_r2=0.095890, retention=0.682051

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_cord30.json` ｜ **记录 sha**：`6958efff59bc5615`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式对账（a158_cord30 ρ=0.9984；a158_beta60 98.2% 行完全一致，余 1.8% 为库内允许窗口含空值、编译器要求整窗非空）

## a158_cord60

- **分类**：技术/量价相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`4460ab4ae075c4f6` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：收盘价日涨幅与成交量放大倍数的 60 日相关系数取负：涨时放量越同步的股票，未来 20 日越弱（量价背离更优）。

**定义**：CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 60)

**公式**

```
CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 60)
```

- 标准化（ASCII）：`CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 60)`（ok，面板可得：True）

- 字段：close, volume

- 原始式：`CORR(CLOSE / DELAY(CLOSE, 1), LOG(1 + VOLUME / DELAY(VOLUME, 1)), 60)`
- 出处：因子清单（a158_cord60）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_36_libs（20 日口径，本地独立重算）: rank_ic=0.073622, t=11.6660, net_annual=0.099813, coverage=0.984528

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_cord60.json` ｜ **记录 sha**：`4b739c0a666ad630`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式逐位对账（秩相关 0.999~1.000）

## a158_corr30

- **分类**：技术/量价相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`cc066c87f09faa16` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：收盘价与「成交量取对数」的 30 日相关系数取负：放量时价格同步走高的股票，未来 20 日偏弱。与收益-量比的 CORD 系列不同，这条用的是价格水平而非日收益。

**定义**：CORR(CLOSE, LOG(1 + VOLUME), 30)

**公式**

```
CORR(CLOSE, LOG(1 + VOLUME), 30)
```

- 标准化（ASCII）：`CORR(CLOSE, LOG(1 + VOLUME), 30)`（ok，面板可得：True）

- 字段：close, volume

- 原始式：`CORR(CLOSE, LOG(1 + VOLUME), 30)`
- 出处：因子清单（a158_corr30）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_37_libs2（20 日口径，本地独立重算）: rank_ic=0.034622, t=5.7748, net_annual=0.003647, coverage=0.992222, style_r2=0.110781, retention=0.629397

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_corr30.json` ｜ **记录 sha**：`d9a765eecb888f89`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式对账（秩相关 0.9936~1.0000）

## a158_corr5

- **分类**：技术/量价相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`2f94b2b08aebc471` ｜ **冻结**：2026-12-28T15:51:44Z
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

**冻结文件**：`factors/a158_corr5.json` ｜ **记录 sha**：`7212462b29dd4ff1`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式对账（秩相关 0.9936~1.0000）

## a158_imax60

- **分类**：技术/极值位置 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`3e780b8f4ca0a12a` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：近 60 日最高价距今天数占窗口的比例（1-indexed，越接近 1 说明最高价就在最近）。属于「价格位置」族：最高价离得越近，未来 20 日越强；方向按训练段 IC 定为负。

**定义**：ARGMAX(HIGH, 60) / 60

**公式**

```
ARGMAX(HIGH, 60) / 60
```

- 标准化（ASCII）：`ARGMAX(HIGH, 60) / 60`（ok，面板可得：True）

- 字段：high

- 原始式：`ARGMAX(HIGH, 60) / 60`
- 出处：因子清单（a158_imax60）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| HIGH | 最高价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_39_libs4（20 日口径，本地独立重算）: rank_ic=0.025120, t=4.3904, net_annual=0.031806, coverage=0.984754, style_r2=0.164237, retention=0.991796

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_imax60.json` ｜ **记录 sha**：`2e6421666ed4517f`

**待解决**：
- 公式已与库内实现逐值对账（spearman ρ=0.9984，99.61% 行完全一致，差异仅来自库内容许窗口含空值 vs 编译器要求整窗非空）

## a158_klen

- **分类**：技术/K 线形态 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`85cb09031bd66fc3` ｜ **冻结**：2026-12-28T15:51:44Z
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

**冻结文件**：`factors/a158_klen.json` ｜ **记录 sha**：`70a09b3be5039e7c`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式逐位对账（秩相关 0.999~1.000）

## a158_max20

- **分类**：技术/价格位置 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`c5d64401f9e5e98f` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：20 日最高价与当前收盘价之比：刚从高位回落的股票未来 20 日表现更好（短期反转）。

**定义**：MAX(HIGH, 20) / CLOSE

**公式**

```
MAX(HIGH, 20) / CLOSE
```

- 标准化（ASCII）：`MAX(HIGH, 20) / CLOSE`（ok，面板可得：True）

- 字段：close, high

- 原始式：`MAX(HIGH, 20) / CLOSE`
- 出处：因子清单（a158_max20）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| HIGH | 最高价 | - |
| CLOSE | 收盘价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_36_libs（20 日口径，本地独立重算）: rank_ic=0.048452, t=6.4369, net_annual=0.134717, coverage=0.994911

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_max20.json` ｜ **记录 sha**：`c9da2a0957c0ae64`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式逐位对账（秩相关 0.999~1.000）

## a158_min30

- **分类**：技术/价格位置 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`571b8d4520ad06ec` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：30 日最低价与当前收盘价之比（越低说明离近期底部越远）：离底部越近的股票未来 20 反而更强。

**定义**：MIN(LOW, 30) / CLOSE

**公式**

```
MIN(LOW, 30) / CLOSE
```

- 标准化（ASCII）：`MIN(LOW, 30) / CLOSE`（ok，面板可得：True）

- 字段：close, low

- 原始式：`MIN(LOW, 30) / CLOSE`
- 出处：因子清单（a158_min30）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| LOW | 最低价 | - |
| CLOSE | 收盘价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_36_libs（20 日口径，本地独立重算）: rank_ic=0.071794, t=10.8047, net_annual=0.030550, coverage=0.992222

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_min30.json` ｜ **记录 sha**：`8ee9d9868ef4234f`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式逐位对账（秩相关 0.999~1.000）

## a158_rsqr30

- **分类**：技术/趋势强度 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`9f65c98afd8ab180` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：近 30 日收盘价对时间回归的 R²：趋势越顺（R² 越高）的股票后续越强。

**定义**：TS_RSQ(CLOSE, 30)

**公式**

```
TS_RSQ(CLOSE, 30)
```

- 标准化（ASCII）：`TS_RSQ(CLOSE, 30)`（ok，面板可得：True）

- 字段：close

- 原始式：`TS_RSQ(CLOSE, 30)`
- 出处：因子清单（a158_rsqr30）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_37_libs2（20 日口径，本地独立重算）: rank_ic=0.017907, t=5.0077, net_annual=0.011490, coverage=0.992222, style_r2=0.063053, retention=0.463336

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_rsqr30.json` ｜ **记录 sha**：`96a9ca005a43582e`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式对账（秩相关 0.9936~1.0000）

## a158_std5

- **分类**：技术/波动率 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`e080b9fb3a31c119` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：5 日收盘价标准差除以收盘价：短期波动率越高的股票，未来 20 日越弱。

**定义**：STD(CLOSE, 5) / CLOSE

**公式**

```
STD(CLOSE, 5) / CLOSE
```

- 标准化（ASCII）：`STD(CLOSE, 5) / CLOSE`（ok，面板可得：True）

- 字段：close

- 原始式：`STD(CLOSE, 5) / CLOSE`
- 出处：因子清单（a158_std5）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_36_libs（20 日口径，本地独立重算）: rank_ic=0.081913, t=11.8442, net_annual=0.038699, coverage=0.998967

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_std5.json` ｜ **记录 sha**：`886e31d707cfdeee`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式逐位对账（秩相关 0.999~1.000）

## a158_vma60

- **分类**：技术/成交量结构 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha158 ｜ **指纹**：`84efa6f45c511236` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：60 日均量与当日量之比，取负：当日成交量明显高于均量的股票未来偏弱（放量见顶）。

**定义**：MEAN(VOLUME, 60) / VOLUME

**公式**

```
MEAN(VOLUME, 60) / VOLUME
```

- 标准化（ASCII）：`MEAN(VOLUME, 60) / VOLUME`（ok，面板可得：True）

- 字段：volume

- 原始式：`MEAN(VOLUME, 60) / VOLUME`
- 出处：因子清单（a158_vma60）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_37_libs2（20 日口径，本地独立重算）: rank_ic=0.019144, t=4.2034, net_annual=-0.048090, coverage=0.984754, style_r2=0.076750, retention=1.135268

**血缘**：公开因子库《微软 Qlib 开源因子集 Alpha158 / 本地实现 libraries/alpha158》（microsoft/qlib，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/a158_vma60.json` ｜ **记录 sha**：`e546886e99b79bc6`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式对账（秩相关 0.9936~1.0000）

## amihud_20

- **分类**：流动性因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`b696b3e0c87144ff` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：单位成交额能推动多少价格变化：非流动性越高越难交易。catalog 口径：过去20日 mean(|日收益|/日成交额)。

**定义**：过去20日 mean(|日收益| / 日成交额)；成交额用同一货币单位。

**公式**

```
MEAN(ABS(daily_return) / total_turnover, 20)
```

- 标准化（ASCII）：`MEAN(ABS(daily_return) / total_turnover, 20)`（ok，面板可得：True）

- 字段：total_turnover, daily_return

- 原始式：`过去20日 mean(|日收益| / 日成交额)；成交额用同一货币单位。`
- 出处：factor-library/A股中低频因子库.csv（因子ID=AMIHUD_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| daily_return | 复权日收益率 | - |
| total_turnover | 日成交额 | - |

**数据需求**：A股日频行情（复权日收益、成交额）

**自报指标出处**：catalog_dictionary_1125.csv（factor=AMIHUD_20）: ic=-0.0122, t=-2.57, icir=-0.0869, net=-0.0561, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/amihud_20.json` ｜ **记录 sha**：`7a6757214c5965b6`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：cost_adjusted_return
- 点时规则：catalog 注明「截至决策时点」
- catalog 实施注意：成交额近零、停牌需处理；量纲取log或按截面缩放。

## amplitude_20

- **分类**：低波动因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`ec003f030915dbfb` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：高低价振幅：日内最高最低区间相对昨收的宽度，振幅越大代表当日价格发现越剧烈。catalog 口径：过去20日 mean((high−low)/prev_close)。

**定义**：mean20((最高−最低)/昨收)

**公式**

```
MEAN((high - low) / prev_close, 20)
```

- 标准化（ASCII）：`MEAN((high - low) / prev_close, 20)`（ok，面板可得：True）

- 字段：high, low, prev_close

- 原始式：`mean20((最高−最低)/昨收)`
- 出处：factor-library/A股中低频因子库.csv（因子ID=AMPLITUDE_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| high | 最高价（复权基准） | - |
| low | 最低价（复权基准） | - |
| prev_close | 前一交易日收盘价 | - |

**数据需求**：A股日频行情（最高、最低、昨收）

**自报指标出处**：catalog_dictionary_1125.csv（factor=AMPLITUDE_20）: ic=0.0739, t=7.99, icir=0.2697, net=-0.0367, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/amplitude_20.json` ｜ **记录 sha**：`1ea0bba5507b4ea8`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：residual_ic,cost_adjusted_return
- 点时规则：catalog 注明「t日收盘后可得」
- catalog 实施注意：东吴指出振幅=两影线相加会混合方向相反信息；本因子用作对照，预期高风格暴露

## asset_growth

- **分类**：成长因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`f311e6dd9202bdc1` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：过度投资假说：资产扩张快者未来收益低。

**定义**：过度投资假说：资产扩张快者未来收益低。

**公式**

```
AG = 总资产_t / 总资产_{t-4} - 1
```

- 标准化（ASCII）：`AG = total_assets_t / total_assets_{t-4} - 1`（ok，面板可得：False）

- 字段：total_assets

- 原始式：`AG = 总资产_t / 总资产_{t-4} - 1`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| TA | 总资产 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/asset_growth.json` ｜ **记录 sha**：`c565a82e3238d5b9`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## asset_turnover

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`0193315068bc2388` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：周转效率越高，同样资产创造收入能力越强。

**定义**：周转效率越高，同样资产创造收入能力越强。

**公式**

```
AT = 营业收入(TTM) / 平均总资产
```

- 标准化（ASCII）：`AT = revenue_ttm / total_assets_avg`（ok，面板可得：False）

- 字段：revenue_ttm, total_assets_avg

- 原始式：`AT = 营业收入(TTM) / 平均总资产`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| REV | 营业收入TTM | - |
| TA | 平均总资产 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/asset_turnover.json` ｜ **记录 sha**：`9945aca5bac1ccc4`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## audit_book_to_price

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`eeb3ea32aeaea4f6` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P3 ｜ **得分**：80.2

**投资逻辑**：账面市值比，等权打分中越大代表越多账面价值。 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。

**定义**：账面市值比，等权打分中越大代表越多账面价值。

**公式**

```
BP = 1 / PB（仅 PB>0）
```

- 标准化（ASCII）：`BP = 1 / PB（only_if PB>0）`（ok，面板可得：True）

- 字段：pb

- 原始式：`Reciprocal of positive price-to-book ratio`
- 出处：arXiv:2610.01213 Table 2 (p.4)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| PB | 市净率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）

**血缘**：高校论文《From language-model stock rankings to testable economic rules: A computational audit》（Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2610.01213

**冻结文件**：`factors/audit_book_to_price.json` ｜ **记录 sha**：`947f513c8f245958`

**待解决**：
- 论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR

## audit_dividend_yield

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`ab6b809d0ae2d0cd` ｜ **冻结**：2026-12-22T07:32:06Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P3 ｜ **得分**：80.2

**投资逻辑**：股息率，越大代表越高股息。 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。

**定义**：股息率，越大代表越高股息。

**公式**

```
DY = 过去12月现金分红 / 总市值
```

- 标准化（ASCII）：`DY = dividends_ttm / mkt_cap`（ok，面板可得：False）

- 字段：dividends_ttm, mkt_cap

- 原始式：`Trailing dividend yield from daily indicators`
- 出处：arXiv:2610.01213 Table 2 (p.4)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| D | 过去12月分红 | - |
| MV | 总市值 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）

**血缘**：高校论文《From language-model stock rankings to testable economic rules: A computational audit》（Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2610.01213

**冻结文件**：`factors/audit_dividend_yield.json` ｜ **记录 sha**：`a75efe08da6d5d32`

**待解决**：
- 论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR

## audit_earnings_yield

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`54fe067a949ba75a` ｜ **冻结**：2026-12-22T07:32:06Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P3 ｜ **得分**：80.2

**投资逻辑**：盈利收益率，越大代表越高 TTM 盈利收益率。 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。

**定义**：盈利收益率，越大代表越高 TTM 盈利收益率。

**公式**

```
EP = 1 / PE_TTM（仅 PE≠0）
```

- 标准化（ASCII）：`EP = 1 / PE_TTM（only_if PE≠0）`（ok，面板可得：False）

- 字段：pe_ttm, pe

- 原始式：`Reciprocal of nonzero trailing price-to-earnings ratio`
- 出处：arXiv:2610.01213 Table 2 (p.4)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| PE_TTM | 滚动市盈率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）

**血缘**：高校论文《From language-model stock rankings to testable economic rules: A computational audit》（Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2610.01213

**冻结文件**：`factors/audit_earnings_yield.json` ｜ **记录 sha**：`538493cb64e1da04`

**待解决**：
- 论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR

## audit_low_turnover

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`7627f523cb9a203b` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：85.0

**投资逻辑**：低换手：越大代表当前换手越低。 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。

**定义**：低换手：越大代表当前换手越低。

**公式**

```
LOWTO = -turnover_t
```

- 标准化（ASCII）：`LOWTO = -turnover_t`（ok，面板可得：True）

- 字段：turnover_rate

- 原始式：`Negative turnover rate on the signal date`
- 出处：arXiv:2610.01213 Table 2 (p.4)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| TO | 当日换手率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）

**血缘**：高校论文《From language-model stock rankings to testable economic rules: A computational audit》（Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2610.01213

**冻结文件**：`factors/audit_low_turnover.json` ｜ **记录 sha**：`6f954ead4cd3f120`

**待解决**：
- 论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR

## audit_low_volatility

- **分类**：低波动因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`4f75f592502eed2f` ｜ **冻结**：2026-12-22T07:32:06Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：85.0

**投资逻辑**：低波动：越大代表越低历史波动。 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。

**定义**：低波动：越大代表越低历史波动。

**公式**

```
LOWVOL = -std(ret_63) * sqrt(252)
```

- 标准化（ASCII）：`LOWVOL = -std(ret_63) * sqrt(252)`（ok，面板可得：False）

- 原始式：`-63日日收益标准差 × sqrt(252)`
- 出处：arXiv:2610.01213 Table 2 (p.4)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| ret | 日收益率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）

**血缘**：高校论文《From language-model stock rankings to testable economic rules: A computational audit》（Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2610.01213

**冻结文件**：`factors/audit_low_volatility.json` ｜ **记录 sha**：`d8efda25b6ab66ca`

**待解决**：
- 论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR

## audit_mom_12_1

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`b7bfaf5234f25d8b` ｜ **冻结**：2026-12-22T07:32:06Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：85.0

**投资逻辑**：12-1个月中期动量，越大代表越强中期动量。 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。

**定义**：12-1个月中期动量，越大代表越强中期动量。

**公式**

```
MOM12_1 = close_{t-21}/close_{t-252} - 1
```

- 标准化（ASCII）：`MOM12_1 = close_{t-21}/close_{t-252} - 1`（ok，面板可得：False）

- 原始式：`P_{t-21} / P_{t-252} - 1`
- 出处：arXiv:2610.01213 Table 2 (p.4)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| P | 复权收盘价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）

**血缘**：高校论文《From language-model stock rankings to testable economic rules: A computational audit》（Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2610.01213

**冻结文件**：`factors/audit_mom_12_1.json` ｜ **记录 sha**：`c276312ddc59f601`

**待解决**：
- 论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR

## audit_mom_6_1

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`bc5b53fd45f80758` ｜ **冻结**：2026-12-22T07:32:06Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：85.0

**投资逻辑**：6-1个月中期动量。 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。

**定义**：6-1个月中期动量。

**公式**

```
MOM6_1 = close_{t-21}/close_{t-126} - 1
```

- 标准化（ASCII）：`MOM6_1 = close_{t-21}/close_{t-126} - 1`（ok，面板可得：False）

- 原始式：`P_{t-21} / P_{t-126} - 1`
- 出处：arXiv:2610.01213 Table 2 (p.4)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| P | 复权收盘价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）

**血缘**：高校论文《From language-model stock rankings to testable economic rules: A computational audit》（Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2610.01213

**冻结文件**：`factors/audit_mom_6_1.json` ｜ **记录 sha**：`61e6969ee5c8c8a5`

**待解决**：
- 论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR

## audit_reversal_1m

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`72328ca864b25c0d` ｜ **冻结**：2026-12-22T07:32:06Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：85.0

**投资逻辑**：1个月反转，越大代表越弱近期表现。 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。

**定义**：1个月反转，越大代表越弱近期表现。

**公式**

```
REV1M = -(close_t/close_{t-21} - 1)
```

- 标准化（ASCII）：`REV1M = -(close_t/close_{t-21} - 1)`（ok，面板可得：False）

- 原始式：`Negative adjusted return over the latest 21 sessions`
- 出处：arXiv:2610.01213 Table 2 (p.4)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| P | 复权收盘价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）

**血缘**：高校论文《From language-model stock rankings to testable economic rules: A computational audit》（Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2610.01213

**冻结文件**：`factors/audit_reversal_1m.json` ｜ **记录 sha**：`d8994c1086e74aac`

**待解决**：
- 论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR

## audit_small_size

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`26b50455660d9158` ｜ **冻结**：2026-12-22T07:32:06Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：85.0

**投资逻辑**：小市值：越大代表越小流通市值。 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。

**定义**：小市值：越大代表越小流通市值。

**公式**

```
SIZE = -log(float_market_cap)
```

- 标准化（ASCII）：`SIZE = -log(float_market_cap)`（ok，面板可得：False）

- 原始式：`Negative log of floating market capitalization`
- 出处：arXiv:2610.01213 Table 2 (p.4)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| MV | 流通市值 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）

**血缘**：高校论文《From language-model stock rankings to testable economic rules: A computational audit》（Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2610.01213

**冻结文件**：`factors/audit_small_size.json` ｜ **记录 sha**：`d5435dbf52ef54d5`

**待解决**：
- 论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR

## bollinger_zscore

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`ba7d3ff39ae64a92` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：布林带z分数刻画价格相对20日均线的偏离程度，捕捉超买超卖。

**定义**：布林带z分数刻画价格相对20日均线的偏离程度，捕捉超买超卖。

**公式**

```
BBZ = (P - MA_20) / STD_20(P)
```

- 标准化（ASCII）：`BBZ = (P - MA_20) / STD_20(P)`（ok，面板可得：False）

- 原始式：`BBZ = (P - MA_20) / STD_20(P)`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| P | 收盘价 | - |
| MA/STD | 20日滚动均值与标准差 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/bollinger_zscore.json` ｜ **记录 sha**：`21107e23c294f40e`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## book_to_price

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`bfc38654ab1c62c4` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：账面市值比越高（低估值）股票预期收益越高，价值溢价。

**定义**：账面市值比越高（低估值）股票预期收益越高，价值溢价。

**公式**

```
B/P = 每股净资产 / 股价
```

- 标准化（ASCII）：`B/P = bps / close`（ok，面板可得：False）

- 字段：bps, close

- 原始式：`B/P = 每股净资产 / 股价`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| B | 每股净资产(归母) | - |
| P | 收盘价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/book_to_price.json` ｜ **记录 sha**：`8ad2be314b484e30`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## cfo_to_net_income

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`263b74e5ae255f37` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：现金流覆盖利润越高，盈利质量越高（Sloan 应计对立面）。

**定义**：现金流覆盖利润越高，盈利质量越高（Sloan 应计对立面）。

**公式**

```
CFO/NI = 经营活动现金流净额(TTM) / 净利润(TTM)
```

- 标准化（ASCII）：`CFO/NI = cfo_ttm / net_income_ttm`（ok，面板可得：False）

- 字段：cfo_ttm, net_income_ttm

- 原始式：`CFO/NI = 经营活动现金流净额(TTM) / 净利润(TTM)`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CFO | 经营活动现金流净额TTM | - |
| NI | 净利润TTM | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/cfo_to_net_income.json` ｜ **记录 sha**：`1091191b4e5e8c5c`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## ct_state_regression_relative_advantage

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`d83b1b73cb78180f` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P3 ｜ **得分**：84.2

**投资逻辑**：相同收益、区间位置与波动可能来自不同价格过程。本文用当期截面回归估计指标在给定价格状态下的通常水平，再从实际值与拟合值偏离中提取相对优势，把短期反转、中期动量与低波动纳入同一框架。

**定义**：财通（缪铃凯、姚远超）：以「价格状态」为条件做当期截面回归，用残差衡量指标相对优势，统一处理 20 日反转、中期动量与低波动三类指标。

**公式**

```
残差 = 指标实际值 - 截面回归拟合值，回归自变量为价格状态（收益/区间位置/波动）
```

- 标准化（ASCII）：`残差 = 指标实际值 - 截面回归拟合值，回归自变量为价格状态（收益/区间位置/波动）`（unmapped，面板可得：False）

- 原始式：`相对优势 = y - E[y | 价格状态]（当期截面回归残差）`
- 出处：慧博详情页摘要（2026-11-17，26页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| y | 待检验量价指标（反转/动量/低波） | - |
| 价格状态 | 收益+区间位置+波动三维度 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《财通证券-金融工程专题报告：从价格状态识别量价因子的相对优势》（财通证券 缪铃凯，姚远超，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/a251520e36f3e1c08146f1224dd86d37.html

**冻结文件**：`factors/ct_state_regression_relative_advantage.json` ｜ **记录 sha**：`97eda3fa6854acc2`

**待解决**：
- 回归窗口/标准化细节未公开（慧博摘要），需取原文

## current_ratio

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`0cc86f6284bebefb` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：短期偿债能力，越高流动性越安全（但过高或反映资产利用率低）。

**定义**：短期偿债能力，越高流动性越安全（但过高或反映资产利用率低）。

**公式**

```
CR = 流动资产 / 流动负债
```

- 标准化（ASCII）：`CR = current_assets / current_liabilities`（ok，面板可得：False）

- 字段：current_assets, current_liabilities

- 原始式：`CR = 流动资产 / 流动负债`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CA | 流动资产 | - |
| CL | 流动负债 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/current_ratio.json` ｜ **记录 sha**：`7fedeadea09819f5`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## debt_to_asset

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`34ebac41eca1d11c` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：财务杠杆越高，破产风险与再融资压力越大。

**定义**：财务杠杆越高，破产风险与再融资压力越大。

**公式**

```
LEV = 总负债 / 总资产
```

- 标准化（ASCII）：`LEV = total_liabilities / total_assets`（ok，面板可得：False）

- 字段：total_assets, total_liabilities

- 原始式：`LEV = 总负债 / 总资产`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| TL | 总负债 | - |
| TA | 总资产 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/debt_to_asset.json` ｜ **记录 sha**：`14cf84db391afe21`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## delta_gross_margin

- **分类**：成长因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`8087486c3366b101` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：毛利率同比改善体现成本结构优化与竞争优势增强。

**定义**：毛利率同比改善体现成本结构优化与竞争优势增强。

**公式**

```
ΔGM = 毛利率_t - 毛利率_{t-4}
```

- 标准化（ASCII）：`ΔGM = gross_margin_t - gross_margin_{t-4}`（ok，面板可得：True）

- 字段：gross_margin

- 原始式：`ΔGM = 毛利率_t - 毛利率_{t-4}`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| GM | 毛利率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/delta_gross_margin.json` ｜ **记录 sha**：`60e18d58841982c9`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## dividend_yield

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`8c2520a29f4731e5` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：高股息率公司分红可持续且信息质量更高，长期超额收益来源。

**定义**：高股息率公司分红可持续且信息质量更高，长期超额收益来源。

**公式**

```
DY = 近12个月现金分红总额 / 总市值
```

- 标准化（ASCII）：`DY = dividends_ttm / mkt_cap`（ok，面板可得：False）

- 字段：dividends_ttm, mkt_cap

- 原始式：`DY = 近12个月现金分红总额 / 总市值`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| D | 近12月现金分红 | - |
| MV | 总市值 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/dividend_yield.json` ｜ **记录 sha**：`df6893bb90f178b4`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## dividend_yield_rankic

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`df0a744047a119b7` ｜ **冻结**：2026-12-22T07:32:06Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：85.4

**投资逻辑**：股息率具备一定收益排序能力。2015年至2026年Q3，沪深300、中证500和中证1000三大指数股息率因子平均RankIC依次为0.093、0.061、0.063；纯高息组合TOP10年化超额显著。

**定义**：源达信息（吴起涤）：股息率因子 2015—2026Q3 在沪深300/中证500/中证1000 平均 RankIC 0.093 / 0.061 / 0.063；两阶段策略＝先按股息率初筛，再用动量筛选。

**公式**

```
DY = 近12个月现金分红总额 / 总市值（TTM 口径）
```

- 标准化（ASCII）：`DY = dividends_ttm / mkt_cap（TTM 口径）`（partial，面板可得：False）

- 字段：dividends_ttm, mkt_cap

- 原始式：`股息率因子 = 最近一年现金分红 / 总市值`
- 出处：慧博详情页摘要（2026-11-27，12页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| D_12m | 最近12个月累计现金分红 | - |
| MV | 总市值 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**自报指标出处**：慧博详情页摘要：2015年至2026年Q3 三大指数股息率因子平均RankIC依次为0.093、0.061、0.063

**血缘**：券商研报《源达信息-股息率因子的收益特征与两阶段策略：高股息选股中的动量筛选与组合表现》（源达信息 吴起涤，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/787fa4fbf4ce16d424228a9fcc408a9b.html

**冻结文件**：`factors/dividend_yield_rankic.json` ｜ **记录 sha**：`c324ae5550f5fcde`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## dw_candle_five_price_proxy

- **分类**：动量与反转因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`2bb7ab00f03cdb0b` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：reference_only ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：87.4

**重复关系**：与 `kplus_20` 八门指标向量逐位同值（batch_run_32+batch_run_31+batch_run_33_rpv：rank_ic 0.014274 / t 2.53725 / net -0.032754）→ 本行只是留档副本，不入策略池。

**投资逻辑**：传统日收益只用昨收与今收，难以刻画开盘后真实价格路径。本文在第二篇《上下影线，蜡烛好还是威廉好？》基础上，重新审视一根K线的五个关键价格（最高价、最低价…），构造全天涨跌的更好代理变量。

**定义**：KPLUS：以今日收盘价与昨日收盘价为参照的五价影线差（PLUS）减去隔夜收益（NRet）的全天涨跌代理变量，20日均值后市值中性化，月度选股用。

**公式**

```
KPLUS = [(2*C_t - H_t - L_t) - (O_t - C_{t-1})] / C_{t-1}; 月度因子 = neutralize_mv( mean_20d(KPLUS) )
```

- 标准化（ASCII）：`KPLUS = [(2*C_t - H_t - L_t) - (O_t - C_{t-1})] / C_{t-1}; 月度因子 = neutralize_mv( mean_20d(KPLUS) )`（partial，面板可得：True）

- 字段：close, high, low, open, prev_close

- 原始式：`KPLUS = PLUS − NRet = [(2C今 − H今 − L今) − (O今 − C昨)] / C昨；每月月底回溯过去20个交易日，计算每日KPLUS的平均值，再进行市值中性化，得到月度选股因子。`
- 出处：东吴证券《“技术分析拥抱选股因子”系列研究（十七）：全天涨跌的更好代理变量——首部曲，PLUS的新K线》PDF p8 §4.1 因子构造

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| C_t / O_t / H_t / L_t | 当日收盘/开盘/最高/最低价 | - |
| C_{t-1} | 前一交易日收盘价 | - |
| PLUS | 以今日收盘为参照的影线差：(2C今 − H今 − L今)/C昨 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**自报指标出处**：表5 KPLUS标准回测绩效指标（2014/01/01-2024/12/31）：月度IC均值 -0.049、年化ICIR -2.329、月度RankIC均值 -0.049、年化RankICIR -1.977、年化收益25.87%、最大回撤6.04%

**血缘**：券商研报《东吴证券-“技术分析拥抱选股因子”系列研究（十七）：全天涨跌的更好代理变量——首部曲，PLUS的新K线》（东吴证券 高子剑，full_text） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/5dd912d980863ef1d47028c8152240d5.html

**冻结文件**：`factors/dw_candle_five_price_proxy.json` ｜ **记录 sha**：`34a0031508cf4a38`

**待解决**：
- 公式已从 PDF 正文补齐；原文样本截至 2024-12-31，需本地重跑到最新交易日

## dw_e2e_fundamental_nn

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`abd5d62cfd2c2657` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：人工基本面因子的信息在公式写定时即已确定。本文把科目选择与组合方式交给神经网络，从 Wind 三表中按覆盖率筛出 600+ 科目，学习原始财务科目中的增量信号。

**定义**：东吴（于明明、周金铭）深度学习系列之六：端到端基本面因子，跳出手工公式，直接学原始财务科目。

**公式**

```
待公式：端到端神经网络（输入=Wind三表 600+ 原始科目，输出=因子得分），无显式解析式
```

- 标准化（ASCII）：`待公式：端到端神经网络（输入=Wind三表 600+ 原始科目，输出=因子得分），无显式解析式`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：东吴证券-金工专题报告：深度学习系列之六，端到端基本面因子——跳出人工公式，从原始财务科目中学习增量信号，需取 PDF 正文）`
- 出处：慧博详情页摘要（2026-11-27，43页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**自报指标出处**：摘要未给 IC/Sharpe 数值；仅说明从 600+ 科目学习增量信号

**血缘**：券商研报《东吴证券-金工专题报告：深度学习系列之六，端到端基本面因子——跳出人工公式，从原始财务科目中学习增量信号》（东吴证券 于明明，周金铭，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/5ed15ec518d31600f3a880f185ee3975.html

**冻结文件**：`factors/dw_e2e_fundamental_nn.json` ｜ **记录 sha**：`7f35f390ec5c7e14`

**待解决**：
- 网络结构与训练细节未公开（慧博摘要）
- 神经网络因子不可用 calc_expr 单行表达，需存模型卡

## dw_gtr

- **分类**：动量与反转因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`92f36cf2a117f2e5` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：87.4

**投资逻辑**：东吴量化价量类选股因子月度更新：2026 上半年多数价量因子回撤，下半年已收复失地，多空对冲净值创新高；RPV、GTR、UTD 三个价量因子几乎未发生回撤。本期更新 STR、TPS 等因子。

**定义**：换手率变化率的稳定 GTR：日换手率变化率的20日标准差，市值中性化后的月度选股因子。

**公式**

```
GTR = neutralize_mv( std_20d( turnover_t / turnover_{t-1} - 1 ) )（月末计算，横截面市值中性化）
```

- 标准化（ASCII）：`GTR = neutralize_mv( std_20d( turnover_t / turnover_{t-1} - 1 ) )（month_end，cs_industry_mv_neutralize）`（ok，面板可得：True）

- 字段：turnover_rate

- 原始式：`逐日计算换手率变化率，即当日换手率除以前一日换手率再减1。每月月底回溯过去20个交易日，计算日换手率变化率的标准差，并在月末横截面上做市值中性化，得到GTR。`
- 出处：东吴证券《“技术分析拥抱选股因子”2026年10月更新：收复失地，再创新高》PDF p12-13 §7.1 因子构造

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| turnover_t | 当日换手率 | - |
| std_20d | 过去20个交易日的标准差（月末回溯） | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**自报指标出处**：表6 换手率变化率的稳定 GTR 标准回测绩效指标（2014年1月至2026年10月）：月度IC均值 -0.025、年化ICIR -1.82、月度RankIC均值 -0.039、年化RankICIR -2.62、年化收益11.84%、最大回撤5.50%

**血缘**：券商研报《东吴证券-“技术分析拥抱选股因子”2026年10月更新：收复失地，再创新高》（东吴证券 高子剑，full_text） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/6cd16d7a23cc3e03a933be55ef165534.html

**冻结文件**：`factors/dw_gtr.json` ｜ **记录 sha**：`af5122e33c61ca79`

**待解决**：
- 公式已从 PDF 正文补齐；尚需按本地面板落实现

## dw_momentum_volume_adjusted

- **分类**：动量与反转因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`441467c891e88984` ｜ **冻结**：2026-12-22T07:32:06Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：87.4

**投资逻辑**：东吴量化「动量因子切割」研究基础上加入量信息：日内高换手率对应的日内收益提供反转信号，前一交易日高换手率对应的隔夜收益提供动量信号。本文寻找更有效特征加强动量信号。

**定义**：殊途同归聪明版动量 mom_1430_smart：上午/下午“聪明时段”换手率切割的日内收益因子，与 14:31-15:00 换手率切割的隔夜因子，横截面标准化后等权相加的月度动量因子。

**公式**

```
mom_1430_smart = z(day_smart) + z(night_1430); day_smart = z(am_tr_smart_am_ret) + z(pm_tr_smart_pm_ret); night_1430 = z(part1) - z(part5); 聪明指标 = abs(分钟涨跌幅) / sqrt(分钟成交量)，上午/下午各取最大的20%（各24分钟）作为聪明时段
```

- 标准化（ASCII）：`mom_1430_smart = z(day_smart) + z(night_1430); day_smart = z(am_tr_smart_am_ret) + z(pm_tr_smart_pm_ret); night_1430 = z(part1) - z(part5); 聪明指标 = abs(分钟涨跌幅) / sqrt(分钟volume)，上午/下午各取最大的20%（各24分钟）作为聪明时段`（partial，面板可得：True）

- 字段：volume

- 原始式：`分钟“聪明”指标=|分钟股价涨跌幅|/分钟成交量的平方根；每个交易日上下午各筛选聪明指标最大的20%（各24分钟）作为聪明时段，用聪明时段成交量替代原上下午成交量，得到聪明换手率并切割上下午收益率得日内因子，标准化相加得day_smart；隔夜收益按前一交易日14:31-15:00换手率分5组，取第1组与第5组标准化后相减得night_1430；day_smart与night_1430标准化后相加得mom_1430_smart。`
- 出处：东吴证券《“求索动量因子”系列研究（五）：成交量对动量因子的修正》PDF p8/p13/p15/p22-23（§1.2、§1.3.5、§2、§3.2）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| 聪明指标 | |分钟涨跌幅| / sqrt(分钟成交量)，衡量单根分钟K线的知情交易强度 | - |
| day_smart | 聪明时段换手率切割得到的日内因子（上午＋下午标准化相加） | - |
| night_1430 | 14:31-15:00 换手率切割隔夜收益得到的隔夜因子（低换手组 − 高换手组） | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）, A股分钟行情（分钟成交量/涨跌幅、分时段换手率）

**自报指标出处**：表6 改进前后日内因子、动量因子的10分组多空对冲绩效指标：mom_1430_smart IC -0.046、ICIR -2.26、RankIC -0.070、年化收益21.44%、最大回撤7.83%

**血缘**：券商研报《东吴证券-“求索动量因子”系列研究（五）：成交量对动量因子的修正——殊途同归的聪明版（样本外更新）》（东吴证券 高子剑，full_text） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/1491c03a1bf6eda964dd86619cdeadb4.html

**冻结文件**：`factors/dw_momentum_volume_adjusted.json` ｜ **记录 sha**：`5572caf77f24587e`

**待解决**：
- 公式已从 PDF 正文补齐；依赖分钟级行情（分钟成交量/涨跌幅、14:31-15:00 换手率），本地面板仅日频

## dw_rpv

- **分类**：动量与反转因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`660c11de53a4ff37` ｜ **冻结**：2026-12-28T15:51:44Z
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

**冻结文件**：`factors/dw_rpv.json` ｜ **记录 sha**：`f0459dbb295ba180`

**待解决**：
- 已按本地面板落实现并跑完 20 日八门（batch_run_33_rpv，2026-12-25）：7/8 过，只卡 cost_adjusted_return（净年化 −5.52%），rank_ic 0.0213 / t=5.03 / 剔风格留存 91%
- 降级一：面板无 call_auction_turnover 列 → intraday_turnover 直接取 turnover_rate（集合竞价部分按 0）
- 降级二：外层 neutralize_mv 未做（面板无行业列，与 dw_gtr / dw_utd 同处理）
- train_start 改为 2020-02-03（20 日滚动相关最早只能从此日起算），配置 validation_gates_h20_rpv.yaml

## dw_utd

- **分类**：动量与反转因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`b9f90f562dcf2094` ｜ **冻结**：2026-12-22T07:32:06Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：87.4

**投资逻辑**：东吴量化价量类选股因子月度更新：2026 上半年多数价量因子回撤，下半年已收复失地，多空对冲净值创新高；RPV、GTR、UTD 三个价量因子几乎未发生回撤。本期更新 STR、TPS 等因子。

**定义**：换手率分布均匀度 UTD：日内分钟换手率标准差的20日均值调整后水平（20日std / 20日均值），市值中性化后的月度选股因子。

**公式**

```
UTD = neutralize_mv( std_20d(TurnVol_daily) / mean_20d(TurnVol_daily) ); TurnVol_daily = std( 分钟成交量 / 流通股本 )（当日分钟换手率的标准差，月末回溯20交易日）
```

- 标准化（ASCII）：`UTD = neutralize_mv( std_20d(TurnVol_daily) / mean_20d(TurnVol_daily) ); TurnVol_daily = std( 分钟volume / circulation_a )（当日分钟turnover_rate的标准差，月末回溯20交易日）`（partial，面板可得：True）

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

**冻结文件**：`factors/dw_utd.json` ｜ **记录 sha**：`8286282d8ab432f6`

**待解决**：
- 公式已从 PDF 正文补齐；依赖分钟级成交量，本地真值面板目前仅日频，需另取分钟数据

## earnings_growth

- **分类**：成长因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`d5e5b8788ec9b935` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：盈利增长反映基本面改善，市场对增长预期修正滞后。

**定义**：盈利增长反映基本面改善，市场对增长预期修正滞后。

**公式**

```
EG = 归母净利润(TTM)_t / 归母净利润(TTM)_{t-4} - 1
```

- 标准化（ASCII）：`EG = net_income_attr_ttm_t / net_income_attr_ttm_{t-4} - 1`（ok，面板可得：False）

- 字段：net_income_attr_ttm

- 原始式：`EG = 归母净利润(TTM)_t / 归母净利润(TTM)_{t-4} - 1`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| NI | 归母净利润TTM | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/earnings_growth.json` ｜ **记录 sha**：`1a494e16cc05be96`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## earnings_variability

- **分类**：成长因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`0fd1d30b64091f27` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：盈利波动性越高，不确定性溢价使未来收益上行（或为风险代理）。

**定义**：盈利波动性越高，不确定性溢价使未来收益上行（或为风险代理）。

**公式**

```
EVOL = σ(ROE_t, 过去8季)
```

- 标准化（ASCII）：`EVOL = σ(ROE_t, past_8q)`（ok，面板可得：False）

- 原始式：`EVOL = σ(ROE_t, 过去8季)`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| ROE | 季度ROE | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/earnings_variability.json` ｜ **记录 sha**：`3b3c29df2dc8767d`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## earnings_yield

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`3aa62de867d2005a` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：盈利收益率越高，估值越便宜，长期定价偏差修正。

**定义**：盈利收益率越高，估值越便宜，长期定价偏差修正。

**公式**

```
EP = 净利润(TTM) / 总市值
```

- 标准化（ASCII）：`EP = net_income_ttm / mkt_cap`（ok，面板可得：False）

- 字段：net_income_ttm, mkt_cap

- 原始式：`EP = 净利润(TTM) / 总市值`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| E | 归母净利润TTM | - |
| MV | 总市值 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/earnings_yield.json` ｜ **记录 sha**：`a47839856672b844`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## gross_margin

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`27584cec5d1bda4e` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：毛利率高低反映定价权与产品壁垒，Novy-Marx 毛利率溢价。

**定义**：毛利率高低反映定价权与产品壁垒，Novy-Marx 毛利率溢价。

**公式**

```
GM = (营业收入 - 营业成本) / 营业收入
```

- 标准化（ASCII）：`GM = (revenue - operating_cost) / revenue`（ok，面板可得：False）

- 字段：revenue, operating_cost

- 原始式：`GM = (营业收入 - 营业成本) / 营业收入`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| REV | 营业收入TTM | - |
| COGS | 营业成本TTM | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/gross_margin.json` ｜ **记录 sha**：`156846950a39ef53`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## gtja_alpha10

- **分类**：技术/波动与价格 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：gtja191_alpha ｜ **指纹**：`d40537efd9547742` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：当日收益为负时用 20 日收益波动率的平方、为正时用收盘价平方，取 5 日最大值后横截面排序：近期下跌且波动大的股票被排在高位（本身为负向因子）。

**定义**：RANK(MAX(IF(RETURN < 0, STD(RETURN, 20) * STD(RETURN, 20), CLOSE * CLOSE), 5))

**公式**

```
RANK(MAX(IF(RETURN < 0, STD(RETURN, 20) * STD(RETURN, 20), CLOSE * CLOSE), 5))
```

- 标准化（ASCII）：`RANK(MAX(IF(RETURN < 0, STD(RETURN, 20) * STD(RETURN, 20), CLOSE * CLOSE), 5))`（ok，面板可得：True）

- 字段：close

- 原始式：`RANK(MAX(IF(RETURN < 0, STD(RETURN, 20) * STD(RETURN, 20), CLOSE * CLOSE), 5))`
- 出处：Alpha191 公式表（alpha10）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| RETURN | 日收益 | - |
| CLOSE | 收盘价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_34_gtja（20 日口径，本地独立重算）: rank_ic=0.045377, t=8.3583, net_annual=0.021942, coverage=0.993895

**血缘**：公开因子库《国泰君安《Alpha191：短周期价量特征 191 个选股因子》/ 开源复现 wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191》（国泰君安证券金融工程团队，metadata） ← `add_dict_factors.py` ｜ https://github.com/wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191

**冻结文件**：`factors/gtja_alpha10.json` ｜ **记录 sha**：`eb922c8faee79102`

**待解决**：
- 公式来源为国泰君安 Alpha191 公开研报，本地按公开开源实现复现（秩相关核对 1.0000）

## gtja_alpha12

- **分类**：技术/均价偏离 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：gtja191_alpha ｜ **指纹**：`c3a44c0fae34c33c` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：开盘价相对 10 日均价的偏离度排序，乘以收盘价与当日均价（VWAP）距离排序的负值：开盘偏离大、且收盘贴近均价的股票更优。

**定义**：RANK(OPEN - MEAN(TOTAL_TURNOVER / VOLUME, 10)) * (-1 * RANK(ABS(CLOSE - TOTAL_TURNOVER / VOLUME)))

**公式**

```
RANK(OPEN - MEAN(TOTAL_TURNOVER / VOLUME, 10)) * (-1 * RANK(ABS(CLOSE - TOTAL_TURNOVER / VOLUME)))
```

- 标准化（ASCII）：`RANK(OPEN - MEAN(TOTAL_TURNOVER / VOLUME, 10)) * (-1 * RANK(ABS(CLOSE - TOTAL_TURNOVER / VOLUME)))`（ok，面板可得：True）

- 字段：close, open, volume

- 原始式：`RANK(OPEN - MEAN(TOTAL_TURNOVER / VOLUME, 10)) * (-1 * RANK(ABS(CLOSE - TOTAL_TURNOVER / VOLUME)))`
- 出处：Alpha191 公式表（alpha12）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| OPEN | 开盘价 | - |
| CLOSE | 收盘价 | - |
| TOTAL_TURNOVER | 成交额 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_34_gtja（20 日口径，本地独立重算）: rank_ic=0.049787, t=8.6760, net_annual=0.036892, coverage=0.997620

**血缘**：公开因子库《国泰君安《Alpha191：短周期价量特征 191 个选股因子》/ 开源复现 wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191》（国泰君安证券金融工程团队，metadata） ← `add_dict_factors.py` ｜ https://github.com/wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191

**冻结文件**：`factors/gtja_alpha12.json` ｜ **记录 sha**：`c32ac6b267ae4b7e`

**待解决**：
- 公式来源为国泰君安 Alpha191 公开研报，本地按公开开源实现复现（秩相关核对 1.0000）

## gtja_alpha16

- **分类**：技术/量价相关性 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：gtja191_alpha ｜ **指纹**：`31fe92571c766443` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：成交量横截面秩与均价（成交额/成交量）横截面秩的 5 日相关系数，取 5 日最大值取负：放量与均价走高的同步性越强，未来越弱。

**定义**：-1 * MAX(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5), 5)

**公式**

```
-1 * MAX(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5), 5)
```

- 标准化（ASCII）：`-1 * MAX(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5), 5)`（ok，面板可得：True）

- 字段：volume

- 原始式：`-1 * MAX(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5), 5)`
- 出处：Alpha191 公式表（alpha16）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| VOLUME | 成交量 | - |
| TOTAL_TURNOVER | 成交额 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_34_gtja（20 日口径，本地独立重算）: rank_ic=0.027187, t=8.2201, net_annual=0.009646, coverage=0.908825

**血缘**：公开因子库《国泰君安《Alpha191：短周期价量特征 191 个选股因子》/ 开源复现 wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191》（国泰君安证券金融工程团队，metadata） ← `add_dict_factors.py` ｜ https://github.com/wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191

**冻结文件**：`factors/gtja_alpha16.json` ｜ **记录 sha**：`2bb01680d520c924`

**待解决**：
- 公式来源为国泰君安 Alpha191 公开研报，本地按公开开源实现复现（秩相关核对 1.0000）

## gtja_alpha5

- **分类**：技术/量价相关性 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：gtja191_alpha ｜ **指纹**：`60a934cc997fd668` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：成交量 5 日时序秩与最高价 5 日时序秩的 5 日相关系数，取 3 日最大值再取负：量价短期同向共振越强的股票，未来 20 日越弱。

**定义**：-1 * MAX(CORR(TS_RANK(VOLUME, 5), TS_RANK(HIGH, 5), 5), 3)

**公式**

```
-1 * MAX(CORR(TS_RANK(VOLUME, 5), TS_RANK(HIGH, 5), 5), 3)
```

- 标准化（ASCII）：`-1 * MAX(CORR(TS_RANK(VOLUME, 5), TS_RANK(HIGH, 5), 5), 3)`（ok，面板可得：True）

- 字段：high, volume

- 原始式：`-1 * MAX(CORR(TS_RANK(VOLUME, 5), TS_RANK(HIGH, 5), 5), 3)`
- 出处：Alpha191 公式表（alpha5）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| VOLUME | 成交量 | - |
| HIGH | 最高价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_34_gtja（20 日口径，本地独立重算）: rank_ic=0.035780, t=8.1287, net_annual=0.069630, coverage=0.898235

**血缘**：公开因子库《国泰君安《Alpha191：短周期价量特征 191 个选股因子》/ 开源复现 wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191》（国泰君安证券金融工程团队，metadata） ← `add_dict_factors.py` ｜ https://github.com/wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191

**冻结文件**：`factors/gtja_alpha5.json` ｜ **记录 sha**：`0305c76f1fc24edc`

**待解决**：
- 公式来源为国泰君安 Alpha191 公开研报，本地按公开开源实现复现（秩相关核对 1.0000）

## hf_dividend_multi_factor_score

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`262ebf609d375bec` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：中证红利按股息率加权选样，只看「分红多少」，分红可持续性、估值是否过热、波动是否可控都未纳入。本文从这三处缺口自建打分框架，在当月成分股内选综合得分最高者。

**定义**：华福（王程畅等）：红利股增强——在中证红利成分内，用「分红可持续性 + 估值不过热 + 波动可控」三维打分，弥补股息率单维选样的缺口。

**公式**

```
综合得分 = w1·分红可持续性 + w2·估值(不过热) + w3·低波动（三因子打分，权重摘要未给）
```

- 标准化（ASCII）：`综合得分 = w1·分红可持续性 + w2·估值(不过热) + w3·低波动（三因子打分，权重摘要未给）`（unmapped，面板可得：False）

- 原始式：`摘要未给出算式（原文：华福证券-高股息成分股的多因子优选——红利股增强研究，需取 PDF 正文）`
- 出处：慧博详情页摘要（2026-12-04，21页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**自报指标出处**：摘要未给 IC/超额数值

**血缘**：券商研报《华福证券-高股息成分股的多因子优选——红利股增强研究》（华福证券 王程畅，李杨，赵馨，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/818046d704d78401a7ecf425a779ca40.html

**冻结文件**：`factors/hf_dividend_multi_factor_score.json` ｜ **记录 sha**：`19f4cd3e534545b1`

**待解决**：
- 三因子具体代理变量与权重未公开（慧博摘要）

## hibor_137936ad

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`bbff689fa1919b30` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：摘要 过去一周，国内主要市场指数上证50、沪深300、中证500和中证1000涨跌幅分别为-0.42%、-1.39%、1.64%和1.46%。中信行业指数跌多涨少。计算机、食品饮料、综合金融、国防军工、电子等10个行业指数上涨，其中计算机行业指数涨幅最大，周涨幅达5.47%。通信、传媒...

**定义**：摘要 过去一周，国内主要市场指数上证50、沪深300、中证500和中证1000涨跌幅分别为-0.42%、-1.39%、1.64%和1.46%。中信行业指数跌多涨少。计算机、食品饮料、综合金融、国防军工、电子等10个行业指数上涨，其中计算机行业指数涨幅最大，周涨幅达5.47%。通信、传媒...

**公式**

```
待公式：国金证券-量化观市：MiniMax M4发布，重回国产大模型第一梯队（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-量化观市：MiniMax M4发布，重回国产大模型第一梯队（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-量化观市：MiniMax M4发布，重回国产大模型第一梯队，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-08，12页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-量化观市：MiniMax M4发布，重回国产大模型第一梯队》（国金证券 高智威，胡正阳，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/d270199996123c3346699227a1d26e69.html

**冻结文件**：`factors/hibor_137936ad.json` ｜ **记录 sha**：`ec98b3901053fdd8`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_2649a08c

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`2840640416ab4fcd` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：86.52

**投资逻辑**：港股市场11月概览：成交放量回升，板块极致分化 2026年以来（截至11月30日），恒生指数累计下跌10.6%，上证指数下跌7.4%。横向对比全球市场，2026年以来美股表现依旧亮眼，标普500与纳斯达克分别累计上涨7.5%和5.3%；而恒生科技指数受美债收益率高企以及互联网和车企盈利...

**定义**：港股市场11月概览：成交放量回升，板块极致分化 2026年以来（截至11月30日），恒生指数累计下跌10.6%，上证指数下跌7.4%。横向对比全球市场，2026年以来美股表现依旧亮眼，标普500与纳斯达克分别累计上涨7.5%和5.3%；而恒生科技指数受美债收益率高企以及互联网和车企盈利...

**公式**

```
待公式：开源证券-金融工程定期：港股量化，11月组合超额0.15%，12月组合维持大盘价值（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：开源证券-金融工程定期：港股量化，11月组合超额0.15%，12月组合维持大盘价值（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：开源证券-金融工程定期：港股量化，11月组合超额0.15%，12月组合维持大盘价值，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-03，9页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《开源证券-金融工程定期：港股量化，11月组合超额0.15%，12月组合维持大盘价值》（开源证券 魏建榕，傅开波，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/1655388beb7d96c8931c3acbcffb49ec.html

**冻结文件**：`factors/hibor_2649a08c.json` ｜ **记录 sha**：`07bc0e5c79481542`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_28b302d8

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`5dac0c5e3655d180` ｜ **冻结**：2026-12-28T05:51:11Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：选股方法 我们使用大语言模型生成交易规则+人工可解释组合的选股组合构造方式。首先通过大模型生成数百条有效的选股技术形态，作为交易规则。再按照行为学分类选出历史风险调整收益最...

**定义**：选股方法 我们使用大语言模型生成交易规则+人工可解释组合的选股组合构造方式。首先通过大模型生成数百条有效的选股技术形态，作为交易规则。再按照行为学分类选出历史风险调整收益最...

**公式**

```
待公式：华西证券-大模型生成式技术形态选股组合（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：华西证券-大模型生成式技术形态选股组合（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：华西证券-大模型生成式技术形态选股组合，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-23，7页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《华西证券-大模型生成式技术形态选股组合》（华西证券 张立宁，杨国平，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/7c210e5c8ea38729749714dcf3e6051c.html

**冻结文件**：`factors/hibor_28b302d8.json` ｜ **记录 sha**：`06afda01a2c7df8e`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_2ac8fb20

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`1f4230d4d26b3567` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：核心观点 本周市场指数表现：截至2026-11-20，本周上证指数下跌2.77%，深证成指下跌6.49%，沪深300下跌1.54%，市场参与度低成交低迷，小市值股票跌幅较大。 从估值分位点来看，宽基指数中，上证指数PB近十年分位点为8.3%，深证成指近十年分位点为12.4%，...

**定义**：核心观点 本周市场指数表现：截至2026-11-20，本周上证指数下跌2.77%，深证成指下跌6.49%，沪深300下跌1.54%，市场参与度低成交低迷，小市值股票跌幅较大。 从估值分位点来看，宽基指数中，上证指数PB近十年分位点为8.3%，深证成指近十年分位点为12.4%，...

**公式**

```
待公式：财通证券-市场成交低迷，公募指增超额分化严重（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：财通证券-市场成交低迷，公募指增超额分化严重（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：财通证券-市场成交低迷，公募指增超额分化严重，需取 PDF 正文）`
- 出处：慧博摘要（2026-11-20，13页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《财通证券-市场成交低迷，公募指增超额分化严重》（财通证券 缪铃凯，韩乾，姚远超，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/c980f6295846f3b22d44a77531bc7054.html

**冻结文件**：`factors/hibor_2ac8fb20.json` ｜ **记录 sha**：`740882903889aa03`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_2df0d385

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`63d4c0a95d41ff0a` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：本文从市场共同信息与股票间联动关系出发，将全市场股票视为相互关联的网络系统，构建“个股收益共振因子”（PC1）与“股票关联中心性因子”（Katz）。 PC1基于收益加权二阶...

**定义**：本文从市场共同信息与股票间联动关系出发，将全市场股票视为相互关联的网络系统，构建“个股收益共振因子”（PC1）与“股票关联中心性因子”（Katz）。 PC1基于收益加权二阶...

**公式**

```
待公式：西南证券-因子选股系列：收益共振与网络中心性因子研究（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：西南证券-因子选股系列：收益共振与网络中心性因子研究（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：西南证券-因子选股系列：收益共振与网络中心性因子研究，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-18，21页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《西南证券-因子选股系列：收益共振与网络中心性因子研究》（西南证券 郑琳琳，盛宝丹，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/58855bf35247b03ecb802fbd8a506155.html

**冻结文件**：`factors/hibor_2df0d385.json` ｜ **记录 sha**：`0c3382267d3c434b`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_34fa0816

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`f5dd10ac6c7661ca` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：市场概况 11月国内权益指数走势分化。中证500上涨4.89%，上证50上涨3.97%，沪深300上涨3.23%，万得全A上涨2.89%，中证1000上涨1.68%，中证2000上涨1.08%，万得微盘股下跌4.34%。债券中，国债(7-10年)上涨0.48%，国债(3-5年)上涨0....

**定义**：市场概况 11月国内权益指数走势分化。中证500上涨4.89%，上证50上涨3.97%，沪深300上涨3.23%，万得全A上涨2.89%，中证1000上涨1.68%，中证2000上涨1.08%，万得微盘股下跌4.34%。债券中，国债(7-10年)上涨0.48%，国债(3-5年)上涨0....

**公式**

```
待公式：国金证券-量化配置视野：AI模型12月提升恒生指数和德国DAX配置比例（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-量化配置视野：AI模型12月提升恒生指数和德国DAX配置比例（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-量化配置视野：AI模型12月提升恒生指数和德国DAX配置比例，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-06，12页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-量化配置视野：AI模型12月提升恒生指数和德国DAX配置比例》（国金证券 高智威，胡正阳，聂博洋，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/d7d41ed6dffb151cb6405648caddecfe.html

**冻结文件**：`factors/hibor_34fa0816.json` ｜ **记录 sha**：`7ab6dc0420b1fbe8`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_35be6f44

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`80355ba14375b017` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：中证综合债净价指数 指数看空信号于2026/11/13发出，信号发出当天短中期上行结构转弱、均线支撑失守，形态层面的支撑逐一失效。 未来转入看多需要冷静期已满、收盘收复基准均线、技术形态健康得分越过恢复线三者同时成立。当前技术形态健康得分高于恢复线，但价格条件未满足，且冷静期...

**定义**：中证综合债净价指数 指数看空信号于2026/11/13发出，信号发出当天短中期上行结构转弱、均线支撑失守，形态层面的支撑逐一失效。 未来转入看多需要冷静期已满、收盘收复基准均线、技术形态健康得分越过恢复线三者同时成立。当前技术形态健康得分高于恢复线，但价格条件未满足，且冷静期...

**公式**

```
待公式：华西证券-债券指数技术分析择时观点（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：华西证券-债券指数技术分析择时观点（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：华西证券-债券指数技术分析择时观点，需取 PDF 正文）`
- 出处：慧博摘要（2026-11-16，8页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《华西证券-债券指数技术分析择时观点》（华西证券 张立宁，杨国平，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/51ff86bb1bd1e834bc3a7844d1a9137d.html

**冻结文件**：`factors/hibor_35be6f44.json` ｜ **记录 sha**：`59346e7289f782ff`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_3e41f407

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`8ff57c87a5d36e19` ｜ **冻结**：2026-12-22T07:02:16Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：主要市场及行业指数表现 过去一个月，国内主要市场指数普涨，中证500、上证50、沪深300、国证2000、中证1000分别上涨4.89%、3.97%、3.23%、1.71%、1.68%。行业指数上涨偏多，在中信一级行业中有17个行业上涨，电子、计算机、家电、传媒、通信等行业指数涨幅靠前...

**定义**：主要市场及行业指数表现 过去一个月，国内主要市场指数普涨，中证500、上证50、沪深300、国证2000、中证1000分别上涨4.89%、3.97%、3.23%、1.71%、1.68%。行业指数上涨偏多，在中信一级行业中有17个行业上涨，电子、计算机、家电、传媒、通信等行业指数涨幅靠前...

**公式**

```
待公式：国金证券-量化行业配置：行业基本面与预期类因子表现回暖（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-量化行业配置：行业基本面与预期类因子表现回暖（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-量化行业配置：行业基本面与预期类因子表现回暖，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-05，11页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-量化行业配置：行业基本面与预期类因子表现回暖》（国金证券 高智威，胡正阳，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/1ecc868126fdbea196a10a7e48877215.html

**冻结文件**：`factors/hibor_3e41f407.json` ｜ **记录 sha**：`4ccc9f421e923485`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_45ca8e9d

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`64e359defdb5f271` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：摘要 过去一周，国内主要市场指数上证50、沪深300、中证500和中证1000涨跌幅分别为-0.40%、0.11%、-0.13%、-0.08%。中信行业指数中，通信、汽车、...

**定义**：摘要 过去一周，国内主要市场指数上证50、沪深300、中证500和中证1000涨跌幅分别为-0.40%、0.11%、-0.13%、-0.08%。中信行业指数中，通信、汽车、...

**公式**

```
待公式：国金证券-量化观市：Gemini Helium发布，提升多智能体并行效率（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-量化观市：Gemini Helium发布，提升多智能体并行效率（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-量化观市：Gemini Helium发布，提升多智能体并行效率，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-22，12页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-量化观市：Gemini Helium发布，提升多智能体并行效率》（国金证券 高智威，胡正阳，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/e09ec86fecf6bb08d025c37dfbe83162.html

**冻结文件**：`factors/hibor_45ca8e9d.json` ｜ **记录 sha**：`49b0f22a9a6aa0c4`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_461460d7

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`5cb03b8b7243d1c6` ｜ **冻结**：2026-12-22T06:59:32Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：公募基金仓位及行业配置高频探测：截至2026年11月13日，全市场主动权益基金平均仓位78.60%，较于上一周仓位基本没有变化。 分行业来看，最近一周主动权益基金主要加仓医药、商贸零售、纺织服装等行业，仓位分别上升0.15%、0.15%、0.13%；最近一周主动权益基金主要减仓电子、通...

**定义**：公募基金仓位及行业配置高频探测：截至2026年11月13日，全市场主动权益基金平均仓位78.60%，较于上一周仓位基本没有变化。 分行业来看，最近一周主动权益基金主要加仓医药、商贸零售、纺织服装等行业，仓位分别上升0.15%、0.15%、0.13%；最近一周主动权益基金主要减仓电子、通...

**公式**

```
待公式：西南证券-因子表现跟踪与基金仓位探测周跟踪：因子表现跟踪与基金仓位高频探测（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：西南证券-因子表现跟踪与基金仓位探测周跟踪：因子表现跟踪与基金仓位高频探测（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：西南证券-因子表现跟踪与基金仓位探测周跟踪：因子表现跟踪与基金仓位高频探测，需取 PDF 正文）`
- 出处：慧博摘要（2026-11-16，15页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《西南证券-因子表现跟踪与基金仓位探测周跟踪：因子表现跟踪与基金仓位高频探测》（西南证券 郑琳琳，祝晨宇，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/c3ff47f8b90384bc02562cb7d3a39021.html

**冻结文件**：`factors/hibor_461460d7.json` ｜ **记录 sha**：`f9c670747ac8225a`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_5009ec05

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`2a4769975f935604` ｜ **冻结**：2026-12-28T05:51:11Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：86.52

**投资逻辑**：中国全天候策略需要进行本土化改进 经典全天候策略以增长和通胀组织宏观风险。将其应用于中国市场，需要结合本土资产工具、权益结构和融资条件调整配置。本文构建“三维定舵、双轮增强...

**定义**：中国全天候策略需要进行本土化改进 经典全天候策略以增长和通胀组织宏观风险。将其应用于中国市场，需要结合本土资产工具、权益结构和融资条件调整配置。本文构建“三维定舵、双轮增强...

**公式**

```
待公式：开源证券-三维定舵双轮增强：全天候策略的本土化构建——大类资产配置研究系列（20）（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：开源证券-三维定舵双轮增强：全天候策略的本土化构建——大类资产配置研究系列（20）（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：开源证券-三维定舵双轮增强：全天候策略的本土化构建——大类资产配置研究系列（20），需取 PDF 正文）`
- 出处：慧博摘要（2026-12-25，17页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《开源证券-三维定舵双轮增强：全天候策略的本土化构建——大类资产配置研究系列（20）》（开源证券 魏建榕，傅开波，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/2cbb0fa286d341c59070f5d12d6ad434.html

**冻结文件**：`factors/hibor_5009ec05.json` ｜ **记录 sha**：`961f29977d21617f`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_54649b0a

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`1c06ae6a0da026ee` ｜ **冻结**：2026-12-22T06:59:32Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：摘要 公募基金仓位及行业配置高频探测 截至2026年11月27日，全市场主动权益基金平均仓位77.95%，较于上一周仓位小幅下降0.25%，较一个月前仓位下降2.11%。 分行业来看，最近一周主动权益基金主要加仓银行、传媒、石油石化等行业，仓位分别上升0.16%、0...

**定义**：摘要 公募基金仓位及行业配置高频探测 截至2026年11月27日，全市场主动权益基金平均仓位77.95%，较于上一周仓位小幅下降0.25%，较一个月前仓位下降2.11%。 分行业来看，最近一周主动权益基金主要加仓银行、传媒、石油石化等行业，仓位分别上升0.16%、0...

**公式**

```
待公式：西南证券-周度量化信号跟踪：因子表现、基金仓位及A股择时（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：西南证券-周度量化信号跟踪：因子表现、基金仓位及A股择时（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：西南证券-周度量化信号跟踪：因子表现、基金仓位及A股择时，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-01，12页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《西南证券-周度量化信号跟踪：因子表现、基金仓位及A股择时》（西南证券 郑琳琳，王天业，祝晨宇，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/391b936a4118ed3d224524a9830e938b.html

**冻结文件**：`factors/hibor_54649b0a.json` ｜ **记录 sha**：`5201b12dddf0f7d2`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_55a9c538

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`786ac869838193c9` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：目标导向的量化研究员Skills设计 量化研究的核心难点，在于将零散的策略灵感转化为可独立检验、可反复复现的研究任务。网页聊天适合梳理思路与生成代码，具备文件与执行权限的AIAgent能够进一步读取数据、运行回测并排查报错，但二者均难以保证多轮试验中的口径一致。在此基础上，量化研究员S...

**定义**：目标导向的量化研究员Skills设计 量化研究的核心难点，在于将零散的策略灵感转化为可独立检验、可反复复现的研究任务。网页聊天适合梳理思路与生成代码，具备文件与执行权限的AIAgent能够进一步读取数据、运行回测并排查报错，但二者均难以保证多轮试验中的口径一致。在此基础上，量化研究员S...

**公式**

```
待公式：国金证券-大模型赋能投研系列之三十五：量化研究员Skills与策略自主迭代Agent（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-大模型赋能投研系列之三十五：量化研究员Skills与策略自主迭代Agent（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-大模型赋能投研系列之三十五：量化研究员Skills与策略自主迭代Agent，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-04，19页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-大模型赋能投研系列之三十五：量化研究员Skills与策略自主迭代Agent》（国金证券 高智威，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/f6d521bc3280a7b9641a137625cf7156.html

**冻结文件**：`factors/hibor_55a9c538.json` ｜ **记录 sha**：`408ed921d7e13cf3`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_604126a9

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`0b8e11d128738ca4` ｜ **冻结**：2026-12-22T06:52:54Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：核心观点：A股情绪指数抬升，港股情绪指数下降，上证50、沪深300、中证500和中证1000的VIX下降，对A股的择时仓位为看多。最近一周“煤炭”、“建材”、“商贸零售”、“房地产”和“交通运输”行业的机构关注度在提升。当前家电和食品饮料行业处于触发拥挤指标阈值的状态（流动性）。2026年12月...

**定义**：核心观点：A股情绪指数抬升，港股情绪指数下降，上证50、沪深300、中证500和中证1000的VIX下降，对A股的择时仓位为看多。最近一周“煤炭”、“建材”、“商贸零售”、“房地产”和“交通运输”行业的机构关注度在提升。当前家电和食品饮料行业处于触发拥挤指标阈值的状态（流动性）。2026年12月...

**公式**

```
待公式：华福证券-另类投资策略定期跟踪：A股情绪回暖，黄金看多因素增加（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：华福证券-另类投资策略定期跟踪：A股情绪回暖，黄金看多因素增加（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：华福证券-另类投资策略定期跟踪：A股情绪回暖，黄金看多因素增加，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-17，23页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《华福证券-另类投资策略定期跟踪：A股情绪回暖，黄金看多因素增加》（华福证券 王程畅，李杨，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/7d3857d87bd02600eb6a0f48e469c24d.html

**冻结文件**：`factors/hibor_604126a9.json` ｜ **记录 sha**：`114f715463fc4de4`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_6710cd74

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`0c578ee831eacd5c` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：86.52

**投资逻辑**：截至2026年11月16日，近1月可转债等权指数（889033.WI）下跌2.88%，可转债高价指数（889041.WI）下跌5.06%，中价指数（889042.WI）下跌1.55%，低价指数（889043.WI）下跌2.39%，可转债正股等权指数（889035.WI）下跌5.20%。...

**定义**：截至2026年11月16日，近1月可转债等权指数（889033.WI）下跌2.88%，可转债高价指数（889041.WI）下跌5.06%，中价指数（889042.WI）下跌1.55%，低价指数（889043.WI）下跌2.39%，可转债正股等权指数（889035.WI）下跌5.20%。...

**公式**

```
待公式：开源证券-金融工程定期：11月转债配置，市场回撤释放估值压力，关注偏债低估风格（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：开源证券-金融工程定期：11月转债配置，市场回撤释放估值压力，关注偏债低估风格（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：开源证券-金融工程定期：11月转债配置，市场回撤释放估值压力，关注偏债低估风格，需取 PDF 正文）`
- 出处：慧博摘要（2026-11-18，11页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《开源证券-金融工程定期：11月转债配置，市场回撤释放估值压力，关注偏债低估风格》（开源证券 魏建榕，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/6ba81844ce99dece60664bdacbae56b4.html

**冻结文件**：`factors/hibor_6710cd74.json` ｜ **记录 sha**：`e9d2cdd14579ce97`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_6cebfdfe

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`b379a70bd7f4f110` ｜ **冻结**：2026-12-22T07:32:06Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：84.4

**投资逻辑**：市场复盘：行情节奏与指标状态各异，宽基择时需以趋势确认为主线、结合多维信息。以沪深300为例，2014年6月以来的九个阶段既有短期急涨急跌，也有长周期上行和调整。2015年6月12日至8月26日下跌43.3%，历时52个交易日；2021年2月10日至2024年2月5日下跌44.9%，持续724个...

**定义**：指数四维状态择时：趋势（均线位置、唐奇安通道位置）、广度（RDSI）、拥挤（成交额占比）、波动（下行波动比 DR、ATR 波幅）四个维度各投一票，按有效票数给出空仓/半仓/满仓三档基础仓位；估值层再按高估读数压缩仓位。原文对沪深300/中证500/中证1000/创业板指分别择时。

**公式**

```
四维投票 → 基础仓位（空仓/半仓/满仓三档）；票源：趋势 = MA位置 C/MA(m)-1 与 唐奇安通道位置 (C-LL)/(HH-LL)；广度 = RDSI = Σ_i MV_i * 1[ret_i > median(ret_中证全指)] / Σ_i MV_i；拥挤 = 成交额占比 A_t / A_t(全A)；波动 = 下行波动比 DR = 下行波动/总波动、整体波幅 ATR = MA(TR,n)/C；估值层不投票，仅在基础仓位上额外压缩高估暴露
```

- 标准化（ASCII）：`四维投票 → 基础仓位（空仓/半仓/满仓三档）；票源：趋势 = MA位置 C/MA(m)-1 与 唐奇安通道位置 (C-LL)/(HH-LL)；广度 = RDSI = Σ_i MV_i * 1[ret_i > median(ret_中证全指)] / Σ_i MV_i；拥挤 = total_turnover占比 A_t / A_t(全A)；波动 = 下行波动比 DR = 下行波动/总波动、整体波幅 ATR = MA(TR,n)/C；估值层不投票，only_if在基础仓位上额外压缩高估暴露`（partial，面板可得：True）

- 字段：total_turnover

- 原始式：`表：四维状态刻画的因子构成与算法说明——趋势：均线位置 C/MA(m)-1；唐奇安通道位置 (C−LL)/(HH−LL)；广度：相对扩散指数 RDSI（个股收益高于中证全指成分同期收益中位数记1否则记0，再按指数内总市值权重加总）；拥挤：成交额占比 A_t/A_t^全A；波动：下行波动比 DR=下行波动/总波动；整体波幅 ATR=MA(TR,n)/C。合成规则：趋势、广度、拥挤度、波动各占一票，按有效票数形成空仓/半仓/满仓三档基础仓位；估值层不参与投票，在基础仓位之上按高估状态额外压缩仓位，形成最终每日仓位。`
- 出处：华福证券《由指数四维状态驱动宽基择时》PDF p9「四维状态刻画的因子构成与算法说明」表、p35 策略总体框架

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| C / MA(m) | 收盘价 / m日均线；C/MA(m)-1 衡量相对均线偏离 | - |
| LL / HH | 近窗口最低 / 最高收盘价（唐奇安通道上下沿） | - |
| RDSI | 相对扩散指数：成分股跑赢中证全指中位数的市值加权占比 | - |
| DR | 下行波动 / 总波动 | - |
| ATR | MA(TR,n)/C，真实波幅区间均值与当日收盘价之比 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）, 指数日频行情与成分股权重（收盘/最高/最低、成交额、流通市值）

**自报指标出处**：p41 四指数择时策略与指数基准全区间业绩：沪深300 择时年化 8.90% / 基准 3.38%，夏普 0.875 vs 0.263，最大回撤 -17.52% vs -46.06%；中证500 10.93% vs 2.43%；中证1000 12.28% vs 0.37%；创业板指 13.22% vs 4.38%

**血缘**：券商研报《华福证券-由指数四维状态驱动宽基择时》（华福证券 李杨，赵馨，full_text） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/37ff645786840dba7f6cd06a80f33a82.html

**冻结文件**：`factors/hibor_6cebfdfe.json` ｜ **记录 sha**：`5bdddac3d5d5982e`

**待解决**：
- 公式已从 PDF 正文补齐（p9 算法表）；四条指数分别有一套阈值参数，需人工定 用哪一条
- 属择时/仓位策略（非横截面选股因子），evidence_tier=single_factor_portfolio；能否进八门需按截面口径另定

## hibor_7655819b

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`49c4fc11194e31db` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：摘要 过去一周，国内主要市场指数上证50、沪深300、中证500和中证1000涨跌幅分别为-0.42%、-1.39%、1.64%和1.46%。中信行业指数跌多涨少。计算机、食品饮料、综合金融、国防军工、电子等10个行业指数上涨，其中计算机行业指数涨幅最大,周涨幅达5.47%。石油石化、...

**定义**：摘要 过去一周，国内主要市场指数上证50、沪深300、中证500和中证1000涨跌幅分别为-0.42%、-1.39%、1.64%和1.46%。中信行业指数跌多涨少。计算机、食品饮料、综合金融、国防军工、电子等10个行业指数上涨，其中计算机行业指数涨幅最大,周涨幅达5.47%。石油石化、...

**公式**

```
待公式：国金证券-量化观市：GPT~6.3 Astra发布，音视频理解与长任务能力增强（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-量化观市：GPT~6.3 Astra发布，音视频理解与长任务能力增强（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-量化观市：GPT~6.3 Astra发布，音视频理解与长任务能力增强，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-15，12页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-量化观市：GPT~6.3 Astra发布，音视频理解与长任务能力增强》（国金证券 高智威，胡正阳，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/47c94d2f908aa97d6a4afad7d3131906.html

**冻结文件**：`factors/hibor_7655819b.json` ｜ **记录 sha**：`49bbdd911f674627`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_7fca5139

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`e46d4642d2ccab4f` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：◆主要宽基指数近期平均成交量增减幅度：统计近3个交易日日均成交量相较各自近一年日均成交量，中小100降幅最小，降低幅度为-4.66%。统计近1个月日均成交量相较各自近一年日均成交量，上证50降幅最小，降低幅度为-11.87%。 ◆近10个交易日极端走势数据明细：从市场近10个交易日涨停...

**定义**：◆主要宽基指数近期平均成交量增减幅度：统计近3个交易日日均成交量相较各自近一年日均成交量，中小100降幅最小，降低幅度为-4.66%。统计近1个月日均成交量相较各自近一年日均成交量，上证50降幅最小，降低幅度为-11.87%。 ◆近10个交易日极端走势数据明细：从市场近10个交易日涨停...

**公式**

```
待公式：江海证券-市场主要宽基指数、极端走势及股指期货表现——市场情绪及择时系列报告（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：江海证券-市场主要宽基指数、极端走势及股指期货表现——市场情绪及择时系列报告（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：江海证券-市场主要宽基指数、极端走势及股指期货表现——市场情绪及择时系列报告，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-08，11页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《江海证券-市场主要宽基指数、极端走势及股指期货表现——市场情绪及择时系列报告》（江海证券 刘晓杰，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/58678a8071e63392de21bd889fb54254.html

**冻结文件**：`factors/hibor_7fca5139.json` ｜ **记录 sha**：`c0e6e0a479dd1383`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_8865bfb1

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`369aeeec0f68c003` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：87.4

**投资逻辑**：复盘2012年以来A股行业表现，不同市场阶段行业收益分化显著，领先行业呈现明显的阶段性特征。2013年，移动互联网产业快速发展，传媒行业全年上涨107.02%，而煤炭行业受需求偏弱等因素影响下跌42.66%，两者收益相差149.68个百分点；2018年市场整体调整期间，社会服务行业下跌10.61...

**定义**：四模块行业轮动：成长景气、估值吸引力、趋势动量、成交微观结构四个模块各自横截面排名归一化后等权（各 25%）合成综合评分，取申万一级前 5 / 二级前 10 行业等权持有；在此基础上再结合市场风格判断调整行业评分。

**公式**

```
综合评分 = rank_normalize( 0.25*成长景气 + 0.25*估值吸引力 + 0.25*趋势动量 + 0.25*成交微观结构 )，各模块先做横截面排名归一化；成长景气 = 盈利增长及预期变化类指标；估值吸引力 = EP（单季及TTM，含原始与历史标准化）+ FCF/EV + NCFP历史标准化；趋势动量 = 价格趋势强度与持续性类指标；成交微观结构 = 量价协同（放量上涨频次及涨跌阶段收益）+ 价格偏离（负向）+ 成交集聚（负向）；行业池 申万一级/二级，取前5名（一级）/前10名（二级）等权，月频或周频调仓
```

- 标准化（ASCII）：`综合评分 = rank_normalize( 0.25*成长景气 + 0.25*估值吸引力 + 0.25*趋势动量 + 0.25*成交微观结构 )，各模块先做横截面排名归一化；成长景气 = 盈利增长及预期变化类指标；估值吸引力 = EP（单季及TTM，含原始与历史标准化）+ FCF/EV + NCFP历史标准化；趋势动量 = 价格趋势强度与持续性类指标；成交微观结构 = 量价协同（放量上涨频次及涨跌阶段收益）+ 价格偏离（负向）+ 成交集聚（负向）；行业池 申万一级/二级，取前5名（一级）/前10名（二级）等权，月频或周频调仓`（unmapped，面板可得：False）

- 原始式：`p10 表4 估值吸引力模块因子构成：盈利收益率（单季及 TTM 盈利收益率 EP，涵盖原始水平与历史标准化等口径）；自由现金流估值（单季自由现金流相对企业价值 FCF/EV）；净现金流估值（TTM 净现金流市值比 NCFP 的历史标准化值）。p12 表8 成交微观结构模块因子构成：量价协同特征（放量上涨频次及放量上涨、下跌阶段的收益表现）；价格偏离特征（短期价格偏离强度，采用负向处理）；成交集聚特征（成交量分布的集中程度，采用负向处理）。p14：将成长景气、估值吸引力、趋势动量、成交微观结构的归一化评分分别赋予 25% 的权重，等权汇总后再次进行横截面排名归一化，形成综合评分。`
- 出处：东吴证券《资产配置系列之三：如何构建统一的风格轮动和行业配置框架？》PDF p10 表4（估值吸引力）、p12 表8（成交微观结构）、p14 四模块合成规则、p14 表10 RankIC

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| EP | 盈利收益率（单季及 TTM，含原始与历史标准化口径） | - |
| FCF/EV | 单季自由现金流 / 企业价值 | - |
| NCFP | TTM 净现金流 / 市值，取历史标准化值 | - |
| 成交微观结构 | 量价协同（放量上涨频次与涨跌阶段收益）+ 价格偏离（负向）+ 成交集聚（负向） | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**自报指标出处**：p14 表10 各模块及综合评分的行业平均 RankIC 对比：一级月度 成长景气 7.72%、估值吸引力 3.62%、趋势动量 4.73%、成交微观结构 4.37%、综合评分 9.77%；二级月度综合 6.48%；p14 正文 一级行业前5名组合年化 14.78%

**血缘**：券商研报《东吴证券-资产配置系列之三：如何构建统一的风格轮动和行业配置框架？》（东吴证券 于明明，full_text） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/1bffccda706446c1f2c687d9fad04057.html

**冻结文件**：`factors/hibor_8865bfb1.json` ｜ **记录 sha**：`f36685175c2b3ce1`

**待解决**：
- 公式已从 PDF 正文补齐（p10/p12 模块因子表、p14 等权合成规则）；成长景气与趋势动量两模块的完整因子清单在原文 p8-9、p12，需再补
- 行业层面因子（申万一级/二级），与个股截面因子口径不同；本地面板为个股日频，行业聚合需另建
- 通篇用「行业轮动」而非个股选股，属配置类因子

## hibor_8bebef30

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`3b9e87f34faacd59` ｜ **冻结**：2026-12-22T06:59:32Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：摘要 公募基金仓位及行业配置高频探测 截至2026年12月18日，全市场主动权益基金平均仓位78.60%，较于上一周仓位小幅上升0.12%，较一个月前仓位小幅上升0.1...

**定义**：摘要 公募基金仓位及行业配置高频探测 截至2026年12月18日，全市场主动权益基金平均仓位78.60%，较于上一周仓位小幅上升0.12%，较一个月前仓位小幅上升0.1...

**公式**

```
待公式：西南证券-周度量化信号跟踪：因子表现、基金仓位及A股择时（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：西南证券-周度量化信号跟踪：因子表现、基金仓位及A股择时（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：西南证券-周度量化信号跟踪：因子表现、基金仓位及A股择时，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-21，11页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《西南证券-周度量化信号跟踪：因子表现、基金仓位及A股择时》（西南证券 郑琳琳，王天业，祝晨宇，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/6e3cd8990a955391a42df40666471095.html

**冻结文件**：`factors/hibor_8bebef30.json` ｜ **记录 sha**：`12bc6efa4e65ed55`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_9006f52d

- **分类**：低波动因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`80ef3c59a529432c` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：86.52

**投资逻辑**：近年来美股美债择时必要性提升 近年来高通胀中枢抬升、主要央行货币政策频繁切换，美股与美债市场收益波动较大，股债相关性亦波动较大。鉴于此，本文从宏观角度出发，探究宏观事件对资产价格的影响，构建美股、美债择时框架，对两类资产分别设置交易信号，并构建综合的股债择时组合。 经济增长、...

**定义**：近年来美股美债择时必要性提升 近年来高通胀中枢抬升、主要央行货币政策频繁切换，美股与美债市场收益波动较大，股债相关性亦波动较大。鉴于此，本文从宏观角度出发，探究宏观事件对资产价格的影响，构建美股、美债择时框架，对两类资产分别设置交易信号，并构建综合的股债择时组合。 经济增长、...

**公式**

```
待公式：开源证券-大类资产配置研究系列（19）：宏观冲击下的美股美债稳健型择时策略（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：开源证券-大类资产配置研究系列（19）：宏观冲击下的美股美债稳健型择时策略（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：开源证券-大类资产配置研究系列（19）：宏观冲击下的美股美债稳健型择时策略，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-05，26页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《开源证券-大类资产配置研究系列（19）：宏观冲击下的美股美债稳健型择时策略》（开源证券 魏建榕，蒋韬，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/1c8746d92d74f01cdca0da46825c5ba2.html

**冻结文件**：`factors/hibor_9006f52d.json` ｜ **记录 sha**：`7b82189cd30bce0a`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_91b6d593

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`c736d7b24bf83a48` ｜ **冻结**：2026-12-22T06:52:54Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：过去一周，国内主要市场指数上证50、沪深300、中证500和中证1000涨跌幅分别为1.75%、2.76%、5.15%和5.93%。中信行业指数涨多跌少。通信、电子、计算机、机械、国防军工等23个行业指数上涨，其中通信行业指数涨幅最大,周涨幅达16.92%。电力及公用事业、煤炭、交通运输、银行、...

**定义**：过去一周，国内主要市场指数上证50、沪深300、中证500和中证1000涨跌幅分别为1.75%、2.76%、5.15%和5.93%。中信行业指数涨多跌少。通信、电子、计算机、机械、国防军工等23个行业指数上涨，其中通信行业指数涨幅最大,周涨幅达16.92%。电力及公用事业、煤炭、交通运输、银行、...

**公式**

```
待公式：国金证券-量化观市：超跌反弹行情下关注选股因子有效性变化（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-量化观市：超跌反弹行情下关注选股因子有效性变化（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-量化观市：超跌反弹行情下关注选股因子有效性变化，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-01，12页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-量化观市：超跌反弹行情下关注选股因子有效性变化》（国金证券 高智威，胡正阳，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/412b5ef809e5e6b29a251ae554e50939.html

**冻结文件**：`factors/hibor_91b6d593.json` ｜ **记录 sha**：`1c0fc8727febfd7d`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_924f158e

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`f8b963140d541362` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：84.4

**投资逻辑**：市场风格存在切换，单一风格难以持续占优 随着经济周期、流动性与投资者风险偏好的变化，价值、成长、红利、小盘等风格会呈现不同的阶段性表现。长期固定持有某一风格，可能经历较长时间的相对落后。 结合赔率、趋势与风险，动态调整配置方向 过去表现较强的风格可能延续趋势，也可能...

**定义**：风格轮动选股：先按 8 类风格规则各自选股成篮（前 30%、篮子内等权），再按赔率、动量、风险三因子算综合得分，取前 3 个风格线性赋权合并为股票组合；月度调仓，单风格权重上限 40%。

**公式**

```
8类风格篮子（各自打分取前30%、篮子内等权）：价值=-PB；成长=净利同比+营收同比；质量=ROE+经营现金流/净利；红利=股息率；动量=12-1动量；小盘=-ln(总市值)；大盘=ln(总市值)；低波=-60日年化波动；综合得分 = w_赔率*赔率得分 + w_动量*动量得分 - w_风险*风险得分；赔率得分 = mean(pct_rank_8风格(PB近36期位置), pct_rank(ROE较近3期均值变化), pct_rank(经营现金流/净利))；动量得分 = 近12期已实现篮子收益复利排名；风险得分 = 换手率历史分位 + 流动性不足 + 小市值容量
```

- 标准化（ASCII）：`8类风格篮子（各自打分取前30%、篮子内等权）：价值=-PB；成长=净利同比+营收同比；质量=ROE+经营现金流/净利；红利=股息率；动量=12-1动量；小盘=-ln(mkt_cap)；大盘=ln(mkt_cap)；低波=-60日年化波动；综合得分 = w_赔率*赔率得分 + w_动量*动量得分 - w_风险*风险得分；赔率得分 = mean(pct_rank_8风格(PB近36期位置), pct_rank(ROE较近3期均值变化), pct_rank(经营现金流/净利))；动量得分 = 近12期已实现篮子收益复利排名；风险得分 = turnover_rate历史分位 + 流动性不足 + 小市值容量`（partial，面板可得：False）

- 字段：turnover_rate, mkt_cap, pb, roe

- 原始式：`p7 表：价值 −PB；成长 净利同比 + 营收同比；质量 ROE + 经营现金流/净利；红利 股息率；动量 12-1 动量；小盘 −ln(总市值)；大盘 ln(总市值)；低波 −60日年化波动。p6：按 8 类风格分别打分，各取前 30%，篮子内部等权；月度调仓，按排名取前 k=3 线性赋权，单风格上限 40%。p8：综合得分 = 赔率权重 × 赔率得分 + 动量权重 × 动量得分 − 风险权重 × 风险得分。p9 赔率：PB 在近 36 期历史中的位置、ROE 相对近 3 期均值的变化、经营现金流与净利的关系，分别在 8 个风格中百分位排名后取平均；p10 动量：近 12 期已实现篮子收益复利排名；风险：换手率历史分位、流动性不足、容量压力。`
- 出处：华西证券《风格轮动选股策略》PDF p7「8类风格篮子」表、p6 组合设置、p8 配置评分、p17 分年度超额

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| 赔率得分 | PB 近36期分位、ROE 较近3期均值变化、经营现金流/净利 三项百分位排名在 8 风格中取平均 | - |
| 动量得分 | 近 12 期已实现风格篮子收益复利后的风格间排名 | - |
| 风险得分 | 换手率历史分位 + 流动性不足 + 小市值容量压力 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**自报指标出处**：p17 分年度超额收益表：累计收益 138.02%/165.83%/189.95%/227.96%，年化收益 7.60%/8.61%/9.41%/10.56%，年化超额 6.07%/7.30%/9.78%/9.10%

**血缘**：券商研报《华西证券-风格轮动选股策略》（华西证券 杨国平，full_text） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/5340e19b61c04879e0802d2e3b5c3f50.html

**冻结文件**：`factors/hibor_924f158e.json` ｜ **记录 sha**：`2949819697f56260`

**待解决**：
- 公式已从 PDF 正文补齐（p7 篮子公式表、p8 评分式）；赔率/动量/风险三权重具体数值需查原文参数表
- 原文只给组合绩效（年化超额），无单因子 IC，evidence_tier=single_factor_portfolio

## hibor_97bfeca7

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`eb5c29e5ab295cb4` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：国证2000指数增强策略 经过因子测试与筛选，包括技术、反转、特异波动率等在内的因子在国证2000指数成分股上均有较好表现，我们所合成的各个大类因子也基本起到了较好的提升效果。11月增强因子IC转负。国证2000指数增强策略的11月收益率为-1.89%，超额收益率为-3.59%。从长期...

**定义**：国证2000指数增强策略 经过因子测试与筛选，包括技术、反转、特异波动率等在内的因子在国证2000指数成分股上均有较好表现，我们所合成的各个大类因子也基本起到了较好的提升效果。11月增强因子IC转负。国证2000指数增强策略的11月收益率为-1.89%，超额收益率为-3.59%。从长期...

**公式**

```
待公式：国金证券-主动量化组合跟踪：11月机器学习沪深300指增策略表现出色（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-主动量化组合跟踪：11月机器学习沪深300指增策略表现出色（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-主动量化组合跟踪：11月机器学习沪深300指增策略表现出色，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-09，13页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-主动量化组合跟踪：11月机器学习沪深300指增策略表现出色》（国金证券 高智威，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/e560be38b4df0fcda468f1a1061621ce.html

**冻结文件**：`factors/hibor_97bfeca7.json` ｜ **记录 sha**：`fc68b86483175c18`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_996c1e27

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`7e81ea5f616bf13f` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：中证综合债净价指数 指数看空信号于2026/11/13发出，信号发出当天短中期上行结构转弱、均线支撑失守，形态层面的支撑逐一失效。 未来转入看多需要满足收盘收复基准均线、技术形态健康得分越过恢复线等条件。当前技术形态健康得分高于恢复线，但价格条件未满足，仍保持看空信号。...

**定义**：中证综合债净价指数 指数看空信号于2026/11/13发出，信号发出当天短中期上行结构转弱、均线支撑失守，形态层面的支撑逐一失效。 未来转入看多需要满足收盘收复基准均线、技术形态健康得分越过恢复线等条件。当前技术形态健康得分高于恢复线，但价格条件未满足，仍保持看空信号。...

**公式**

```
待公式：华西证券-债券指数技术分析择时观点（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：华西证券-债券指数技术分析择时观点（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：华西证券-债券指数技术分析择时观点，需取 PDF 正文）`
- 出处：慧博摘要（2026-11-30，8页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《华西证券-债券指数技术分析择时观点》（华西证券 张立宁，杨国平，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/a5a3c9939b115c56ec15367b458ff8f0.html

**冻结文件**：`factors/hibor_996c1e27.json` ｜ **记录 sha**：`e3c61fa75a2397fa`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_9e3cd76e

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`727c34760b63cb9d` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：摘要 过去一周，国内主要市场指数上证50、沪深300、中证500和中证1000涨跌幅分别为0.4%、-1.53%、-7.09%和-11.14%。中信行业指数跌多涨少。银行、家电、食品饮料、交通运输、非银行金融等6个行业指数上涨，其中银行行业指数涨幅最大,周涨幅达3.21%。计算机、通信...

**定义**：摘要 过去一周，国内主要市场指数上证50、沪深300、中证500和中证1000涨跌幅分别为0.4%、-1.53%、-7.09%和-11.14%。中信行业指数跌多涨少。银行、家电、食品饮料、交通运输、非银行金融等6个行业指数上涨，其中银行行业指数涨幅最大,周涨幅达3.21%。计算机、通信...

**公式**

```
待公式：国金证券-量化观市：轮动信号已切换至茅指数（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-量化观市：轮动信号已切换至茅指数（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-量化观市：轮动信号已切换至茅指数，需取 PDF 正文）`
- 出处：慧博摘要（2026-11-24，13页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-量化观市：轮动信号已切换至茅指数》（国金证券 高智威，胡正阳，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/1283b6247f95308f4ddc41970ffa57e2.html

**冻结文件**：`factors/hibor_9e3cd76e.json` ｜ **记录 sha**：`85fccac5ffd6e966`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_ad6e2bdf

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`b8227db1c82afbed` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：84.9

**投资逻辑**：我国ESG发展呈现出一种自上而下的特点，主要由监管机构推动企业实施ESG相关实践。在推动ESG发展的众多因素中，政策起到了至关重要的作用。目前国内的ESG评级框架基本一致，主要从风险暴露和风险管理能力两方面进行评价。 不同ESG评级标准覆盖度跟踪：根据万得数据库，富时罗素、商道融绿、盟...

**定义**：ESG 复合多因子：以 WindESG 评分作为 ESG 因子，与成长（ROE 环比）、估值（PB、PS 等权）、分红（TTM 股息率）、质量（三年 ROE 均值/标准差）、波动率（20日收益标准差）六个维度等权合成；另设“以 ESG 评级筛选股票池 + 多因子综合得分选股”的用法。

**公式**

```
ESG复合因子 = 等权合成(成长, 估值, 分红, 质量, 波动率, ESG) 六个维度；成长: roe_ttm_mom = ROE季度环比增长率；质量: roe_mean_std = 过去三年ROE均值/标准差；分红: dividendratio_ttm = 过去12个月滚动股息率；估值: pb = 滚动市净率倒数, ps = 市销率倒数；波动率: std20 = 过去20日收益率标准差；ESG = WindESG 评分；股票池: 全A，剔除上市不满3个月/ST/停牌，月频，多头取前10%等权
```

- 标准化（ASCII）：`ESG复合因子 = 等权合成(成长, 估值, 分红, 质量, 波动率, ESG) 六个维度；成长: roe_ttm_mom = ROEquarterly环比增长率；质量: roe_mean_std = 过去三年ROE均值/标准差；分红: dividendratio_ttm = past_12m滚动股息率；估值: pb = 滚动市净率倒数, ps = 市销率倒数；波动率: std20 = 过去20日收益率标准差；ESG = WindESG 评分；股票池: 全A，剔除上市不满3个月/ST/停牌，月频，多头取前10%等权`（partial，面板可得：False）

- 字段：roe

- 原始式：`p11 表3 多因子分类及描述：成长 ROE环比 roe_ttm_mom（ROE季度环比增长率）；质量 ROE均值比标准差 roe_mean_std（过去三年 ROE 均值/标准差）；分红 股息率 TTM dividendratio_ttm（过去 12 个月的滚动股息率）；估值 PB pb（滚动市净率倒数）；PS ps（市销率倒数）；波动率 20日波动 std20（过去 20 日收益率标准差）。p11 正文：估值因子中的 PS 和 PB 等权求和后构成估值大类因子；调仓频次月频；回测 2018年4月至2026年11月。p15 §2.2：以 WindESG 评分作为 ESG 因子，分别将“成长、估值、分红、质量、波动率、ESG”六个维度因子等权合成，构建 ESG 复合因子；多头组合为截面股票池因子得分排名前 10%、等权。`
- 出处：西南证券《ESG投资现状分析及多因子选股策略跟踪》PDF p11 表3「多因子分类及描述」、p11 §2.1 ESG股票池、p15 §2.2 ESG复合多因子 + 表8

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| roe_ttm_mom | ROE 季度环比增长率（成长） | - |
| roe_mean_std | 过去三年 ROE 均值 / ROE 标准差（质量） | - |
| dividendratio_ttm | 过去 12 个月滚动股息率（分红） | - |
| pb / ps | 滚动市净率倒数 / 市销率倒数，等权求和成估值大类因子 | - |
| std20 | 过去 20 日收益率标准差（波动率） | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）, WindESG 评级/评分（第三方 ESG 数据）

**自报指标出处**：p15 表8 ESG复合因子回测结果：ESG等权因子-无ESG IC 0.0692***、ICIR 0.41、年化 11.48%、最大回撤 23.91%、年化超额 3.33%、换手率 0.25X；有ESG IC 0.0657***、ICIR 0.41、年化 12.89%、最大回撤 21.16%、年化超额 4.77%

**血缘**：券商研报《西南证券-ESG投资现状分析及多因子选股策略跟踪》（西南证券 郑琳琳，祝晨宇，full_text） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/d0dde2d65bd4d5b72bad2b7a10f87167.html

**冻结文件**：`factors/hibor_ad6e2bdf.json` ｜ **记录 sha**：`b2b53f9a44cc9c06`

**待解决**：
- 公式已从 PDF 正文补齐（p11 表3 与 p15 §2.2）；六个子因子在 p13-14 表4 有各自 IC，可拆为子因子另行入账
- ESG 评分依赖 WindESG（第三方评级，本地无该字段）

## hibor_ae1177c9

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`fa7e1437b28fe7d2` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：存量博弈下，历史修复阶段的小微盘表现 11月16日至20日，中证全指下跌6.19%，A股整体处于调整阶段。在存量资金为主、领涨行业尚不明朗的环境下，可先观察主要宽基能否企稳，再看上涨是否扩展到更多行业和个股。若市场企稳回升、上涨范围扩大，小微盘相较大盘有望展现更强的修复弹性。...

**定义**：存量博弈下，历史修复阶段的小微盘表现 11月16日至20日，中证全指下跌6.19%，A股整体处于调整阶段。在存量资金为主、领涨行业尚不明朗的环境下，可先观察主要宽基能否企稳，再看上涨是否扩展到更多行业和个股。若市场企稳回升、上涨范围扩大，小微盘相较大盘有望展现更强的修复弹性。...

**公式**

```
待公式：国金证券-量化掘基系列之四十九：小微盘修复孕育配置机遇，抽样复制不输增强（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-量化掘基系列之四十九：小微盘修复孕育配置机遇，抽样复制不输增强（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-量化掘基系列之四十九：小微盘修复孕育配置机遇，抽样复制不输增强，需取 PDF 正文）`
- 出处：慧博摘要（2026-11-24，16页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-量化掘基系列之四十九：小微盘修复孕育配置机遇，抽样复制不输增强》（国金证券 高智威，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/60a70eda286f93756b6f425162ea6eb1.html

**冻结文件**：`factors/hibor_ae1177c9.json` ｜ **记录 sha**：`8edec11e736df285`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_b354f3dc

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`895ea08d6e4c431e` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：86.52

**投资逻辑**：截至2026年12月16日，近1月可转债等权指数（889033.WI）下跌1.49%，可转债高价指数（889041.WI）下跌0.26%，中价指数（889042.WI）下跌0....

**定义**：截至2026年12月16日，近1月可转债等权指数（889033.WI）下跌1.49%，可转债高价指数（889041.WI）下跌0.26%，中价指数（889042.WI）下跌0....

**公式**

```
待公式：开源证券-金融工程定期：12月转债配置，市场估值持续下行，关注偏股低估风格（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：开源证券-金融工程定期：12月转债配置，市场估值持续下行，关注偏股低估风格（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：开源证券-金融工程定期：12月转债配置，市场估值持续下行，关注偏股低估风格，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-18，11页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《开源证券-金融工程定期：12月转债配置，市场估值持续下行，关注偏股低估风格》（开源证券 魏建榕，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/b7a305d0c54b58994035d6188a93111a.html

**冻结文件**：`factors/hibor_b354f3dc.json` ｜ **记录 sha**：`317780dcc2c98d70`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_c2e9bfc0

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`cabc91bcd740917d` ｜ **冻结**：2026-12-22T06:59:32Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：公募基金仓位及行业配置高频探测 截至2026年12月4日，全市场主动权益基金平均仓位78.42%，较于上一周仓位小幅上升0.24%，较一个月前仓位小幅下降0.27%。 分行业来看，最近一周主动权益基金主要加仓传媒、电力设备及新能源、家电等行业，仓位分别上升0.18%、0.17...

**定义**：公募基金仓位及行业配置高频探测 截至2026年12月4日，全市场主动权益基金平均仓位78.42%，较于上一周仓位小幅上升0.24%，较一个月前仓位小幅下降0.27%。 分行业来看，最近一周主动权益基金主要加仓传媒、电力设备及新能源、家电等行业，仓位分别上升0.18%、0.17...

**公式**

```
待公式：西南证券-周度量化信号跟踪：因子表现、基金仓位及A股择时（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：西南证券-周度量化信号跟踪：因子表现、基金仓位及A股择时（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：西南证券-周度量化信号跟踪：因子表现、基金仓位及A股择时，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-07，12页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《西南证券-周度量化信号跟踪：因子表现、基金仓位及A股择时》（西南证券 郑琳琳，王天业，祝晨宇，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/bc15b3d5833777032fa2db6147182937.html

**冻结文件**：`factors/hibor_c2e9bfc0.json` ｜ **记录 sha**：`c8db9eea00af458f`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_c8aa39d1

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`1ac914cf8655f5a3` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：投资要点： 供给端：前沿管线储备与三重效率优势，构筑中国创新药全球竞争力。国内创新药研发已从单一小分子、PD-1单抗拓展至ADC、双抗、多肽、小核酸、CAR-T等多元平台，在研管线合计占全球同类近三分之一，其中ADC管线数量居全球首位。效率壁垒同样难以复制：IND审评时限缩短至30日，...

**定义**：投资要点： 供给端：前沿管线储备与三重效率优势，构筑中国创新药全球竞争力。国内创新药研发已从单一小分子、PD-1单抗拓展至ADC、双抗、多肽、小核酸、CAR-T等多元平台，在研管线合计占全球同类近三分之一，其中ADC管线数量居全球首位。效率壁垒同样难以复制：IND审评时限缩短至30日，...

**公式**

```
待公式：国金证券-量化掘基系列之四十八：创新药全球价值重估，商业化兑现开启新周期（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-量化掘基系列之四十八：创新药全球价值重估，商业化兑现开启新周期（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-量化掘基系列之四十八：创新药全球价值重估，商业化兑现开启新周期，需取 PDF 正文）`
- 出处：慧博摘要（2026-11-11，25页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-量化掘基系列之四十八：创新药全球价值重估，商业化兑现开启新周期》（国金证券 高智威，甘坛焕，聂博洋，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/7316cd978ef2c28dc5384d08045f5921.html

**冻结文件**：`factors/hibor_c8aa39d1.json` ｜ **记录 sha**：`09eae444d3bd0b85`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_d0c3382f

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`d59892fed3209cab` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：研究结论 本月小贴士：我们统计14个量价类选股因子的分月ICIR与RankICIR。4月和9月是因子表现最强的两个月份，2月和5月相对偏弱；但RankICIR中位数全年保持...

**定义**：研究结论 本月小贴士：我们统计14个量价类选股因子的分月ICIR与RankICIR。4月和9月是因子表现最强的两个月份，2月和5月相对偏弱；但RankICIR中位数全年保持...

**公式**

```
待公式：东吴证券-“技术分析拥抱选股因子”2026年11月更新：强弱有季，方向不变——量价因子的月度效应（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：东吴证券-“技术分析拥抱选股因子”2026年11月更新：强弱有季，方向不变——量价因子的月度效应（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：东吴证券-“技术分析拥抱选股因子”2026年11月更新：强弱有季，方向不变——量价因子的月度效应，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-18，29页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《东吴证券-“技术分析拥抱选股因子”2026年11月更新：强弱有季，方向不变——量价因子的月度效应》（东吴证券 高子剑，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/dd96d6a9d4e7dfecc96b5d224929cd9f.html

**冻结文件**：`factors/hibor_d0c3382f.json` ｜ **记录 sha**：`1ae5d8a61f0d39ca`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_d1a4b074

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`0f159afc521774e8` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：主要宽基指数 沪深300、上证指数中长线看多信号于2026/11/30日发出，分别结束了8月31日、9月24日以来的下跌信号状态。 当前两个指数价格均站上基准均线，技术形态健康得分也越过恢复线，价格与形态条件同时满足，触发看多。 银行行业指数 银行指数看多...

**定义**：主要宽基指数 沪深300、上证指数中长线看多信号于2026/11/30日发出，分别结束了8月31日、9月24日以来的下跌信号状态。 当前两个指数价格均站上基准均线，技术形态健康得分也越过恢复线，价格与形态条件同时满足，触发看多。 银行行业指数 银行指数看多...

**公式**

```
待公式：华西证券-主要宽基触发看多信号——量化技术分析择时观点（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：华西证券-主要宽基触发看多信号——量化技术分析择时观点（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：华西证券-主要宽基触发看多信号——量化技术分析择时观点，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-01，7页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《华西证券-主要宽基触发看多信号——量化技术分析择时观点》（华西证券 张立宁，杨国平，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/84f38003c00f8a17bcb96ff1920767f0.html

**冻结文件**：`factors/hibor_d1a4b074.json` ｜ **记录 sha**：`0b3e85a1511b7b41`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_d6d7fee4

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`13f0a7e61944eb48` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：87.4

**投资逻辑**：核心观点 成长与价值的选股逻辑互补 成长组合通过盈利超预期、分析师预期变化与PE变化约束，捕捉企业盈利加速度和市场预期差。 价值组合以股息、账面价值、现金流和盈利提供安全边际。 成长与价值在不同市场环境下交替占优 成长组合捕捉市场尚未充分定价的盈...

**定义**：成长三因子组合：盈利超预期（SUE）、分析师预期上修（一致预期 EPS 上修幅度与评级上调比例）、PE 变化（估值约束）三因子合成的成长信号；原文另设价值组合（股息、账面价值、现金流、盈利）做绝对收益视角的轮动。

**公式**

```
成长组合 = 三因子合成（SUE, 分析师预期, PE变化）；SUE = (当期单季净利 - 上年同期单季净利) / std_8q(单季净利同比差)，截断[-5,5]；分析师预期 = mean(z(近6期一致预期EPS上修幅度), z(卖方评级上调比例))，归一到[0,1]，覆盖缺失填0.5；PE变化 = pct_change(PE_TTM, 1个月)，截断[-5,5] 后乘 -1（越小越优）
```

- 标准化（ASCII）：`成长组合 = 三因子合成（SUE, 分析师预期, PE变化）；SUE = (当期单季净利 - 上年同期单季净利) / std_8q(单季净利同比差)，截断[-5,5]；分析师预期 = mean(z(近6期一致预期EPS上修幅度), z(卖方评级上调比例))，归一到[0,1]，覆盖缺失填0.5；PE变化 = pct_change(PE_TTM, 1个月)，截断[-5,5] 后乘 -1（越小越优）`（partial，面板可得：False）

- 字段：pe_ttm, pe, eps

- 原始式：`p6 表1 成长三因子定义：SUE（盈利超预期，越大越优）单季归母净利润同比差 = 当期单季净利 − 上年同期单季净利；SUE = 同比差 / 近8个季度同比差滚动标准差；结果截断至 [−5, 5] 去除极端值；分析师预期（越大越优）结合一致预期 EPS 上修幅度（最近 6 期一致预期差变动）与卖方评级上调比例两个维度，归一到 [0, 1]；分析师覆盖缺失时填充中性值 0.5；PE 变化（越小越优）PE_TTM 月度变化率 = 当月 PE 相对上月的 pct_change；结果截断至 [−5, 5]，打分时乘以 −1 转为越大越优方向。`
- 出处：光大证券《量化选股系列报告之十六：绝对收益视角下的组合轮动》PDF p6 表1「成长三因子定义」、p7 因子 IC、p8 组合业绩

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| SUE | 单季净利同比差 / 近8季度同比差滚动标准差，截断 [-5,5] | - |
| 分析师预期 | 一致预期 EPS 上修幅度与卖方评级上调比例的标准化均值，归一到 [0,1] | - |
| PE变化 | PE_TTM 月度变化率，截断 [-5,5] 后乘 -1 转为越大越优 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**自报指标出处**：p7 综合得分平均 Rank IC 为 0.0538、年化 ICIR 为 1.66、IC 为正月份占比 66.26%；PE 变化平均 IC 0.0565、SUE 0.0250、分析师预期 0.0138（2013.04.26-2026.10.30）；p8 成长组合年化收益率 20.39%

**血缘**：券商研报《光大证券-量化选股系列报告之十六：绝对收益视角下的组合轮动》（光大证券 祁嫣然，full_text） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/aab000ae1be7315ed9c1ef4dc705e9dc.html

**冻结文件**：`factors/hibor_d6d7fee4.json` ｜ **记录 sha**：`0fd3dbbd6204b503`

**待解决**：
- 公式已从 PDF 正文补齐（p6 表1）；三因子合成权重与 SUE 滚动窗口细节需按原文附录再核
- 属组合信号（三因子合成），三个子因子各自 IC 已在 p7 分别披露

## hibor_d9b189f6

- **分类**：低波动因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`883448be5f1eaf76` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：宏观驱动策略 自2016年3月初至2026年11月30日，综合模型超额年化收益率3.88%，超额波动率7.57%，信息比率0.51，最大回撤16.29%，IC均值4.02%，ICIR15.25%，年化换手3.29倍。模型在2026年12月份推荐的行业包括建材、基础化工、通信、电子、国防...

**定义**：宏观驱动策略 自2016年3月初至2026年11月30日，综合模型超额年化收益率3.88%，超额波动率7.57%，信息比率0.51，最大回撤16.29%，IC均值4.02%，ICIR15.25%，年化换手3.29倍。模型在2026年12月份推荐的行业包括建材、基础化工、通信、电子、国防...

**公式**

```
待公式：华福证券-12月行业配置重点推荐周期板块——行业配置策略月度报告（2026/12）（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：华福证券-12月行业配置重点推荐周期板块——行业配置策略月度报告（2026/12）（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：华福证券-12月行业配置重点推荐周期板块——行业配置策略月度报告（2026/12），需取 PDF 正文）`
- 出处：慧博摘要（2026-12-04，16页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《华福证券-12月行业配置重点推荐周期板块——行业配置策略月度报告（2026/12）》（华福证券 李杨，何佳玮，熊颖瑜，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/702f5a96e0d5699595891dcf2dac29af.html

**冻结文件**：`factors/hibor_d9b189f6.json` ｜ **记录 sha**：`765db55aa508df26`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_dff4debb

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`96b99b1430d5ae87` ｜ **冻结**：2026-12-22T06:59:32Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：公募基金仓位及行业配置高频探测 截至2026年12月4日，全市场主动权益基金平均仓位78.42%，较于上一周仓位小幅上升0.24%，较一个月前仓位小幅下降0.27%。 分行业来看，最近一周主动权益基金主要加仓传媒、电力设备及新能源、家电等行业，仓位分别上升0.18%、0.17...

**定义**：公募基金仓位及行业配置高频探测 截至2026年12月4日，全市场主动权益基金平均仓位78.42%，较于上一周仓位小幅上升0.24%，较一个月前仓位小幅下降0.27%。 分行业来看，最近一周主动权益基金主要加仓传媒、电力设备及新能源、家电等行业，仓位分别上升0.18%、0.17...

**公式**

```
待公式：西南证券-周度量化信号跟踪（11.30~12.4）：因子表现、基金仓位及A股择时（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：西南证券-周度量化信号跟踪（11.30~12.4）：因子表现、基金仓位及A股择时（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：西南证券-周度量化信号跟踪（11.30~12.4）：因子表现、基金仓位及A股择时，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-07，12页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《西南证券-周度量化信号跟踪（11.30~12.4）：因子表现、基金仓位及A股择时》（西南证券 郑琳琳，王天业，祝晨宇，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/ae5236f8b3b74942075e27bc75350b99.html

**冻结文件**：`factors/hibor_dff4debb.json` ｜ **记录 sha**：`e4d02783101f52e1`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_e1ec05e7

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`344032f9391a7105` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：截至2026/11/13，本期模型以科技（通信、电子、计算机）为主，辅以医药（医药生物）与周期（房地产、有色金属)。通信的得分主要来自业绩超预期，现价仍明显低于成本，换手回升是唯一拖累;电子同由业绩超预期驱动，短期动量回暖，无明显短板。计算机换手率降幅全场最大，但一致预期与业绩超预期仅微幅为正，...

**定义**：截至2026/11/13，本期模型以科技（通信、电子、计算机）为主，辅以医药（医药生物）与周期（房地产、有色金属)。通信的得分主要来自业绩超预期，现价仍明显低于成本，换手回升是唯一拖累;电子同由业绩超预期驱动，短期动量回暖，无明显短板。计算机换手率降幅全场最大，但一致预期与业绩超预期仅微幅为正，...

**公式**

```
待公式：国金证券-行业轮动双周度跟踪：以科技为主，辅以医药周期（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-行业轮动双周度跟踪：以科技为主，辅以医药周期（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-行业轮动双周度跟踪：以科技为主，辅以医药周期，需取 PDF 正文）`
- 出处：慧博摘要（2026-11-18，1页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-行业轮动双周度跟踪：以科技为主，辅以医药周期》（国金证券 高鹤文，冯思诗，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/d13ce9ba1cbee98040bd62b1927eb045.html

**冻结文件**：`factors/hibor_e1ec05e7.json` ｜ **记录 sha**：`c238764f0328a5c3`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_e75aeec6

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`a7d5edd5df26c571` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：银行行业指数 银行指数看多信号于2026/7/15发出。当日银行指数价格站上5日、10日均线确认短期强势，成交量温和放大，短中期趋势全面转多。 当前银行指数价格在均线上方3.8%、技术形态健康得分分位数99%，远高于弱势区域门槛，两个条件看空均未满足，继续保持看多。...

**定义**：银行行业指数 银行指数看多信号于2026/7/15发出。当日银行指数价格站上5日、10日均线确认短期强势，成交量温和放大，短中期趋势全面转多。 当前银行指数价格在均线上方3.8%、技术形态健康得分分位数99%，远高于弱势区域门槛，两个条件看空均未满足，继续保持看多。...

**公式**

```
待公式：华西证券-AI技术分析择时观点（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：华西证券-AI技术分析择时观点（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：华西证券-AI技术分析择时观点，需取 PDF 正文）`
- 出处：慧博摘要（2026-11-15，9页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《华西证券-AI技术分析择时观点》（华西证券 张立宁，杨国平，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/80cee73ef6fa37d2797222c25beeea7d.html

**冻结文件**：`factors/hibor_e75aeec6.json` ｜ **记录 sha**：`e18f22891d3aa424`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_e809c129

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`becb7ed34322f7e8` ｜ **冻结**：2026-12-22T06:59:32Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：公募基金仓位及行业配置高频探测 截至2026年11月20日，全市场主动权益基金平均仓位78.16%，较于上一周仓位小幅下降0.38%，较一个月前仓位下降4.23%。 分行业来看，最近一周主动权益基金主要加仓家电、医药、机械等行业，仓位分别上升0.18%、0.12%、0.11%...

**定义**：公募基金仓位及行业配置高频探测 截至2026年11月20日，全市场主动权益基金平均仓位78.16%，较于上一周仓位小幅下降0.38%，较一个月前仓位下降4.23%。 分行业来看，最近一周主动权益基金主要加仓家电、医药、机械等行业，仓位分别上升0.18%、0.12%、0.11%...

**公式**

```
待公式：西南证券-周度量化信号跟踪（11.16~11.20）：因子表现、基金仓位及A股择时（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：西南证券-周度量化信号跟踪（11.16~11.20）：因子表现、基金仓位及A股择时（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：西南证券-周度量化信号跟踪（11.16~11.20）：因子表现、基金仓位及A股择时，需取 PDF 正文）`
- 出处：慧博摘要（2026-11-24，12页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《西南证券-周度量化信号跟踪（11.16~11.20）：因子表现、基金仓位及A股择时》（西南证券 郑琳琳，王天业，祝晨宇，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/4b9e27a84c35c1290dae1ddb2e008f30.html

**冻结文件**：`factors/hibor_e809c129.json` ｜ **记录 sha**：`34c09a19e5f5fd6a`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## hibor_f751d0a4

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`e2f9230e51e8c195` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：84.2

**投资逻辑**：基于研报信息蒸馏的指数基本面分析体系 我们借助大模型对指数投资价值报告、行业研究报告及个股深度报告进行信息蒸馏，分别从研报要点聚类、价值实现路径及投资决策问题三个角度提炼初步研究框架，通过框架评价、合成及复核，构建指数基本面研究框架库。其中，行业主题指数围绕产业链各环节的供需关系、竞争...

**定义**：基于研报信息蒸馏的指数基本面分析体系 我们借助大模型对指数投资价值报告、行业研究报告及个股深度报告进行信息蒸馏，分别从研报要点聚类、价值实现路径及投资决策问题三个角度提炼初步研究框架，通过框架评价、合成及复核，构建指数基本面研究框架库。其中，行业主题指数围绕产业链各环节的供需关系、竞争...

**公式**

```
待公式：国金证券-大模型赋能投研系列之三十八：指数、板块与ETF分析Agent2.0，从基本面分析到择时轮动策略（慧博公开摘要未给完整算式，需 PDF 原文）
```

- 标准化（ASCII）：`待公式：国金证券-大模型赋能投研系列之三十八：指数、板块与ETF分析Agent2.0，从基本面分析到择时轮动策略（慧博公开摘要未给完整算式，需 PDF 原文）`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：国金证券-大模型赋能投研系列之三十八：指数、板块与ETF分析Agent2.0，从基本面分析到择时轮动策略，需取 PDF 正文）`
- 出处：慧博摘要（2026-12-16，30页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**血缘**：券商研报《国金证券-大模型赋能投研系列之三十八：指数、板块与ETF分析Agent2.0，从基本面分析到择时轮动策略》（国金证券 高智威，聂博洋，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/f0170191b9cad2d700fd72320edb177f.html

**冻结文件**：`factors/hibor_f751d0a4.json` ｜ **记录 sha**：`222bd86231136771`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## inter_beta_max

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`818b8190306c69e2` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：Beta × lottery demand 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Bali et al. (2017)）。

**定义**：Beta × lottery demand：两个标准化特征的横截面乘积（market_beta × lottery_max）

**公式**

```
z(market_beta × lottery_max)
```

- 标准化（ASCII）：`z(market_beta × lottery_max)`（ok，面板可得：False）

- 原始式：`beta × max`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_beta_max.json` ｜ **记录 sha**：`143c5a00027aace0`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

## inter_bp_cfo

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`d5e8bec9a62ca934` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：Value × cash-flow quality 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Piotroski (2000); Sloan (1996)）。

**定义**：Value × cash-flow quality：两个标准化特征的横截面乘积（book_to_price × cfo_to_net_income）

**公式**

```
z(book_to_price × cfo_to_net_income)
```

- 标准化（ASCII）：`z(book_to_price × cfo_to_net_income)`（ok，面板可得：False）

- 原始式：`bp × cfo/ni`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_bp_cfo.json` ｜ **记录 sha**：`ae7762534869e49b`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

## inter_bp_gm

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`6925a7d8353ba3d7` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：Value × gross margin 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Novy-Marx (2013)）。

**定义**：Value × gross margin：两个标准化特征的横截面乘积（bp × gross_margin）

**公式**

```
z(bp × gross_margin)
```

- 标准化（ASCII）：`z(bp × gross_margin)`（ok，面板可得：False）

- 原始式：`bp × gm`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_bp_gm.json` ｜ **记录 sha**：`6443d07310677dc2`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

## inter_bp_mom

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`b14eccf0034032f3` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：Value × momentum 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Asness (1997); Asness et al. (2013)）。

**定义**：Value × momentum：两个标准化特征的横截面乘积（bp × momentum_12_1）

**公式**

```
z(bp × momentum_12_1)
```

- 标准化（ASCII）：`z(bp × momentum_12_1)`（ok，面板可得：False）

- 原始式：`bp × mom`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_bp_mom.json` ｜ **记录 sha**：`61de67d9caf5a4af`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

## inter_bp_roa

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`de384ea1cb96db01` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：Value × profitability 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Piotroski (2000); Fama and French (2015)）。

**定义**：Value × profitability：两个标准化特征的横截面乘积（bp × roa）

**公式**

```
z(bp × roa)
```

- 标准化（ASCII）：`z(bp × roa)`（ok，面板可得：False）

- 原始式：`bp × roa`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_bp_roa.json` ｜ **记录 sha**：`1f646d2bc19a611a`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

## inter_bp_sg

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`f3482e4aa23d56d7` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：Value × sales growth 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Lakonishok et al. (1994)）。

**定义**：Value × sales growth：两个标准化特征的横截面乘积（book_to_price × sales_growth）

**公式**

```
z(book_to_price × sales_growth)
```

- 标准化（ASCII）：`z(book_to_price × sales_growth)`（ok，面板可得：False）

- 原始式：`bp × sg`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_bp_sg.json` ｜ **记录 sha**：`7394a45ade4fd3e3`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

## inter_gm_turnover

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`b852424163e63b4b` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：Gross profitability (GP/A) — gm × 换手率 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Novy-Marx (2013)）。

**定义**：Gross profitability (GP/A) — gm × 换手率：两个标准化特征的横截面乘积（gross_margin × turnover）

**公式**

```
z(gross_margin × turnover)
```

- 标准化（ASCII）：`z(gross_margin × turnover)`（ok，面板可得：True）

- 字段：turnover_rate

- 原始式：`gm × turnover`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_gm_turnover.json` ｜ **记录 sha**：`d4d91c156c14d34e`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

## inter_max_strev

- **分类**：特色因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`c5ef1332c50025e0` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：84.4

**投资逻辑**：Lottery × short-term reversal 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Nartea et al. (2017); Bali et al. (2011)）。

**定义**：Lottery × short-term reversal：两个标准化特征的横截面乘积（lottery_max × reversal_1m）

**公式**

```
z(lottery_max × reversal_1m)
```

- 标准化（ASCII）：`z(lottery_max × reversal_1m)`（ok，面板可得：True）

- 字段：daily_return, close

- 原始式：`max × strev`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§3.3：momentum×surprise 池化 IC +0.022（成分 -0.029 / +0.007）；lottery×reversal -0.021（成分 +0.08 / +0.08）

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_max_strev.json` ｜ **记录 sha**：`62002b60a47fd85b`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

## inter_mom_epsvol

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`91fc0ce5f754a3b8` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：Momentum × uncertainty 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Zhang (2006)）。

**定义**：Momentum × uncertainty：两个标准化特征的横截面乘积（momentum_12_1 × earnings_variability）

**公式**

```
z(momentum_12_1 × earnings_variability)
```

- 标准化（ASCII）：`z(momentum_12_1 × earnings_variability)`（ok，面板可得：False）

- 原始式：`mom × epsvol`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_mom_epsvol.json` ｜ **记录 sha**：`26459993edea0b72`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

## inter_mom_rev

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`c8a352f824cdc309` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：Momentum × analyst revisions 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Chan et al. (1996)）。

**定义**：Momentum × analyst revisions：两个标准化特征的横截面乘积（momentum_12_1 × analyst_revision）

**公式**

```
z(momentum_12_1 × analyst_revision)
```

- 标准化（ASCII）：`z(momentum_12_1 × analyst_revision)`（ok，面板可得：False）

- 原始式：`mom × rev`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_mom_rev.json` ｜ **记录 sha**：`84797f2db5e1eefa`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

## inter_mom_sue

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`feaecccec6ae34ed` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：84.4

**投资逻辑**：Momentum × earnings surprise 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Chan et al. (1996)）。

**定义**：Momentum × earnings surprise：两个标准化特征的横截面乘积（momentum_12_1 × standardized_earnings_surprise）

**公式**

```
z(momentum_12_1 × standardized_earnings_surprise)
```

- 标准化（ASCII）：`z(momentum_12_1 × standardized_earnings_surprise)`（ok，面板可得：True）

- 字段：close, sue

- 原始式：`mom × sue`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§3.3：momentum×surprise 池化 IC +0.022（成分 -0.029 / +0.007）；lottery×reversal -0.021（成分 +0.08 / +0.08）

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_mom_sue.json` ｜ **记录 sha**：`e2a1daf845162b5b`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

## inter_sue_epsvol

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`8644632edc330794` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：Surprise × uncertainty 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：Francis et al. (2007)）。

**定义**：Surprise × uncertainty：两个标准化特征的横截面乘积（standardized_earnings_surprise × earnings_variability）

**公式**

```
z(standardized_earnings_surprise × earnings_variability)
```

- 标准化（ASCII）：`z(standardized_earnings_surprise × earnings_variability)`（ok，面板可得：False）

- 原始式：`sue × epsvol`
- 出处：arXiv:2607.20168 §3.3, Table 2 (p.6)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| z_a | 第一个标准化特征 | - |
| z_b | 第二个标准化特征 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/inter_sue_epsvol.json` ｜ **记录 sha**：`a34b3abd71949a15`

**待解决**：
- 两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表

## intraday_rev_20

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`f0660f6da00d72d2` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：日内收益（收盘/开盘−1）的后续反转，catalog 口径取 20 日均值并加负号。

**定义**：−mean20(收盘/开盘−1)

**公式**

```
-MEAN(close / open - 1, 20)
```

- 标准化（ASCII）：`-MEAN(close / open - 1, 20)`（ok，面板可得：True）

- 字段：close, open

- 原始式：`−mean20(收盘/开盘−1)`
- 出处：factor-library/A股中低频因子库.csv（因子ID=INTRADAY_REV_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| open | 开盘价（复权基准） | - |
| close | 收盘价（复权基准） | - |

**数据需求**：A股日频行情（开盘、收盘）

**自报指标出处**：catalog_dictionary_1125.csv（factor=INTRADAY_REV_20）: ic=0.017, t=2.5, icir=0.0845, net=-0.0986, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/intraday_rev_20.json` ｜ **记录 sha**：`0ebc7bef0ff2c840`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：cost_adjusted_return
- 点时规则：catalog 注明「t日收盘后可得」
- catalog 实施注意：天风双周报称近一周1个月日内反转表现最优；日内收益与隔夜收益信息结构不同
- 与我方 reversal_1m 同属反转族，但只用日内腿（close/open）

## ivol_60_mkt

- **分类**：低波动因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`bc40bcbd821c8d70` ｜ **冻结**：2026-12-28T15:51:44Z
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

**冻结文件**：`factors/ivol_60_mkt.json` ｜ **记录 sha**：`5b786dc0c5e551ec`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：style_r2,residual_ic
- 点时规则：catalog 注明「t日收盘后可得」
- catalog 实施注意：单因子市场模型口径（非FF3）；用于补全库内缺数据源的IVOL_60；高风格暴露预期

## kdj

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`70f1c309e16c72cc` ｜ **冻结**：2026-12-28T15:51:44Z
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

**冻结文件**：`factors/kdj.json` ｜ **记录 sha**：`ceb89e198ebc1407`

**待解决**：
- 原文只列指标名称，参数（14日RSI / 9,12,26 MACD / 9,3,3 KDJ）为通用默认值，需人工确认

## kplus_20

- **分类**：技术/K线微结构 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`2bf7155e3ab36f01` ｜ **冻结**：2026-12-28T15:51:44Z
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

**冻结文件**：`factors/kplus_20.json` ｜ **记录 sha**：`54acfc45b2d2d9ac`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：rank_ic,cost_adjusted_return,parameter_perturbation
- 点时规则：catalog 注明「仅用当日及前一日价量，t日收盘后可得，无点时问题」
- catalog 实施注意：原文样本为全体A股（IC -0.049）；第三方复现纯多头含成本仅+6.7%，收益偏空头端，A股做空受限；沪深300大盘股上信号弱

## ky_smart_money_factor

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：高频/逐笔(不适用中低频) ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`0dda31bb04e8cf63` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P4 ｜ **得分**：61.12

**投资逻辑**：开源金工「聪明钱因子」系列：以聪明钱因子为例，把 AI 工具贯穿因子改进全过程；本篇将深度学习框架应用于分钟至逐笔的高频数据挖掘。

**定义**：开源证券（魏建榕、盛少成）「市场微观结构研究系列（35）」：聪明钱因子 + 深度学习框架，从分钟至逐笔数据挖掘高频 alpha。

**公式**

```
待公式：聪明钱因子（分钟/逐笔大单资金流方向加权），本系列 35 篇为深度学习增强版
```

- 标准化（ASCII）：`待公式：聪明钱因子（分钟/逐笔大单资金流方向加权），本系列 35 篇为深度学习增强版`（placeholder，面板可得：False）

- 原始式：`摘要未给出算式（原文：开源证券-市场微观结构研究系列（35）：高频alpha挖掘，AI赋能深度学习框架搭建，需取 PDF 正文）`
- 出处：慧博详情页摘要（2026-12-16，20页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| N/A | 摘要未给变量表，需查原文 | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**自报指标出处**：摘要未给数值；属高频策略

**血缘**：券商研报《开源证券-市场微观结构研究系列（35）：高频alpha挖掘，AI赋能深度学习框架搭建》（开源证券 魏建榕，盛少成，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/82c981ad385a8c625688d4b5d4f89ada.html

**冻结文件**：`factors/ky_smart_money_factor.json` ｜ **记录 sha**：`78aa95b553293d31`

**待解决**：
- 高频/逐笔因子，按 SKILL 02 需标注对中低频库的适用性（可能不合规）
- 公式未公开（慧博摘要）

## lex_momentum

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`9b33149b2a5bf15a` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：79.4

**投资逻辑**：h日动量：低状态=弱/负动量，高状态=强正动量；LEXICON 用该描述的横截面分位（θ=0.2）构造低/中/高三态自然语言锚，再经最优传输组合成因子。

**定义**：h日动量：低状态=弱/负动量，高状态=强正动量

**公式**

```
ROC_h = Ref(close,h)/close - 1  （h∈{5,10,20,30,60}）
```

- 标准化（ASCII）：`ROC_h = Ref(close,h)/close - 1  （h∈{5,10,20,30,60}）`（ok，面板可得：True）

- 字段：close

- 原始式：`ROC_h = Ref(c,h)/c - 1`
- 出处：arXiv:2612.23417 Appendix A, Table 5 (p.14) — Qlib Alpha158 同源算子

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| c | 收盘价 | - |
| h | 回看窗口∈{5,10,20,30,60} | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 2：LEXICON CSI 300 RankIC 0.0773、RankICIR 0.4326（模型层，非单描述符）；单一描述符IC未报告

**血缘**：高校论文《LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction》（Namhyoung Kim; Jiwon Park; Yosep Na; Jae Wook Song (Hanyang University)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2612.23417

**冻结文件**：`factors/lex_momentum.json` ｜ **记录 sha**：`e380134709669720`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

## lex_price_volume_confirmation

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`53bad80929f378a9` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：79.4

**投资逻辑**：量价确认：低=量价背离，高=量价同向确认；LEXICON 用该描述的横截面分位（θ=0.2）构造低/中/高三态自然语言锚，再经最优传输组合成因子。

**定义**：量价确认：低=量价背离，高=量价同向确认

**公式**

```
CORD_h = corr(close_t/close_{t-1}, log(1+volume_t/volume_{t-1})) over h  （h∈{5,10,20,30,60}）
```

- 标准化（ASCII）：`CORD_h = corr(close_t/close_{t-1}, log(1+volume_t/volume_{t-1})) over h  （h∈{5,10,20,30,60}）`（ok，面板可得：True）

- 字段：close, volume

- 原始式：`CORD_h = Corr(c_t/c_{t-1}, log(1+v_t/v_{t-1}))`
- 出处：arXiv:2612.23417 Appendix A, Table 5 (p.14) — Qlib Alpha158 同源算子

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| c | 收盘价 | - |
| v | 成交量 | - |
| h | 回看窗口 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 2：LEXICON CSI 300 RankIC 0.0773、RankICIR 0.4326（模型层，非单描述符）；单一描述符IC未报告

**血缘**：高校论文《LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction》（Namhyoung Kim; Jiwon Park; Yosep Na; Jae Wook Song (Hanyang University)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2612.23417

**冻结文件**：`factors/lex_price_volume_confirmation.json` ｜ **记录 sha**：`54edaf325af7de38`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

## lex_range_position

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`2ee42b61d116caab` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：79.4

**投资逻辑**：区间位置：接近近期区间底部=低，接近顶部=高；LEXICON 用该描述的横截面分位（θ=0.2）构造低/中/高三态自然语言锚，再经最优传输组合成因子。

**定义**：区间位置：接近近期区间底部=低，接近顶部=高

**公式**

```
RSV_h = (close - min(low,h)) / (max(high,h) - min(low,h))  （h∈{5,10,20,30,60}）
```

- 标准化（ASCII）：`RSV_h = (close - min(low,h)) / (max(high,h) - min(low,h))  （h∈{5,10,20,30,60}）`（ok，面板可得：True）

- 字段：close, high, low

- 原始式：`RSV_h = (c - Min(l,h)) / (Max(u,h) - Min(l,h))`
- 出处：arXiv:2612.23417 Appendix A, Table 5 (p.14) — Qlib Alpha158 同源算子

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| l | 最低价 | - |
| u | 最高价 | - |
| h | 回看窗口 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 2：LEXICON CSI 300 RankIC 0.0773、RankICIR 0.4326（模型层，非单描述符）；单一描述符IC未报告

**血缘**：高校论文《LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction》（Namhyoung Kim; Jiwon Park; Yosep Na; Jae Wook Song (Hanyang University)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2612.23417

**冻结文件**：`factors/lex_range_position.json` ｜ **记录 sha**：`c0ab06f1e02a2e7d`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

## lex_realized_vol

- **分类**：低波动因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`ecb4ce414e22daa3` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：79.4

**投资逻辑**：已实现波动率：低状态=价格波动温和，高状态=波动放大；LEXICON 用该描述的横截面分位（θ=0.2）构造低/中/高三态自然语言锚，再经最优传输组合成因子。

**定义**：已实现波动率：低状态=价格波动温和，高状态=波动放大

**公式**

```
STD_h = std(close,h)/close  （h∈{5,10,20,30,60}）
```

- 标准化（ASCII）：`STD_h = std(close,h)/close  （h∈{5,10,20,30,60}）`（ok，面板可得：True）

- 字段：close

- 原始式：`STD_h = Std(c,h)/c`
- 出处：arXiv:2612.23417 Appendix A, Table 5 (p.14) — Qlib Alpha158 同源算子

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| c | 收盘价 | - |
| h | 回看窗口 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 2：LEXICON CSI 300 RankIC 0.0773、RankICIR 0.4326（模型层，非单描述符）；单一描述符IC未报告

**血缘**：高校论文《LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction》（Namhyoung Kim; Jiwon Park; Yosep Na; Jae Wook Song (Hanyang University)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2612.23417

**冻结文件**：`factors/lex_realized_vol.json` ｜ **记录 sha**：`cc5aa33f89b76af1`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

## lex_relative_volume

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`3bbf7b1a4d1b19fe` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：79.4

**投资逻辑**：相对成交量：低=当前量异常低，高=量能放大；LEXICON 用该描述的横截面分位（θ=0.2）构造低/中/高三态自然语言锚，再经最优传输组合成因子。

**定义**：相对成交量：低=当前量异常低，高=量能放大

**公式**

```
VMA_h = mean(volume,h)/volume  （h∈{5,10,20,30,60}）
```

- 标准化（ASCII）：`VMA_h = mean(volume,h)/volume  （h∈{5,10,20,30,60}）`（ok，面板可得：True）

- 字段：volume

- 原始式：`VMA_h = Mean(v,h)/v`
- 出处：arXiv:2612.23417 Appendix A, Table 5 (p.14) — Qlib Alpha158 同源算子

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| v | 成交量 | - |
| h | 回看窗口 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 2：LEXICON CSI 300 RankIC 0.0773、RankICIR 0.4326（模型层，非单描述符）；单一描述符IC未报告

**血缘**：高校论文《LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction》（Namhyoung Kim; Jiwon Park; Yosep Na; Jae Wook Song (Hanyang University)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2612.23417

**冻结文件**：`factors/lex_relative_volume.json` ｜ **记录 sha**：`2f389e37f8c3bf70`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

## lex_return_balance

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`f116e28677122419` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：79.4

**投资逻辑**：涨跌幅度平衡：高=正向涨跌主导；LEXICON 用该描述的横截面分位（θ=0.2）构造低/中/高三态自然语言锚，再经最优传输组合成因子。

**定义**：涨跌幅度平衡：高=正向涨跌主导

**公式**

```
SUMD_h = (sum(gains) - sum(losses)) / sum(|Δclose|)  （h∈{5,10,20,30,60}）
```

- 标准化（ASCII）：`SUMD_h = (sum(gains) - sum(losses)) / sum(|Δclose|)  （h∈{5,10,20,30,60}）`（ok，面板可得：True）

- 字段：close

- 原始式：`SUMD_h = (Σ gains - Σ losses) / Σ|Δc|`
- 出处：arXiv:2612.23417 Appendix A, Table 5 (p.14) — Qlib Alpha158 同源算子

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| c | 收盘价 | - |
| h | 回看窗口 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 2：LEXICON CSI 300 RankIC 0.0773、RankICIR 0.4326（模型层，非单描述符）；单一描述符IC未报告

**血缘**：高校论文《LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction》（Namhyoung Kim; Jiwon Park; Yosep Na; Jae Wook Song (Hanyang University)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2612.23417

**冻结文件**：`factors/lex_return_balance.json` ｜ **记录 sha**：`bc0eb857e401422b`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

## lex_trend_slope

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`230c6eed8edfa95d` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：79.4

**投资逻辑**：价格线性趋势斜率，正=上升趋势；LEXICON 用该描述的横截面分位（θ=0.2）构造低/中/高三态自然语言锚，再经最优传输组合成因子。

**定义**：价格线性趋势斜率，正=上升趋势

**公式**

```
BETA_h = slope(close_t ~ t, h)/close  （h∈{5,10,20,30,60}）
```

- 标准化（ASCII）：`BETA_h = slope(close_t ~ t, h)/close  （h∈{5,10,20,30,60}）`（ok，面板可得：True）

- 字段：close

- 原始式：`BETA_h = Slope(c,h)/c`
- 出处：arXiv:2612.23417 Appendix A, Table 5 (p.14) — Qlib Alpha158 同源算子

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| c | 收盘价 | - |
| h | 回看窗口 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 2：LEXICON CSI 300 RankIC 0.0773、RankICIR 0.4326（模型层，非单描述符）；单一描述符IC未报告

**血缘**：高校论文《LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction》（Namhyoung Kim; Jiwon Park; Yosep Na; Jae Wook Song (Hanyang University)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2612.23417

**冻结文件**：`factors/lex_trend_slope.json` ｜ **记录 sha**：`1707aca792640feb`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

## lex_trend_strength

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`a9cb2414126073b0` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：79.4

**投资逻辑**：趋势强度（拟合R²），高=趋势稳定持续；LEXICON 用该描述的横截面分位（θ=0.2）构造低/中/高三态自然语言锚，再经最优传输组合成因子。

**定义**：趋势强度（拟合R²），高=趋势稳定持续

**公式**

```
RSQR_h = R²(close ~ t) over h  （h∈{5,10,20,30,60}）
```

- 标准化（ASCII）：`RSQR_h = R²(close ~ t) over h  （h∈{5,10,20,30,60}）`（ok，面板可得：True）

- 字段：close

- 原始式：`RSQR_h = R² of linear close–time fit over h`
- 出处：arXiv:2612.23417 Appendix A, Table 5 (p.14) — Qlib Alpha158 同源算子

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| c | 收盘价 | - |
| h | 回看窗口 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 2：LEXICON CSI 300 RankIC 0.0773、RankICIR 0.4326（模型层，非单描述符）；单一描述符IC未报告

**血缘**：高校论文《LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction》（Namhyoung Kim; Jiwon Park; Yosep Na; Jae Wook Song (Hanyang University)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2612.23417

**冻结文件**：`factors/lex_trend_strength.json` ｜ **记录 sha**：`d73b978eec564937`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

## lex_updown_balance

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`8d40a1e2ec508a35` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：79.4

**投资逻辑**：涨跌日平衡：高=上涨日多于下跌日；LEXICON 用该描述的横截面分位（θ=0.2）构造低/中/高三态自然语言锚，再经最优传输组合成因子。

**定义**：涨跌日平衡：高=上涨日多于下跌日

**公式**

```
CNTD_h = mean(up_day) - mean(down_day) over h  （h∈{5,10,20,30,60}）
```

- 标准化（ASCII）：`CNTD_h = mean(up_day) - mean(down_day) over h  （h∈{5,10,20,30,60}）`（ok，面板可得：True）

- 字段：close

- 原始式：`CNTD_h = 上涨日占比 - 下跌日占比`
- 出处：arXiv:2612.23417 Appendix A, Table 5 (p.14) — Qlib Alpha158 同源算子

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| h | 回看窗口 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 2：LEXICON CSI 300 RankIC 0.0773、RankICIR 0.4326（模型层，非单描述符）；单一描述符IC未报告

**血缘**：高校论文《LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction》（Namhyoung Kim; Jiwon Park; Yosep Na; Jae Wook Song (Hanyang University)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2612.23417

**冻结文件**：`factors/lex_updown_balance.json` ｜ **记录 sha**：`e6639d37c86462c0`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

## lex_volume_trend

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`931fd7bf97f91f9e` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：79.4

**投资逻辑**：成交量趋势：低=量能减弱，高=量能增强；LEXICON 用该描述的横截面分位（θ=0.2）构造低/中/高三态自然语言锚，再经最优传输组合成因子。

**定义**：成交量趋势：低=量能减弱，高=量能增强

**公式**

```
VSUMD_h = (sum(Δv gains) - sum(Δv losses)) / sum(|Δv|) over h  （h∈{5,10,20,30,60}）
```

- 标准化（ASCII）：`VSUMD_h = (sum(Δv gains) - sum(Δv losses)) / sum(|Δv|) over h  （h∈{5,10,20,30,60}）`（ok，面板可得：True）

- 字段：volume

- 原始式：`VSUMD_h: volume analogue of SUMD_h`
- 出处：arXiv:2612.23417 Appendix A, Table 5 (p.14) — Qlib Alpha158 同源算子

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| v | 成交量 | - |
| h | 回看窗口 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 2：LEXICON CSI 300 RankIC 0.0773、RankICIR 0.4326（模型层，非单描述符）；单一描述符IC未报告

**血缘**：高校论文《LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction》（Namhyoung Kim; Jiwon Park; Yosep Na; Jae Wook Song (Hanyang University)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2612.23417

**冻结文件**：`factors/lex_volume_trend.json` ｜ **记录 sha**：`681fb93595fe1c41`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

## lex_volume_variability

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`a7156ef9250c2a7f` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：79.4

**投资逻辑**：成交量波动率：低=量能稳定，高=量能剧烈波动；LEXICON 用该描述的横截面分位（θ=0.2）构造低/中/高三态自然语言锚，再经最优传输组合成因子。

**定义**：成交量波动率：低=量能稳定，高=量能剧烈波动

**公式**

```
VSTD_h = std(volume,h)/volume  （h∈{5,10,20,30,60}）
```

- 标准化（ASCII）：`VSTD_h = std(volume,h)/volume  （h∈{5,10,20,30,60}）`（ok，面板可得：True）

- 字段：volume

- 原始式：`VSTD_h = Std(v,h)/v`
- 出处：arXiv:2612.23417 Appendix A, Table 5 (p.14) — Qlib Alpha158 同源算子

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| v | 成交量 | - |
| h | 回看窗口 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：Table 2：LEXICON CSI 300 RankIC 0.0773、RankICIR 0.4326（模型层，非单描述符）；单一描述符IC未报告

**血缘**：高校论文《LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction》（Namhyoung Kim; Jiwon Park; Yosep Na; Jae Wook Song (Hanyang University)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2612.23417

**冻结文件**：`factors/lex_volume_variability.json` ｜ **记录 sha**：`35108d44f0d27a4b`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

## lottery_max

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`82e71da463702fb9` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：84.4

**投资逻辑**：博彩偏好：曾出现单日极端涨幅的股票被高估，未来收益下行。

**定义**：博彩偏好：曾出现单日极端涨幅的股票被高估，未来收益下行。

**公式**

```
MAX = max(r_d) 过去20个交易日（Bali 2011）
```

- 标准化（ASCII）：`MAX = max(r_d) past_20d（Bali 2011）`（ok，面板可得：True）

- 字段：daily_return

- 原始式：`MAX = max(r_d) 过去20个交易日（Bali 2011）`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| r_d | 日收益率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§3.3 池化IC（成分参照值）：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/lottery_max.json` ｜ **记录 sha**：`ccd4faa718eb7b3c`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## macd

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`09b02706c0591bc1` ｜ **冻结**：2026-12-28T15:51:44Z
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

**冻结文件**：`factors/macd.json` ｜ **记录 sha**：`1cde907968f3fc45`

**待解决**：
- 原文只列指标名称，参数（14日RSI / 9,12,26 MACD / 9,3,3 KDJ）为通用默认值，需人工确认

## market_beta

- **分类**：低波动因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`7ba0b7fbd9d5b401` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：高beta风险溢价与低beta异常并存，beta是横截面定价核心。

**定义**：高beta风险溢价与低beta异常并存，beta是横截面定价核心。

**公式**

```
BETA = Cov(r_i, r_m) / Var(r_m)（过去252日滚动）
```

- 标准化（ASCII）：`BETA = Cov(r_i, r_m) / Var(r_m)（rolling_252d）`（ok，面板可得：False）

- 字段：stock_return, market_return

- 原始式：`BETA = Cov(r_i, r_m) / Var(r_m)（过去252日滚动）`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| r_i | 个股日收益 | - |
| r_m | 市场日收益 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/market_beta.json` ｜ **记录 sha**：`8f8ebdf593821719`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## mo_log_mcap

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`695de54769a32a37` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：85.4

**投资逻辑**：Size 组：SHAP 第2（16.4%），小市值效应。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Size 组：SHAP 第2（16.4%），小市值效应。

**公式**

```
log(总市值)
```

- 标准化（ASCII）：`log(mkt_cap)`（ok，面板可得：True）

- 字段：mkt_cap

- 原始式：`Log of market cap`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| MV | 总市值 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_log_mcap.json` ｜ **记录 sha**：`f73e3abfef927fdb`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对

## mo_mom_12m

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`d8407ab23976e4fd` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P3 ｜ **得分**：81.8

**投资逻辑**：Behavioral 组：长期动量（SHAP 第3, 11.4%）。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Behavioral 组：长期动量（SHAP 第3, 11.4%）。

**公式**

```
过去12个月累计收益
```

- 标准化（ASCII）：`past_12mcum_return`（ok，面板可得：True）

- 字段：close

- 原始式：`12-month momentum`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| P | 复权价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_mom_12m.json` ｜ **记录 sha**：`6bfb4bb9ecd16fb7`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对

## mo_mom_3m

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`121f464dbb2ff8f1` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P3 ｜ **得分**：81.8

**投资逻辑**：Behavioral 组：中期动量。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Behavioral 组：中期动量。

**公式**

```
过去3个月累计收益
```

- 标准化（ASCII）：`past_3mcum_return`（ok，面板可得：True）

- 字段：close

- 原始式：`3-month momentum`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| P | 复权价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_mom_3m.json` ｜ **记录 sha**：`3e2da94bb43c63f6`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对

## mo_mom_6m

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`1085f26927adbc01` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P3 ｜ **得分**：81.8

**投资逻辑**：Behavioral 组：中期动量。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Behavioral 组：中期动量。

**公式**

```
过去6个月累计收益
```

- 标准化（ASCII）：`past_6mcum_return`（ok，面板可得：True）

- 字段：close

- 原始式：`6-month momentum`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| P | 复权价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_mom_6m.json` ｜ **记录 sha**：`234522f1c7cf413b`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对

## mo_np_margin

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`11e96037036f5c0c` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P3 ｜ **得分**：81.8

**投资逻辑**：Fundamental 组：净利率。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Fundamental 组：净利率。

**公式**

```
季度销售净利率，滞后一季度前向填充
```

- 标准化（ASCII）：`np_margin，lag_1q_ffill`（ok，面板可得：True）

- 字段：np_margin

- 原始式：`Net profit margin (quarterly, ffill w/ 1q lag)`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| NPM | 季度销售净利率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_np_margin.json` ｜ **记录 sha**：`bde7ab8c70f90ef1`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对

## mo_pb

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`3c386d3532543e1a` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：85.4

**投资逻辑**：Valuation 组：低 P/B 价值溢价。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Valuation 组：低 P/B 价值溢价。

**公式**

```
P/B 月度均值
```

- 标准化（ASCII）：`P/B monthly_mean`（ok，面板可得：True）

- 字段：pb

- 原始式：`Mean P/B`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| PB | 市净率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_pb.json` ｜ **记录 sha**：`e9a9631984f2287c`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对

## mo_pcf

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`5493f0a9f045cd9e` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：85.4

**投资逻辑**：Valuation 组：低 P/CF 现金流估值。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Valuation 组：低 P/CF 现金流估值。

**公式**

```
P/CF 月度均值
```

- 标准化（ASCII）：`P/CF monthly_mean`（ok，面板可得：True）

- 字段：pcf_ttm

- 原始式：`Mean P/CF`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| PCF | 市现率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_pcf.json` ｜ **记录 sha**：`0859ab11d456034d`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对
- 八门口径代算：字典写静态 P/E·P/S·P/CF，面板只有 TTM 报价（pe_ttm/ps_ttm/pcf_ttm），按 TTM 代算

## mo_pe

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`8e6ae37557bfa5cb` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：85.4

**投资逻辑**：Valuation 组：低 P/E 长期跑赢（价值溢价）。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Valuation 组：低 P/E 长期跑赢（价值溢价）。

**公式**

```
P/E 月度均值
```

- 标准化（ASCII）：`P/E monthly_mean`（ok，面板可得：True）

- 字段：pe_ttm

- 原始式：`Mean P/E (monthly average of daily P/E)`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| PE | 日度市盈率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_pe.json` ｜ **记录 sha**：`dffd2588e3f762c9`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对
- 八门口径代算：字典写静态 P/E·P/S·P/CF，面板只有 TTM 报价（pe_ttm/ps_ttm/pcf_ttm），按 TTM 代算

## mo_ps

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`4b41570e188b3758` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：85.4

**投资逻辑**：Valuation 组：低 P/S 收入估值。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Valuation 组：低 P/S 收入估值。

**公式**

```
P/S 月度均值
```

- 标准化（ASCII）：`P/S monthly_mean`（ok，面板可得：True）

- 字段：ps_ttm

- 原始式：`Mean P/S`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| PS | 市销率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_ps.json` ｜ **记录 sha**：`805b1454c65fdea0`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对
- 八门口径代算：字典写静态 P/E·P/S·P/CF，面板只有 TTM 报价（pe_ttm/ps_ttm/pcf_ttm），按 TTM 代算

## mo_return

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`0aa80ca3cd24981e` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：reference_only ｜ **dict_tier**：candidate ｜ **复核优先级**：P3 ｜ **得分**：81.8

**重复关系**：与 `reversal_1m` 八门指标向量逐位同值（batch_run_32+batch_run_31+batch_run_33_rpv：rank_ic 0.010181 / t 1.444099 / net -0.177973）→ 本行只是留档副本，不入策略池。

**投资逻辑**：Behavioral 组：短期反转/动量混合。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Behavioral 组：短期反转/动量混合。

**公式**

```
月内累计收益率（剔除<10交易日的股票月）
```

- 标准化（ASCII）：`monthly_cum_return(drop months with <10 trading days)`（ok，面板可得：True）

- 字段：close

- 原始式：`Monthly return`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| r | 日收益率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_return.json` ｜ **记录 sha**：`91f5c8ae16485594`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对

## mo_roe

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`fda92245f68937b6` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P3 ｜ **得分**：81.8

**投资逻辑**：Fundamental 组：盈利能力。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Fundamental 组：盈利能力。

**公式**

```
季度 ROE 均值，滞后一季度前向填充
```

- 标准化（ASCII）：`roe，lag_1q_ffill`（ok，面板可得：True）

- 字段：roe

- 原始式：`ROE (avg, quarterly, forward-filled with one-quarter lag)`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| ROE | 季度净资产收益率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_roe.json` ｜ **记录 sha**：`1edbc0074235e9f6`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对

## mo_turnover

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`bb63e6a8d83d2ecc` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：reference_only ｜ **dict_tier**：candidate ｜ **复核优先级**：P3 ｜ **得分**：81.8

**重复关系**：与 `turnover_20` 八门指标向量逐位同值（batch_run_32+batch_run_31+batch_run_33_rpv：rank_ic 0.061566 / t 6.553527 / net -0.088098）→ 本行只是留档副本，不入策略池。

**投资逻辑**：Behavioral 组：SHAP 排名第1（16.5%），高换手伴随后续低收益。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Behavioral 组：SHAP 排名第1（16.5%），高换手伴随后续低收益。

**公式**

```
月度平均换手率
```

- 标准化（ASCII）：`monthly_meanturnover_rate`（ok，面板可得：True）

- 字段：turnover_rate

- 原始式：`Mean turnover (%)`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| TO | 日换手率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_turnover.json` ｜ **记录 sha**：`55ce68778e39987b`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对

## mo_volatility

- **分类**：低波动因子 ｜ **方向**：positive ｜ **频率**：月频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`eec58f81e5c39b50` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P3 ｜ **得分**：81.8

**投资逻辑**：Behavioral 组：高波动负向预测。 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。

**定义**：Behavioral 组：高波动负向预测。

**公式**

```
月内日收益率标准差
```

- 标准化（ASCII）：`monthly_daily_ret_std`（ok，面板可得：True）

- 字段：daily_return

- 原始式：`Intra-month return volatility`
- 出处：arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| r | 日收益率 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数

**血缘**：高校论文《Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market》（Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2606.12843

**冻结文件**：`factors/mo_volatility.json` ｜ **记录 sha**：`ecd939823457c281`

**待解决**：
- rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对

## mom_24_1

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`d4eb2c00663700d5` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：24 个月长期动量、跳过最近 1 个月：close(t−21)/close(t−504)−1，长期趋势延续。

**定义**：close[t-504]/close[t-21]-1（24个月动量，跳过最近1月）

**公式**

```
DELAY(CLOSE, 21) / DELAY(CLOSE, 504) - 1
```

- 标准化（ASCII）：`DELAY(CLOSE, 21) / DELAY(CLOSE, 504) - 1`（ok，面板可得：True）

- 字段：close

- 原始式：`close[t-504]/close[t-21]-1（24个月动量，跳过最近1月）`
- 出处：catalog_dictionary_1125.csv（factor=长期动量 MOM_24_1）p13 图表7

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价（复权） | - |

**数据需求**：A股日频价量（日线收盘价）

**自报指标出处**：catalog_dictionary_1125.csv（factor=长期动量 MOM_24_1）: ic=未披露, icir=, 未披露（原文称长期动量因子出色）

**血缘**：公开因子库《华泰证券《华泰单因子测试之海量技术因子》（华泰多因子11）2019-05-21，林晓明、陈烨、李子钰 / Kakushadze (2016)《101 Formulaic Alphas》arXiv:1601.00991》（华泰证券 / WorldQuant (Kakushadze 2016)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/pdf/1601.00991

**冻结文件**：`factors/mom_24_1.json` ｜ **记录 sha**：`52c11aa5dd0640b0`

**待解决**：
- 我方尚未自算：IC/IC_IR 为华泰研报披露值（is_author_claimed=true，2010–2019 全A、T=20 月频、未中性化），口径与本地面板（2020–2026、483,903 行）不同
- 研报口径的 T=20 月频调仓未复刻：我方按日频面板逐日重算，不做 20 日降频
- catalog 的 ic 为百分数口径（如 4.96 表示 4.96%），入库时已除以 100 记为小数 IC

## momentum_12_1

- **分类**：动量与反转因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`1f770f8b80355e7a` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：84.4

**投资逻辑**：剔除最近1个月的中期动量，跨期动量溢价。

**定义**：剔除最近1个月的中期动量，跨期动量溢价。

**公式**

```
MOM12_1 = 股价_{t-21} / 股价_{t-252} - 1
```

- 标准化（ASCII）：`MOM12_1 = close_{t-21} / close_{t-252} - 1`（ok，面板可得：True）

- 字段：close

- 原始式：`MOM12_1 = 股价_{t-21} / 股价_{t-252} - 1`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| P | 复权收盘价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§3.3 池化IC（成分参照值）：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/momentum_12_1.json` ｜ **记录 sha**：`33298142fd04c411`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## net_margin

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`467bb8d40d6b51e9` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：销售净利率反映成本管控与终局盈利质量。

**定义**：销售净利率反映成本管控与终局盈利质量。

**公式**

```
NM = 净利润(TTM) / 营业收入(TTM)
```

- 标准化（ASCII）：`NM = net_income_ttm / revenue_ttm`（ok，面板可得：False）

- 字段：revenue_ttm, net_income_ttm

- 原始式：`NM = 净利润(TTM) / 营业收入(TTM)`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| NI | 净利润TTM | - |
| REV | 营业收入TTM | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/net_margin.json` ｜ **记录 sha**：`d929a4513eb21220`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## nret_20

- **分类**：动量与反转因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`f08af5b84a05ad35` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：隔夜收益（开盘/昨收−1）的信息含量，catalog 称 NRet20 呈动量特征且与 PLUS20 近零相关。

**定义**：NRet=开盘/昨收−1，取20日均值

**公式**

```
MEAN(open / prev_close - 1, 20)
```

- 标准化（ASCII）：`MEAN(open / prev_close - 1, 20)`（ok，面板可得：True）

- 字段：open, prev_close

- 原始式：`NRet=开盘/昨收−1，取20日均值`
- 出处：factor-library/A股中低频因子库.csv（因子ID=NRET_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| open | 开盘价（复权基准） | - |
| prev_close | 前一交易日收盘价 | - |

**数据需求**：A股日频行情（开盘价、昨收）

**自报指标出处**：catalog_dictionary_1125.csv（factor=NRET_20）: ic=-0.011, t=-2.43, icir=-0.082, net=-0.1091, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/nret_20.json` ｜ **记录 sha**：`e3f978a33037550c`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：residual_ic,cost_adjusted_return,dd_vol_ratio
- 点时规则：catalog 注明「t日开盘价+前日收盘即可」
- catalog 实施注意：原文称NRet20呈动量特征且与PLUS20近零相关；隔夜信息在A股受涨跌停/停牌影响需过滤
- 与我方 momentum_12_1 / reversal_1m 同属动量族，但只用隔夜腿（open/prev_close）

## percent_accruals

- **分类**：盈利质量因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`c53b7dad2ac15a8f` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：应计占比高者未来收益低，盈利含金量差的代理变量。

**定义**：应计占比高者未来收益低，盈利含金量差的代理变量。

**公式**

```
PACC = (NI_t - CFO_t) / |NI_t|
```

- 标准化（ASCII）：`PACC = (NI_t - CFO_t) / |NI_t|`（ok，面板可得：False）

- 原始式：`PACC = (NI_t - CFO_t) / |NI_t|`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| NI | 净利润TTM | - |
| CFO | 经营现金流TTM | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/percent_accruals.json` ｜ **记录 sha**：`1be2c9724ecde9cc`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## plus_20

- **分类**：技术/K线微结构 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`50813253ecfd7caa` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：影线差 PLUS：下影线减上影线（以今收为参照），衡量下影线代表的承接强度。catalog 口径：过去20日 mean((2·close−high−low)/prev_close)。

**定义**：PLUS=(2·收盘−最高−最低)/昨收，20日均值（下影线−上影线，以今收为参照）

**公式**

```
MEAN((2 * close - high - low) / prev_close, 20)
```

- 标准化（ASCII）：`MEAN((2 * close - high - low) / prev_close, 20)`（ok，面板可得：True）

- 字段：close, high, low, prev_close

- 原始式：`PLUS=(2·收盘−最高−最低)/昨收，20日均值（下影线−上影线，以今收为参照）`
- 出处：factor-library/A股中低频因子库.csv（因子ID=PLUS_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| high | 最高价（复权基准） | - |
| low | 最低价（复权基准） | - |
| close | 收盘价（复权基准） | - |
| prev_close | 前一交易日收盘价 | - |

**数据需求**：A股日频行情（最高、最低、收盘、昨收）

**自报指标出处**：catalog_dictionary_1125.csv（factor=PLUS_20）: ic=0.0012, t=0.18, icir=0.006, net=-0.0519, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/plus_20.json` ｜ **记录 sha**：`3c8864ef5f55d5c6`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：rank_ic,residual_ic,cost_adjusted_return,parameter_perturbation
- 点时规则：catalog 注明「t日收盘后可得」
- catalog 实施注意：原文PLUS20月度IC约-0.05；呈反转特征，与NRet20相关性近零，可作KPLUS的分解对照

## ppo

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`5a269412f38ecdbb` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：百分比价格振荡器（MACD 的标准化版本），趋势强度信号。

**定义**：百分比价格振荡器（MACD 的标准化版本），趋势强度信号。

**公式**

```
PPO = (EMA_12 - EMA_26) / EMA_26
```

- 标准化（ASCII）：`PPO = (EMA_12 - EMA_26) / EMA_26`（ok，面板可得：False）

- 原始式：`PPO = (EMA_12 - EMA_26) / EMA_26`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| EMA | 指数移动平均(12/26日) | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/ppo.json` ｜ **记录 sha**：`833bb729992f8437`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## price_to_sales_ttm

- **分类**：估值因子 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：broker_public_abstract ｜ **指纹**：`f449bd4ac2e7285a` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P3 ｜ **得分**：84.2

**投资逻辑**：市销率因子定义：市销率＝总市值÷营业收入（TTM）＝股价÷每股营业收入（TTM）。小费雪《超级强势股》认为营业收入比利润更难被会计政策扭曲，是更可靠的估值之锚。

**定义**：源达信息（吴起涤）转述小费雪「超级强势股」市销率理论：市销率=总市值/营业收入(TTM)。摘要明确给出公式，属 prose 级但公式可核实。

**公式**

```
PS = 总市值 / 营业收入(TTM)
```

- 标准化（ASCII）：`PS = mkt_cap / revenue_ttm`（ok，面板可得：False）

- 字段：revenue_ttm, mkt_cap

- 原始式：`市销率 = 总市值 ÷ 营业收入（TTM）= 股价 ÷ 每股营业收入（TTM）`
- 出处：慧博详情页摘要（2026-11-27，15页）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| MV | 总市值 | - |
| REV_TTM | 营业收入TTM | - |
| P | 股价 | - |
| SPS_TTM | 每股营业收入TTM | - |

**数据需求**：A股日频行情（开高低收/成交量/换手率/流通市值）, 季度财报（按公告日 PIT 合并）

**自报指标出处**：摘要给出市销率定义与组合策略结论，未给单因子 IC 数值

**血缘**：券商研报《源达信息-金融工程研究：基于小费雪市销率理论的因子检测与组合策略研究》（源达信息 吴起涤，prose_archive） ← `add_dict_factors.py` ｜ https://www.hibor.com.cn/data/613091f969a9462991981d5e53bc1a40.html

**冻结文件**：`factors/price_to_sales_ttm.json` ｜ **记录 sha**：`984c305177a28478`

**待解决**：
- 公式/变量表需原文确认（慧博 PDF 需登录）

## q33_max_ret_1m

- **分类**：技术/极端收益 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：quant_api_33 ｜ **指纹**：`4312ab404d0076b2` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：近 21 个交易日里最大的单日涨幅：近一月出过极端大涨的股票（彩票效应），未来 20 日偏弱。

**定义**：MAX(CLOSE / DELAY(CLOSE, 1) - 1, 21)

**公式**

```
MAX(CLOSE / DELAY(CLOSE, 1) - 1, 21)
```

- 标准化（ASCII）：`MAX(CLOSE / DELAY(CLOSE, 1) - 1, 21)`（ok，面板可得：True）

- 字段：close

- 原始式：`MAX(CLOSE / DELAY(CLOSE, 1) - 1, 21)`
- 出处：因子清单（q33_max_ret_1m）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_36_libs（20 日口径，本地独立重算）: rank_ic=0.094974, t=12.3075, net_annual=0.103344, coverage=0.994382

**血缘**：公开因子库《公开量化 API 因子清单 quant_api_33 / 本地实现 libraries/quant_api_33》（公开量化 API 因子清单，metadata） ← `add_dict_factors.py` ｜ https://github.com/microsoft/qlib

**冻结文件**：`factors/q33_max_ret_1m.json` ｜ **记录 sha**：`f379ef101d412561`

**待解决**：
- 公式来源为公开因子集，本地实现已与编译器公式逐位对账（秩相关 0.999~1.000）

## receivables_to_profit

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`1eaaabab3e7af62f` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：应收账款相对利润越高，收入确认越激进、回款质量越差。

**定义**：应收账款相对利润越高，收入确认越激进、回款质量越差。

**公式**

```
RTP = 应收账款 / 净利润
```

- 标准化（ASCII）：`RTP = receivables / net_income`（ok，面板可得：False）

- 字段：receivables, net_income

- 原始式：`RTP = 应收账款 / 净利润`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| AR | 应收账款 | - |
| NI | 净利润TTM | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/receivables_to_profit.json` ｜ **记录 sha**：`3e8a97f7596f02c3`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## reversal_1m

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`ffd8c5a70f5caeb5` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：84.4

**投资逻辑**：最近1个月涨跌的短期反转，流动性冲击与过度反应修正。

**定义**：最近1个月涨跌的短期反转，流动性冲击与过度反应修正。

**公式**

```
REV1M = -(股价_t / 股价_{t-21} - 1)
```

- 标准化（ASCII）：`REV1M = -(close_t / close_{t-21} - 1)`（ok，面板可得：True）

- 字段：close

- 原始式：`REV1M = -(股价_t / 股价_{t-21} - 1)`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| P | 复权收盘价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§3.3 池化IC（成分参照值）：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/reversal_1m.json` ｜ **记录 sha**：`d53cdeacdc5e69cb`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## roa

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`2c762a26cd50058f` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：资产使用效率越高，经营质量与现金创造能力越强。

**定义**：资产使用效率越高，经营质量与现金创造能力越强。

**公式**

```
ROA = 净利润(TTM) / 总资产
```

- 标准化（ASCII）：`ROA = net_income_ttm / total_assets`（ok，面板可得：False）

- 字段：net_income_ttm, total_assets, roa

- 原始式：`ROA = 净利润(TTM) / 总资产`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| NI | 净利润TTM | - |
| TA | 总资产 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/roa.json` ｜ **记录 sha**：`64a38f60b61572c0`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## roe

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`03404e9f90650202` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：股东资本回报率，高ROE隐性无形资产被市场低估。

**定义**：股东资本回报率，高ROE隐性无形资产被市场低估。

**公式**

```
ROE = 归母净利润(TTM) / 归母净资产
```

- 标准化（ASCII）：`ROE = net_income_attr_ttm / equity_attr`（ok，面板可得：False）

- 字段：net_income_attr_ttm, equity_attr, roe

- 原始式：`ROE = 归母净利润(TTM) / 归母净资产`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| NI | 归母净利润TTM | - |
| EQ | 归母净资产 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/roe.json` ｜ **记录 sha**：`78aa6fd5680d69f6`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## rsi

- **分类**：动量与反转因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`abce833e8087401f` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：86.0

**投资逻辑**：超买超卖：RSI 高位代表上涨动能过度，低位代表超卖。 该文仅将其作为 Technical agent 的日度输入（原文只列名称，未给参数细节），需人工确认窗口口径。

**定义**：超买超卖：RSI 高位代表上涨动能过度，低位代表超卖。

**公式**

```
RSI_14 = 100 - 100 / (1 + avg_gain_14 / avg_loss_14)
```

- 标准化（ASCII）：`RSI_14 = 100 - 100 / (1 + avg_gain_14 / avg_loss_14)`（ok，面板可得：False）

- 原始式：`RSI = 100 - 100/(1 + avg_gain/avg_loss) over 14 days`
- 出处：arXiv:2510.21147 §2.1 (p.10)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| close | 收盘价 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§2.1 列名；Table 3 单指标策略测试期绩效（CSI300，训练/测试划分见 §4）

**血缘**：高校论文《Hierarchical AI Multi-Agent Fundamental Investing: Evidence from China's A-Share Market》（Chujun He; Zhonghao Huang; Xiangguo Li; Ye Luo; Kewei Ma; Yuxuan Xiong (HKU); Xiaowei Zhang; Mingyang Zhao (HKUST)，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2510.21147

**冻结文件**：`factors/rsi.json` ｜ **记录 sha**：`8c6bed26c6af022d`

**待解决**：
- 原文只列指标名称，参数（14日RSI / 9,12,26 MACD / 9,3,3 KDJ）为通用默认值，需人工确认

## sales_growth

- **分类**：成长因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`340daa1ed123850c` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：销售增长代表需求端扩张，但需与估值匹配（Lakonishok 1994）。

**定义**：销售增长代表需求端扩张，但需与估值匹配（Lakonishok 1994）。

**公式**

```
SG = 营业收入(TTM)_t / 营业收入(TTM)_{t-4} - 1
```

- 标准化（ASCII）：`SG = revenue_ttm_t / revenue_ttm_{t-4} - 1`（ok，面板可得：False）

- 字段：revenue_ttm

- 原始式：`SG = 营业收入(TTM)_t / 营业收入(TTM)_{t-4} - 1`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| REV | 营业收入TTM | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/sales_growth.json` ｜ **记录 sha**：`67edc9600be50d49`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## sales_to_price

- **分类**：估值因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`e4aac6447962b2ff` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：市销率倒数，捕捉低估值但盈利不稳定的公司。

**定义**：市销率倒数，捕捉低估值但盈利不稳定的公司。

**公式**

```
S/P = 主营业务收入(TTM) / 流通市值
```

- 标准化（ASCII）：`S/P = revenue_ttm / float_mkt_cap`（ok，面板可得：False）

- 字段：revenue_ttm, float_mkt_cap

- 原始式：`S/P = 主营业务收入(TTM) / 流通市值`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| S | 营业收入TTM | - |
| MV | 流通市值 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/sales_to_price.json` ｜ **记录 sha**：`c6367fdb8b8b4c18`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## shadow_ratio_20

- **分类**：技术/收盘位置 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`df72649d6ee2e729` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：收盘价在当日区间中的位置，越靠近最高说明买盘越强。catalog 口径：过去20日 mean((close−low)/(high−low))。

**定义**：mean20((收盘−最低)/(最高−最低))

**公式**

```
MEAN((close - low) / (high - low), 20)
```

- 标准化（ASCII）：`MEAN((close - low) / (high - low), 20)`（ok，面板可得：True）

- 字段：close, high, low

- 原始式：`mean20((收盘−最低)/(最高−最低))`
- 出处：factor-library/A股中低频因子库.csv（因子ID=SHADOW_RATIO_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| high | 最高价（复权基准） | - |
| low | 最低价（复权基准） | - |
| close | 收盘价（复权基准） | - |

**数据需求**：A股日频行情（最高、最低、收盘）

**自报指标出处**：catalog_dictionary_1125.csv（factor=SHADOW_RATIO_20）: ic=0.013, t=1.91, icir=0.0645, net=-0.0101, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/shadow_ratio_20.json` ｜ **记录 sha**：`ecfe5eb4f6b9047c`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：residual_ic,cost_adjusted_return
- 点时规则：catalog 注明「t日收盘后可得」
- catalog 实施注意：与PLUS同源但为比率口径，可检验'影线相减优于相加'的说法

## standardized_earnings_surprise

- **分类**：成长因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：paper_definition ｜ **指纹**：`87c8bfd316381885` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P2 ｜ **得分**：84.4

**投资逻辑**：标准化盈利惊喜度，PEAD（盈余公告后漂移）核心变量。

**定义**：标准化盈利惊喜度，PEAD（盈余公告后漂移）核心变量。

**公式**

```
SUE = (EPS_t - EPS_{t-4}) / σ(EPS_t - EPS_{t-4})
```

- 标准化（ASCII）：`SUE = (EPS_t - EPS_{t-4}) / σ(EPS_t - EPS_{t-4})`（ok，面板可得：False）

- 原始式：`SUE = (EPS_t - EPS_{t-4}) / σ(EPS_t - EPS_{t-4})`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| EPS | 每股收益 | - |
| σ | 过去8季盈利惊喜标准差 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：§3.3 池化IC（成分参照值）：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/standardized_earnings_surprise.json` ｜ **记录 sha**：`2655820c86d9cfab`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## turnover_20

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`52e30528a4c420d2` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：换手率越高说明交易活跃/拥挤。catalog 口径：过去20个交易日每日换手率均值。

**定义**：过去20个交易日每日换手率均值。

**公式**

```
MEAN(turnover_rate, 20)
```

- 标准化（ASCII）：`MEAN(turnover_rate, 20)`（ok，面板可得：True）

- 字段：turnover_rate

- 原始式：`过去20个交易日每日换手率均值。`
- 出处：factor-library/A股中低频因子库.csv（因子ID=TURNOVER_20）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| turnover_rate | 日换手率 | - |

**数据需求**：A股日频行情（成交股数、流通股本）

**自报指标出处**：catalog_dictionary_1125.csv（factor=TURNOVER_20）: ic=0.0493, t=5.31, icir=0.1792, net=-0.0883, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/turnover_20.json` ｜ **记录 sha**：`317769eaeb3de735`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：residual_ic,cost_adjusted_return
- 点时规则：catalog 注明「使用点时流通股本」
- catalog 实施注意：高换手可能同时代表投机和拥挤；作为选股因子需中性化。
- 与我方 audit_low_turnover 同族不同式：那条只用当日换手（-turnover_t），本条是 20 日均值

## turnover_change

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`821dd2943cfaa95c` ｜ **冻结**：2026-12-28T15:51:44Z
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

**冻结文件**：`factors/turnover_change.json` ｜ **记录 sha**：`cb93269b1fe53ea4`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：residual_ic
- 点时规则：catalog 注明「截至截面时点」
- catalog 实施注意：极端事件/指数调整会导致跳升；单独做稳健性测试。

## turnover_vol_60

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`461a616c92e0ea03` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：换手率的波动性（活跃度稳定性）。catalog 口径：60日换手率标准差 / 均值。

**定义**：过去60日换手率标准差 / max(均值, epsilon)。

**公式**

```
STD(turnover_rate, 60) / MEAN(turnover_rate, 60)
```

- 标准化（ASCII）：`STD(turnover_rate, 60) / MEAN(turnover_rate, 60)`（ok，面板可得：True）

- 字段：turnover_rate

- 原始式：`过去60日换手率标准差 / max(均值, epsilon)。`
- 出处：factor-library/A股中低频因子库.csv（因子ID=TURNOVER_VOL_60）+ factor-library/因子字典.csv 实测列

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| turnover_rate | 日换手率 | - |

**数据需求**：A股日频行情（每日换手率）

**自报指标出处**：catalog_dictionary_1125.csv（factor=TURNOVER_VOL_60）: ic=0.0206, t=3.91, icir=0.1322, net=-0.0398, evidence=本库实测（真实A股面板 2020–2026）

**血缘**：公开因子库《A股中低频因子库（Hanming-C/factor-catalog）》（Hanming-C (GitHub factor-catalog)，metadata） ← `add_dict_factors.py` ｜ https://github.com/Hanming-C/factor-catalog

**冻结文件**：`factors/turnover_vol_60.json` ｜ **记录 sha**：`444d2b4b9e34579b`

**待解决**：
- 我方尚未自算：本条 IC/ICIR/t 为 catalog 自报复现值（is_author_claimed=true），需本地 8 门重算后以门结论为准
- catalog 自身复现状态「已复现未通过」；其 next_step：降换手/换 universe 复测：residual_ic,cost_adjusted_return
- 点时规则：catalog 注明「截至决策时点」
- catalog 实施注意：均值接近0时失稳；要设最小成交额/上市天数门槛。

## working_capital_to_sales

- **分类**：盈利质量因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：standard_definition_from_name ｜ **指纹**：`05b1e8be54c9b872` ｜ **冻结**：2026-12-22T06:48:42Z
- **状态**：rejected ｜ **dict_tier**：dictionary_only ｜ **复核优先级**：P1 ｜ **得分**：86.2

**投资逻辑**：营运资本占收入比重反映资金占用与运营效率。

**定义**：营运资本占收入比重反映资金占用与运营效率。

**公式**

```
WCS = (流动资产 - 流动负债) / 营业收入
```

- 标准化（ASCII）：`WCS = (current_assets - current_liabilities) / revenue`（ok，面板可得：False）

- 字段：revenue, current_assets, current_liabilities

- 原始式：`WCS = (流动资产 - 流动负债) / 营业收入`
- 出处：arXiv:2607.20168 §3.1, Table 1 (p.5)

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CA | 流动资产 | - |
| CL | 流动负债 | - |
| REV | 营业收入 | - |

**数据需求**：日度收盘价/成交量/换手率/流通市值（交易所快照）, 季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）

**自报指标出处**：论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021

**血缘**：高校论文《Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage》（Junchi Shen，full_text） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/2607.20168

**冻结文件**：`factors/working_capital_to_sales.json` ｜ **记录 sha**：`722fe8bc2c65bd16`

**待解决**：
- 论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径

## wq_alpha13

- **分类**：技术/价量相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`49484f4c4f98e8c3` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：收盘价秩与成交量秩的 5 日滚动协方差取负：价格分位与成交分位共同走高（放量上涨）的股票被看低。

**定义**：-1 * rank(covariance(rank(CLOSE), rank(VOLUME), 5))

**公式**

```
-1 * RANK(COV(RANK(CLOSE), RANK(VOLUME), 5))
```

- 标准化（ASCII）：`-1 * RANK(COV(RANK(CLOSE), RANK(VOLUME), 5))`（ok，面板可得：True）

- 字段：close, volume

- 原始式：`-1 * rank(covariance(rank(CLOSE), rank(VOLUME), 5))`
- 出处：catalog_dictionary_1125.csv（factor=WorldQuant Alpha#13）p13 图表7

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（日频 OPEN/CLOSE/HIGH/LOW/VOLUME/VWAP，全A 股票池，T=20 交易日（月频）调仓）

**自报指标出处**：catalog_dictionary_1125.csv（factor=WorldQuant Alpha#13）: ic=5.92, icir=0.95, Rank IC 均值 5.92%、IC_IR（非年化）0.95、IC>0 占比 83.30%；T=20 月频、因子未中性化；样本 2010/1/4–2019/4/30

**血缘**：公开因子库《华泰证券《华泰单因子测试之海量技术因子》（华泰多因子11）2019-05-21，林晓明、陈烨、李子钰 / Kakushadze (2016)《101 Formulaic Alphas》arXiv:1601.00991》（华泰证券 / WorldQuant (Kakushadze 2016)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/pdf/1601.00991

**冻结文件**：`factors/wq_alpha13.json` ｜ **记录 sha**：`ab4e634e1122258e`

**待解决**：
- 我方尚未自算：IC/IC_IR 为华泰研报披露值（is_author_claimed=true，2010–2019 全A、T=20 月频、未中性化），口径与本地面板（2020–2026、483,903 行）不同
- 研报口径的 T=20 月频调仓未复刻：我方按日频面板逐日重算，不做 20 日降频
- catalog 的 ic 为百分数口径（如 4.96 表示 4.96%），入库时已除以 100 记为小数 IC

## wq_alpha15

- **分类**：技术/价量相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`71cff9b86cf7f39b` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：最高价秩与成交量秩的 3 日相关系数取横截面秩后再 3 日求和并取负：短窗口量价共振越强的股票越弱。

**定义**：-1 * sum(rank(correlation(rank(HIGH), rank(VOLUME), 3)), 3)

**公式**

```
-1 * SUM(RANK(CORR(RANK(HIGH), RANK(VOLUME), 3)), 3)
```

- 标准化（ASCII）：`-1 * SUM(RANK(CORR(RANK(HIGH), RANK(VOLUME), 3)), 3)`（ok，面板可得：True）

- 字段：high, volume

- 原始式：`-1 * sum(rank(correlation(rank(HIGH), rank(VOLUME), 3)), 3)`
- 出处：catalog_dictionary_1125.csv（factor=WorldQuant Alpha#15）p13 图表7

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| HIGH | 最高价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（日频 OPEN/CLOSE/HIGH/LOW/VOLUME/VWAP，全A 股票池，T=20 交易日（月频）调仓）

**自报指标出处**：catalog_dictionary_1125.csv（factor=WorldQuant Alpha#15）: ic=4.57, icir=0.85, Rank IC 均值 4.57%、IC_IR（非年化）0.85、IC>0 占比 82.77%；T=20 月频、因子未中性化；样本 2010/1/4–2019/4/30

**血缘**：公开因子库《华泰证券《华泰单因子测试之海量技术因子》（华泰多因子11）2019-05-21，林晓明、陈烨、李子钰 / Kakushadze (2016)《101 Formulaic Alphas》arXiv:1601.00991》（华泰证券 / WorldQuant (Kakushadze 2016)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/pdf/1601.00991

**冻结文件**：`factors/wq_alpha15.json` ｜ **记录 sha**：`3fd2442fb051942d`

**待解决**：
- 我方尚未自算：IC/IC_IR 为华泰研报披露值（is_author_claimed=true，2010–2019 全A、T=20 月频、未中性化），口径与本地面板（2020–2026、483,903 行）不同
- 研报口径的 T=20 月频调仓未复刻：我方按日频面板逐日重算，不做 20 日降频
- catalog 的 ic 为百分数口径（如 4.96 表示 4.96%），入库时已除以 100 记为小数 IC

## wq_alpha16

- **分类**：技术/价量相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`2c766d68a67b0c1f` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：最高价秩与成交量秩的 5 日滚动协方差取负：日内高点与放量同步的股票次月偏弱。

**定义**：-1 * rank(covariance(rank(HIGH), rank(VOLUME), 5))

**公式**

```
-1 * RANK(COV(RANK(HIGH), RANK(VOLUME), 5))
```

- 标准化（ASCII）：`-1 * RANK(COV(RANK(HIGH), RANK(VOLUME), 5))`（ok，面板可得：True）

- 字段：high, volume

- 原始式：`-1 * rank(covariance(rank(HIGH), rank(VOLUME), 5))`
- 出处：catalog_dictionary_1125.csv（factor=WorldQuant Alpha#16）p13 图表7

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| HIGH | 最高价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（日频 OPEN/CLOSE/HIGH/LOW/VOLUME/VWAP，全A 股票池，T=20 交易日（月频）调仓）

**自报指标出处**：catalog_dictionary_1125.csv（factor=WorldQuant Alpha#16）: ic=5.73, icir=0.91, Rank IC 均值 5.73%、IC_IR（非年化）0.91、IC>0 占比 82.37%；T=20 月频、因子未中性化；样本 2010/1/4–2019/4/30

**血缘**：公开因子库《华泰证券《华泰单因子测试之海量技术因子》（华泰多因子11）2019-05-21，林晓明、陈烨、李子钰 / Kakushadze (2016)《101 Formulaic Alphas》arXiv:1601.00991》（华泰证券 / WorldQuant (Kakushadze 2016)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/pdf/1601.00991

**冻结文件**：`factors/wq_alpha16.json` ｜ **记录 sha**：`57a683ce94c017e7`

**待解决**：
- 我方尚未自算：IC/IC_IR 为华泰研报披露值（is_author_claimed=true，2010–2019 全A、T=20 月频、未中性化），口径与本地面板（2020–2026、483,903 行）不同
- 研报口径的 T=20 月频调仓未复刻：我方按日频面板逐日重算，不做 20 日降频
- catalog 的 ic 为百分数口径（如 4.96 表示 4.96%），入库时已除以 100 记为小数 IC

## wq_alpha24

- **分类**：技术/趋势与反转 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha101 ｜ **指纹**：`9ce93ffc8d15ef2f` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：100 日均线的 100 日变化率 ≤5% 时取 -(收盘价 − 100 日最低价)，否则取 -(3 日价格变化)：趋势平缓时押注离底部近的股票，趋势明显时押注短期回落。

**定义**：IF(SAFE_DIV(DELTA(MEAN(CLOSE, 100), 100), DELAY(CLOSE, 100)) <= 0.05, -(CLOSE - MIN(CLOSE, 100)), -DELTA(CLOSE, 3))

**公式**

```
IF(SAFE_DIV(DELTA(MEAN(CLOSE, 100), 100), DELAY(CLOSE, 100)) <= 0.05, -(CLOSE - MIN(CLOSE, 100)), -DELTA(CLOSE, 3))
```

- 标准化（ASCII）：`IF(SAFE_DIV(DELTA(MEAN(CLOSE, 100), 100), DELAY(CLOSE, 100)) <= 0.05, -(CLOSE - MIN(CLOSE, 100)), -DELTA(CLOSE, 3))`（ok，面板可得：True）

- 字段：close

- 原始式：`IF(SAFE_DIV(DELTA(MEAN(CLOSE, 100), 100), DELAY(CLOSE, 100)) <= 0.05, -(CLOSE - MIN(CLOSE, 100)), -DELTA(CLOSE, 3))`
- 出处：Alpha101 公式表（alpha24）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| CLOSE | 收盘价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_35_a101（20 日口径，本地独立重算）: rank_ic=0.056422, t=10.2618, net_annual=0.071193, coverage=0.999231

**血缘**：公开因子库《Kakushadze (2016)《101 Formulaic Alphas》/ 本地实现 libraries/alpha101》（Kakushadze (arXiv:1601.00991)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/1601.00991

**冻结文件**：`factors/wq_alpha24.json` ｜ **记录 sha**：`2a16d68e8e1ab6b5`

**待解决**：
- 公式来源为 Alpha101 公开论文，本地实现已与编译器公式逐位核对（秩相关 1.0000）

## wq_alpha3

- **分类**：技术/价量相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`d390c6f119b0a422` ｜ **冻结**：2026-12-28T15:51:44Z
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

**冻结文件**：`factors/wq_alpha3.json` ｜ **记录 sha**：`a99ec8ba94c1ca83`

**待解决**：
- 我方尚未自算：IC/IC_IR 为华泰研报披露值（is_author_claimed=true，2010–2019 全A、T=20 月频、未中性化），口径与本地面板（2020–2026、483,903 行）不同
- 研报口径的 T=20 月频调仓未复刻：我方按日频面板逐日重算，不做 20 日降频
- catalog 的 ic 为百分数口径（如 4.96 表示 4.96%），入库时已除以 100 记为小数 IC

## wq_alpha40

- **分类**：技术/波动与量价相关 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha101 ｜ **指纹**：`363fe3254bdb3dda` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：最高价 10 日波动率的截面排序，乘以最高价与成交量的 10 日相关系数，再取负：振幅大且放量与高点同步的股票未来 20 日偏弱。

**定义**：-1 * RANK(STD(HIGH, 10)) * CORR(HIGH, VOLUME, 10)

**公式**

```
-1 * RANK(STD(HIGH, 10)) * CORR(HIGH, VOLUME, 10)
```

- 标准化（ASCII）：`-1 * RANK(STD(HIGH, 10)) * CORR(HIGH, VOLUME, 10)`（ok，面板可得：True）

- 字段：high, volume

- 原始式：`-1 * RANK(STD(HIGH, 10)) * CORR(HIGH, VOLUME, 10)`
- 出处：Alpha101 公式表（alpha40）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| HIGH | 最高价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_35_a101（20 日口径，本地独立重算）: rank_ic=0.065648, t=11.2656, net_annual=0.046528, coverage=0.997620

**血缘**：公开因子库《Kakushadze (2016)《101 Formulaic Alphas》/ 本地实现 libraries/alpha101》（Kakushadze (arXiv:1601.00991)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/1601.00991

**冻结文件**：`factors/wq_alpha40.json` ｜ **记录 sha**：`ebe84659fa186c73`

**待解决**：
- 公式来源为 Alpha101 公开论文，本地实现已与编译器公式逐位核对（秩相关 1.0000）

## wq_alpha44

- **分类**：技术/价量相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：catalog_definition ｜ **指纹**：`797c22584721d91f` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：最高价与成交量秩的 5 日滚动相关系数取负：量价同向（价升量增）的股票被看低。

**定义**：-1 * correlation(HIGH, rank(VOLUME), 5)

**公式**

```
-1 * CORR(HIGH, RANK(VOLUME), 5)
```

- 标准化（ASCII）：`-1 * CORR(HIGH, RANK(VOLUME), 5)`（ok，面板可得：True）

- 字段：high, volume

- 原始式：`-1 * correlation(HIGH, rank(VOLUME), 5)`
- 出处：catalog_dictionary_1125.csv（factor=WorldQuant Alpha#44）p13 图表7

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| HIGH | 最高价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（日频 OPEN/CLOSE/HIGH/LOW/VOLUME/VWAP，全A 股票池，T=20 交易日（月频）调仓）

**自报指标出处**：catalog_dictionary_1125.csv（factor=WorldQuant Alpha#44）: ic=5.96, icir=0.89, Rank IC 均值 5.96%、IC_IR（非年化）0.89、IC>0 占比 83.04%；T=20 月频、因子未中性化；样本 2010/1/4–2019/4/30

**血缘**：公开因子库《华泰证券《华泰单因子测试之海量技术因子》（华泰多因子11）2019-05-21，林晓明、陈烨、李子钰 / Kakushadze (2016)《101 Formulaic Alphas》arXiv:1601.00991》（华泰证券 / WorldQuant (Kakushadze 2016)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/pdf/1601.00991

**冻结文件**：`factors/wq_alpha44.json` ｜ **记录 sha**：`74065fe40d6232ce`

**待解决**：
- 我方尚未自算：IC/IC_IR 为华泰研报披露值（is_author_claimed=true，2010–2019 全A、T=20 月频、未中性化），口径与本地面板（2020–2026、483,903 行）不同
- 研报口径的 T=20 月频调仓未复刻：我方按日频面板逐日重算，不做 20 日降频
- catalog 的 ic 为百分数口径（如 4.96 表示 4.96%），入库时已除以 100 记为小数 IC

## wq_alpha50

- **分类**：技术/量价相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha101 ｜ **指纹**：`de7a8ea278d73d77` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：needs_human_review ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：成交量截面秩与均价（成交额/成交量）截面秩的 5 日相关系数排序，取 5 日最大值取负：放量与均价走高的同步性越强，未来越弱。

**定义**：-1 * MAX(RANK(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5)), 5)

**公式**

```
-1 * MAX(RANK(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5)), 5)
```

- 标准化（ASCII）：`-1 * MAX(RANK(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5)), 5)`（ok，面板可得：True）

- 字段：volume

- 原始式：`-1 * MAX(RANK(CORR(RANK(VOLUME), RANK(TOTAL_TURNOVER / VOLUME), 5)), 5)`
- 出处：Alpha101 公式表（alpha50）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| VOLUME | 成交量 | - |
| TOTAL_TURNOVER | 成交额 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_35_a101（20 日口径，本地独立重算）: rank_ic=0.030188, t=9.2569, net_annual=0.032332, coverage=0.944762

**血缘**：公开因子库《Kakushadze (2016)《101 Formulaic Alphas》/ 本地实现 libraries/alpha101》（Kakushadze (arXiv:1601.00991)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/1601.00991

**冻结文件**：`factors/wq_alpha50.json` ｜ **记录 sha**：`e0095ba2e3a43de4`

**待解决**：
- 公式来源为 Alpha101 公开论文，本地实现已与编译器公式逐位核对（秩相关 1.0000）

## wq_alpha6

- **分类**：技术/量价相关性 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：alpha101 ｜ **指纹**：`efd9abbc84fae620` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：开盘价与成交量的 10 日相关系数取负：开盘价随放量同步抬升的股票，未来 20 日偏弱。

**定义**：-1 * CORR(OPEN, VOLUME, 10)

**公式**

```
-1 * CORR(OPEN, VOLUME, 10)
```

- 标准化（ASCII）：`-1 * CORR(OPEN, VOLUME, 10)`（ok，面板可得：True）

- 字段：open, volume

- 原始式：`-1 * CORR(OPEN, VOLUME, 10)`
- 出处：Alpha101 公式表（alpha6）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| OPEN | 开盘价 | - |
| VOLUME | 成交量 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_35_a101（20 日口径，本地独立重算）: rank_ic=0.029582, t=5.9514, net_annual=0.082544, coverage=0.997620

**血缘**：公开因子库《Kakushadze (2016)《101 Formulaic Alphas》/ 本地实现 libraries/alpha101》（Kakushadze (arXiv:1601.00991)，metadata） ← `add_dict_factors.py` ｜ https://arxiv.org/abs/1601.00991

**冻结文件**：`factors/wq_alpha6.json` ｜ **记录 sha**：`a8e307877bc4f341`

**待解决**：
- 公式来源为 Alpha101 公开论文，本地实现已与编译器公式逐位核对（秩相关 1.0000）

