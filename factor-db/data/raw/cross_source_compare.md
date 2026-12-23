# 跨源对照：我方因子字典 vs 公司来源 vs 实习生前端

快照：2026-12-22 抓取，原始文件见 `data/raw/external/`。

## 一、三方规模与字段格式

| | 我方 factor_dict | factor-catalog | getFactorFromPaper |
|---|---|---|---|
| 条数 | 134 | 1125（精选 48）| 60 |
| 名字语言 | 全英文 snake_case（0 条含中文）| 976/1125 是中文名 | 全中文名 |
| 命名风格 | `lottery_max` / `audit_low_turnover` | `MAXRET_20` / `TURNOVER_20` | `最大日收益（21 日）` |
| 主键 | `factor_name` + `_fingerprint` | `factor`（tier/rank_in_tier）| `factor_id`（LIT_ 前缀）|
| 公式字段 | `calc_expr`（中文口径）+ `std_formula`（可编译）| `formula`（中文描述式）| `formula_expr`（表达式）+ `formula_latex` |
| 实证字段 | `reported_metrics`（含作者自报）| `ic` / `icir`（96/60 条有值）| 无 |
| 分级 | `dict_tier` + `screening_status` + `review_priority` | `tier` A20/B40/C1065 | `trust_tier` 全 C |
| 类别体系 | 7 类（我方：估值/盈利质量/成长/动量反转/低波动/流动性/特色）| 以「技术/…」细分 12+ 类为主 | 5 类（技术/风险/基本面/基础/情绪）|

**精确字符串归一命中**：我方↔catalog 仅 **10** 条，我方↔getFactorFromPaper **0** 条 —— 所以跨源对照必须做概念级映射（下表），字符串匹配会得出「没重叠」的假结论。

## 二、同因子对照（概念级，已核对公式）

| 我方因子 | catalog 因子 | catalog 公式 | getFactorFromPaper | 口径差异 |
|---|---|---|---|---|
| lottery_max | MAXRET_20 | 过去20个交易日最大日收益。 | 最大日收益（21 日） | catalog MAXRET_20 是 20 日（负 IC），我方 20 日；一致 |
| momentum_12_1 | MOM_12_1 | 复权总收益率：从t−252至t−21交易日累计收益；跳过最近约1个月。 | — | catalog 用「累计收益」文字式，我方是 close 比值式；等价但表达不同 |
| reversal_1m | REV_1M | −(t−21至t期间复权累计收益率)。 | — | 同上：他写累计收益取负，我方 −(close/close_{t-21}−1) |
| standardized_earnings_surprise | SUE | (实际单季盈利 − 公告前最近一致预期盈利) / 过去若干期盈利预测误差标准差。 | 标准化未预期盈余（SUE） | catalog/gfp 用一致预期口径；我方用 EPS_t−EPS_{t-4} 差分（无分析师数据） |
| audit_small_size | SIZE_FLOAT | ln(流通股数 × 收盘价)；总市值口径另存为 SIZE_TOTAL。 | — | catalog SIZE_FLOAT 是 +ln(流通市值) 正向暴露；我方 audit_small_size 取负（-log） |
| audit_low_turnover | TURNOVER_20 | 过去20个交易日每日换手率均值。 | 126日平均换手率 | catalog TURNOVER_20 是 20 日均值；我方只用当日 turnover_t 取负 |
| audit_low_volatility | VOL_20 | 过去20个交易日日收益标准差 × sqrt(252)。 | 收益波动率（21 日） | catalog VOL_20 年化 ×sqrt(252)；我方 −std(ret_63) 用 63 日窗口 |
| market_beta | BETA_252 | 滚动OLS：个股日收益对点时基准指数日收益回归斜率。 | — | catalog BETA_252 用滚动 OLS 对基准；我方 market_beta 同思路（需指数，面板暂无） |
| mo_pb | BP | 最近已披露归母股东权益 / 截面日总市值。 | — | catalog BP 是 归母权益/总市值；我方 P/B 的倒数（1/PB） |
| earnings_yield | EP_TTM | 归母净利润 TTM / 截面日总市值；等价于 PE(TTM) 倒数，亏损股设缺失。 | — | catalog EP_TTM = 归母净利TTM/总市值；我方 1/PE_TTM（等价，亏损股处理不同） |
| roe | ROE_TTM | 归母净利润 TTM / 平均归母净资产（期初与期末平均）。 | — | catalog ROE_TTM 用平均归母净资产；我方 ROE TTM 口径需核对分母 |
| roa | ROA_TTM | 归母净利润 TTM / 平均总资产。 | — | catalog ROA_TTM 用平均总资产；我方同 |
| debt_to_asset | LEV | 总负债 / 总资产。 | — | 一致（总负债/总资产） |
| cfo_to_net_income | CFO_NI | 经营活动现金流净额 TTM / 归母净利润 TTM；分母接近0时置缺失。 | — | 一致（经营现金流TTM/归母净利TTM；分母近 0 置缺失） |
| dividend_yield | DIVYIELD | 最近12个月实际派发现金红利 / 截面日总市值。 | — | catalog DIVYIELD 用近 12 月实际派现；我方同口径 |
| asset_turnover | GPOA | (营业收入 TTM − 营业成本 TTM) / 平均总资产。 | — | catalog GPOA 是毛利/平均总资产；我方 asset_turnover 是营收/平均总资产 —— 不同 |
| percent_accruals | ACCRUALS | (归母净利润 TTM − 经营现金流 TTM) / 平均总资产。 | — | 我方 (NI−CFO)/|NI|；catalog ACCRUALS 是 /平均总资产 —— 分母不同 |
| sales_growth | REV_YOY | 本期单季营业收入 / 上年同季单季营业收入 − 1；单季数由累计数差分得到。 | — | catalog REV_YOY 单季同比（累计数差分）；我方 TTM 同比 |
| earnings_growth | NP_YOY | 本期单季归母净利润 / 上年同季单季归母净利润 − 1；分母近0时改用差额/标准化差额。 | — | catalog NP_YOY 单季同比；我方 TTM 同比 |

## 三、口径/格式差异（做跨源合并前必须统一）

1. **命名**：我方英文 snake_case，catalog 中文名/大写ID混用，getFactorFromPaper 全中文 —— 合并要先建 `alias` 映射。
2. **方向**：catalog 的 `ic` 带符号（如 MAXRET_20 ic=-0.0567），我方 `direction` 是字段（positive/negative），两边符号约定不同 —— 合并时不能直接比 ic。
3. **窗口**：catalog 多为 N 日窗口（VOL_20/TURNOVER_20），我方常用月频（mo_* 月度均值）—— 同一因子窗口差 5~20 倍。
4. **实证口径**：catalog 96/1125 有 ic、60/1125 有 icir（来自自有复现 A 级 20 条）；getFactorFromPaper 无实证字段；我方有 `reported_metrics`（作者自报）+ 本地八门实测。
5. **分级**：catalog A/B/C = 20/40/1065（A 级才是自有复现通过），我方 `screening_status` 只有 2 条 qualified_candidate。

## 四、可补缺口（外部有、我方没有）

| 因子 | 名称 | 我方类别 | 公式（按面板字段）| 需要字段 | 判定 |
|---|---|---|---|---|---|
| AMIHUD_20 | 20日Amihud非流动性 | 流动性因子 | mean20(|daily_return| / total_turnover) | daily_return, total_turnover | 面板有日收益与成交额，可直接算 |
| TURNOVER_20 | 20日平均换手率 | 流动性因子 | mean20(turnover_rate) | turnover_rate | 面板有换手率；我方 audit_low_turnover 只用了当日值（-turnover_t） |
| TURNOVER_CHANGE | 短长周期换手率偏离 | 流动性因子 | mean20(turnover_rate)/mean252(turnover_rate) - 1 | turnover_rate | 同上，纯窗口运算 |
| TURNOVER_VOL_60 | 60日换手率变异系数 | 流动性因子 | std60(turnover_rate)/mean60(turnover_rate) | turnover_rate | 同上 |
| NRET_20 | 隔夜收益动量（20日） | 动量与反转因子 | mean20(open/prev_close - 1) | open, prev_close | 依赖 2026-12-22 新补的 open/prev_close 两列 |
| INTRADAY_REV_20 | 日内收益反转（20日） | 动量与反转因子 | -mean20(close/open - 1) | open, close | 依赖新补的 open 列 |
| AMPLITUDE_20 | 高低价振幅（20日） | 低波动因子 | mean20((high - low)/prev_close) | high, low, prev_close | 2026-12-23 补 high/low 后已可算 |
| SHADOW_RATIO_20 | 收盘价日内区间位置（20日） | 技术/收盘位置 | mean20((close - low)/(high - low)) | high, low, close | 2026-12-23 补 high/low 后已可算 |
| PLUS_20 | 影线差PLUS（今收基准，20日） | 技术/K线微结构 | mean20((2*close - high - low)/prev_close) | high, low, close, prev_close | 2026-12-23 补 high/low 后已可算 |
| KPLUS_20 | K线复合因子KPLUS（20日） | 技术/K线微结构 | mean20((2*close - high - low)/prev_close - (open/prev_close - 1)) | high, low, open, close, prev_close | KPLUS=PLUS-NRet；2026-12-23 补 high/low 后已可算 |
| IVOL_60_MKT | 市场模型特质波动率（60日） | 低波动因子 | std60(OLS残差: daily_return ~ index_return)*sqrt(252) | daily_return, index_return | 2026-12-23 补 index_return（沪深300，add_panel_index_cols.py）后已可算 |

**字段阻塞（面板没有、暂不可补）**：high / low（4 条量价微结构）、指数收益（2 条），以及全部财务科目类（BP/EP/ROE/... 只能靠面板已有的 pb/pe_ttm/ps_ttm/pcf_ttm 近似）。

## 五、下一步建议

1. 先补 **6 条纯量价可算缺口**（AMIHUD_20 / TURNOVER_20 / TURNOVER_CHANGE / TURNOVER_VOL_60 / NRET_20 / INTRADAY_REV_20）—— 只需要面板现有 22 列，且都是「非风格」的流动性/反转族，正对当前 7 条全卡 residual_ic 的问题。
2. 跨源合并前先定 **方向符号 + 窗口 + 名字 alias** 三条统一规则，否则 ic 不可比。
3. high/low 一旦补上，可再补 AMPLITUDE_20 / PLUS_20 / KPLUS_20 / SHADOW_RATIO_20 四条（catalog 精选里有 ICIR 实测）。

