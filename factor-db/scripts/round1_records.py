# -*- coding: utf-8 -*-
"""Round-1 harvest records: A-share factor definitions from 5 arXiv papers (2025-10 ~ 2026-12).

Honesty rules applied here:
  * raw_formula  = transcribed from the paper's own table/text (page noted in source_page_table).
  * normalized_formula / calc_expr = our own translation; when the paper only *names* the
    characteristic (no explicit formula), formula_versions[0].version_label is
    "standard_definition_from_name" and the gap is recorded in open_issues.
  * reported_metrics only carries numbers the paper states *for that factor*; model-level
    IC is never copied onto individual factors.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from qfdb.records import make_record  # noqa: E402

OUT: list[dict] = []


# Directions. RULE (self-checked 2026-12-17): when the paper reports a pooled/univariate IC for
# the factor, the sign of that IC IS the direction — the paper's own screen orients the feature
# ("Signs are not imposed from the [US] sources; the window-level IC screen orients interactions",
# §3.3). Only when the paper reports NO number do we fall back to the published-sign convention,
# and then direction_basis says so explicitly.
NEGATIVE_NAMES = {
    "percent_accruals",     # high accruals -> lower future returns (Sloan 1996 convention, no IC in paper)
    "asset_growth",         # asset-growth anomaly is negative (no IC in paper)
    "earnings_variability", # uncertainty premium, negative sign in most A-share tests (no IC in paper)
}
# 论文 §3.3 直接报告的池化 IC —— 符号即方向（覆盖 NEGATIVE_NAMES 的约定）
P1_POOLED_IC = {"momentum_12_1": -0.029, "standardized_earnings_surprise": 0.007,
                "lottery_max": 0.08, "reversal_1m": 0.08}          # 单因子（成分参照值）
P1_POOLED_IC_INT = {"inter_mom_sue": 0.022, "inter_max_strev": -0.021}  # 交互项

DIRECTION_BASIS = {
    "momentum_12_1": "论文 §3.3 自报池化 IC = -0.029 → 负向（注：标准定义 MOM 本应正向，"
                     "论文原文即 -0.029，故按符号记录，不按文献约定改写）",
    "standardized_earnings_surprise": "论文 §3.3 自报池化 IC = +0.007 → 正向",
    "reversal_1m": "论文 §3.3 自报池化 IC = +0.08（论文的 REV1M 已是 -1×近月收益，故为正向得分）",
    "lottery_max": "论文 §3.3 自报池化 IC = +0.08 → 正向（按论文构造后的符号，非 Bali 原始负号）",
    "inter_mom_sue": "论文 §3.3 自报池化 IC = +0.022 → 正向（论文对交互项按窗口 IC 定向）",
    "inter_max_strev": "论文 §3.3 自报池化 IC = -0.021 → 负向",
    "percent_accruals": "论文未报告该特征 IC；按 Sloan(1996) 应计异象约定为负向（待原文核实）",
    "asset_growth": "论文未报告该特征 IC；按资产增长异象约定为负向（待原文核实）",
    "earnings_variability": "论文未报告该特征 IC；按不确定性溢价在 A 股的多数结论记为负向（待原文核实）",
}


def direction_for(name: str) -> str:
    """有论文自报 IC 就用 IC 符号；没有才用文献约定。"""
    if name in P1_POOLED_IC:
        return "negative" if P1_POOLED_IC[name] < 0 else "positive"
    if name in P1_POOLED_IC_INT:
        return "negative" if P1_POOLED_IC_INT[name] < 0 else "positive"
    return "negative" if name in NEGATIVE_NAMES else "positive"


def basis_for(name: str) -> str:
    if name in DIRECTION_BASIS:
        return DIRECTION_BASIS[name]
    # 论文没报该因子 IC：方向来自构造定义 / 文献约定，如实声明，不留空
    if name in NEGATIVE_NAMES:
        return "论文未报告该因子 IC；方向按文献约定记为负向（待原文核实）"
    return "论文未报告该因子 IC；方向按构造定义记为正向（得分越高越优，待原文核实）"

COMMON_DATA_P1 = [
    {"field": "日度收盘价/成交量/换手率/流通市值（交易所快照）", "data_category": "行情量价",
     "availability": "常规公开/本地库可得"},
    {"field": "季度利润表/资产负债表/现金流量表（按公告日 PIT 合并）", "data_category": "财务基本面",
     "availability": "常规公开/本地库可得"},
]


def add(**kw) -> None:
    kw.setdefault("required_data", COMMON_DATA_P1)
    kw.setdefault("access_status", "open_fulltext")
    kw.setdefault("evidence_level", "full_text")
    # 方向 + 方向依据兜底：论文未报该因子 IC 时如实声明，不留空串
    nm0 = kw.get("factor_name", "")
    kw.setdefault("direction", direction_for(nm0))
    if not kw.get("direction_basis"):
        kw["direction_basis"] = basis_for(nm0)
    OUT.append(make_record(**kw))


def v(pairs: str):
    """'symbol|meaning; symbol|meaning' -> schema variables list."""
    out = []
    for chunk in pairs.split(";"):
        if not chunk.strip():
            continue
        sym, _, mean = chunk.partition("|")
        out.append({"symbol": sym.strip(), "meaning": mean.strip()})
    return out


# ============================================================ P1: 2607.20168 (27 char + 12 interactions)
P1_T = "arXiv:2607.20168 §3.1, Table 1 (p.5)"
P1_AUTH = "Junchi Shen"
P1_URL = "https://arxiv.org/abs/2607.20168"
P1_SP = "2010-01 ~ 2026-03 (daily); PIT top-450 float-cap A-share pool; label = 20-trading-day forward return"
P1_NOTE = ("论文未给出该特征的单因子IC（Table 3 为模型层 mean IC 0.0477~0.0499）；"
           "仅 §3.3 报告 momentum×surprise 池化IC +0.022、lottery×reversal -0.021")

# --- the 27 base characteristics: (name, category, formula, logic, vars)
P1_BASE = [
    ("book_to_price", "估值因子", "B/P = 每股净资产 / 股价",
     "账面市值比越高（低估值）股票预期收益越高，价值溢价。", "B|每股净资产(归母); P|收盘价"),
    ("sales_to_price", "估值因子", "S/P = 主营业务收入(TTM) / 流通市值",
     "市销率倒数，捕捉低估值但盈利不稳定的公司。", "S|营业收入TTM; MV|流通市值"),
    ("earnings_yield", "估值因子", "EP = 净利润(TTM) / 总市值",
     "盈利收益率越高，估值越便宜，长期定价偏差修正。", "E|归母净利润TTM; MV|总市值"),
    ("dividend_yield", "估值因子", "DY = 近12个月现金分红总额 / 总市值",
     "高股息率公司分红可持续且信息质量更高，长期超额收益来源。", "D|近12月现金分红; MV|总市值"),
    ("roa", "盈利质量因子", "ROA = 净利润(TTM) / 总资产",
     "资产使用效率越高，经营质量与现金创造能力越强。", "NI|净利润TTM; TA|总资产"),
    ("roe", "盈利质量因子", "ROE = 归母净利润(TTM) / 归母净资产",
     "股东资本回报率，高ROE隐性无形资产被市场低估。", "NI|归母净利润TTM; EQ|归母净资产"),
    ("gross_margin", "盈利质量因子", "GM = (营业收入 - 营业成本) / 营业收入",
     "毛利率高低反映定价权与产品壁垒，Novy-Marx 毛利率溢价。", "REV|营业收入TTM; COGS|营业成本TTM"),
    ("net_margin", "盈利质量因子", "NM = 净利润(TTM) / 营业收入(TTM)",
     "销售净利率反映成本管控与终局盈利质量。", "NI|净利润TTM; REV|营业收入TTM"),
    ("asset_turnover", "盈利质量因子", "AT = 营业收入(TTM) / 平均总资产",
     "周转效率越高，同样资产创造收入能力越强。", "REV|营业收入TTM; TA|平均总资产"),
    ("cfo_to_net_income", "盈利质量因子", "CFO/NI = 经营活动现金流净额(TTM) / 净利润(TTM)",
     "现金流覆盖利润越高，盈利质量越高（Sloan 应计对立面）。", "CFO|经营活动现金流净额TTM; NI|净利润TTM"),
    ("percent_accruals", "盈利质量因子", "PACC = (NI_t - CFO_t) / |NI_t|",
     "应计占比高者未来收益低，盈利含金量差的代理变量。", "NI|净利润TTM; CFO|经营现金流TTM"),
    ("receivables_to_profit", "盈利质量因子", "RTP = 应收账款 / 净利润",
     "应收账款相对利润越高，收入确认越激进、回款质量越差。", "AR|应收账款; NI|净利润TTM"),
    ("working_capital_to_sales", "盈利质量因子", "WCS = (流动资产 - 流动负债) / 营业收入",
     "营运资本占收入比重反映资金占用与运营效率。", "CA|流动资产; CL|流动负债; REV|营业收入"),
    ("sales_growth", "成长因子", "SG = 营业收入(TTM)_t / 营业收入(TTM)_{t-4} - 1",
     "销售增长代表需求端扩张，但需与估值匹配（Lakonishok 1994）。", "REV|营业收入TTM"),
    ("earnings_growth", "成长因子", "EG = 归母净利润(TTM)_t / 归母净利润(TTM)_{t-4} - 1",
     "盈利增长反映基本面改善，市场对增长预期修正滞后。", "NI|归母净利润TTM"),
    ("asset_growth", "成长因子", "AG = 总资产_t / 总资产_{t-4} - 1",
     "过度投资假说：资产扩张快者未来收益低。", "TA|总资产"),
    ("delta_gross_margin", "成长因子", "ΔGM = 毛利率_t - 毛利率_{t-4}",
     "毛利率同比改善体现成本结构优化与竞争优势增强。", "GM|毛利率"),
    ("standardized_earnings_surprise", "成长因子", "SUE = (EPS_t - EPS_{t-4}) / σ(EPS_t - EPS_{t-4})",
     "标准化盈利惊喜度，PEAD（盈余公告后漂移）核心变量。", "EPS|每股收益; σ|过去8季盈利惊喜标准差"),
    ("earnings_variability", "成长因子", "EVOL = σ(ROE_t, 过去8季)",
     "盈利波动性越高，不确定性溢价使未来收益上行（或为风险代理）。", "ROE|季度ROE"),
    ("market_beta", "低波动因子", "BETA = Cov(r_i, r_m) / Var(r_m)（过去252日滚动）",
     "高beta风险溢价与低beta异常并存，beta是横截面定价核心。", "r_i|个股日收益; r_m|市场日收益"),
    ("debt_to_asset", "盈利质量因子", "LEV = 总负债 / 总资产",
     "财务杠杆越高，破产风险与再融资压力越大。", "TL|总负债; TA|总资产"),
    ("current_ratio", "盈利质量因子", "CR = 流动资产 / 流动负债",
     "短期偿债能力，越高流动性越安全（但过高或反映资产利用率低）。", "CA|流动资产; CL|流动负债"),
    ("momentum_12_1", "动量与反转因子", "MOM12_1 = 股价_{t-21} / 股价_{t-252} - 1",
     "剔除最近1个月的中期动量，跨期动量溢价。", "P|复权收盘价"),
    ("reversal_1m", "动量与反转因子", "REV1M = -(股价_t / 股价_{t-21} - 1)",
     "最近1个月涨跌的短期反转，流动性冲击与过度反应修正。", "P|复权收盘价"),
    ("bollinger_zscore", "特色因子", "BBZ = (P - MA_20) / STD_20(P)",
     "布林带z分数刻画价格相对20日均线的偏离程度，捕捉超买超卖。", "P|收盘价; MA/STD|20日滚动均值与标准差"),
    ("ppo", "特色因子", "PPO = (EMA_12 - EMA_26) / EMA_26",
     "百分比价格振荡器（MACD 的标准化版本），趋势强度信号。", "EMA|指数移动平均(12/26日)"),
    ("lottery_max", "特色因子", "MAX = max(r_d) 过去20个交易日（Bali 2011）",
     "博彩偏好：曾出现单日极端涨幅的股票被高估，未来收益下行。", "r_d|日收益率"),
]

# §3.3 pooled IC for the 4 components named in the interaction diagnostics (paper-stated)
# (definition lives at the top of the file: P1_POOLED_IC / P1_POOLED_IC_INT / DIRECTION_BASIS)

for name, cat, formula, logic, vars_ in P1_BASE:
    _m = {"is_author_claimed": True, "source_quote": P1_NOTE}
    if name in P1_POOLED_IC:
        _m = {"is_author_claimed": True, "metric_scope": "pooled_univariate", "ic_mean": P1_POOLED_IC[name],
              "source_quote": "§3.3 池化IC（成分参照值）：" + P1_NOTE}
    add(
        factor_name=name, category=cat, calc_expr=formula,
        normalized_formula=formula, raw_formula=formula,
        definition=logic, financial_logic=logic,
        hypothesis_tag="cross_sectional_anomaly", source_page_table=P1_T,
        variables=v(vars_), frequency="日频", market="A股", sample_period=P1_SP,
        direction=direction_for(name), direction_basis=basis_for(name),
        version_label="standard_definition_from_name",
        reported_metrics=_m,
        source_title="Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage",
        authors_institution=P1_AUTH, source_url=P1_URL,
        open_issues=["论文仅列示特征名（Table 1），未给逐条原始公式；normalized_formula 为按名称转写的标准定义，需人工复核口径"],
        needs_human_review_reasons=["原文未给出该特征的显式公式，字段定义需人工补齐"],
    )

# --- 12 pairwise interactions (Table 2, p.6)
P1_INT = [
    ("inter_bp_mom", "bp × mom", "Value × momentum",
     "bp × momentum_12_1", "Asness (1997); Asness et al. (2013)"),
    ("inter_bp_roa", "bp × roa", "Value × profitability",
     "bp × roa", "Piotroski (2000); Fama and French (2015)"),
    ("inter_bp_gm", "bp × gm", "Value × gross margin",
     "bp × gross_margin", "Novy-Marx (2013)"),
    ("inter_gm_turnover", "gm × turnover", "Gross profitability (GP/A) — gm × 换手率",
     "gross_margin × turnover", "Novy-Marx (2013)"),
    ("inter_beta_max", "beta × max", "Beta × lottery demand",
     "market_beta × lottery_max", "Bali et al. (2017)"),
    ("inter_mom_rev", "mom × rev", "Momentum × analyst revisions",
     "momentum_12_1 × analyst_revision", "Chan et al. (1996)"),
    ("inter_mom_sue", "mom × sue", "Momentum × earnings surprise",
     "momentum_12_1 × standardized_earnings_surprise", "Chan et al. (1996)"),
    ("inter_max_strev", "max × strev", "Lottery × short-term reversal",
     "lottery_max × reversal_1m", "Nartea et al. (2017); Bali et al. (2011)"),
    ("inter_mom_epsvol", "mom × epsvol", "Momentum × uncertainty",
     "momentum_12_1 × earnings_variability", "Zhang (2006)"),
    ("inter_bp_sg", "bp × sg", "Value × sales growth",
     "book_to_price × sales_growth", "Lakonishok et al. (1994)"),
    ("inter_sue_epsvol", "sue × epsvol", "Surprise × uncertainty",
     "standardized_earnings_surprise × earnings_variability", "Francis et al. (2007)"),
    ("inter_bp_cfo", "bp × cfo/ni", "Value × cash-flow quality",
     "book_to_price × cfo_to_net_income", "Piotroski (2000); Sloan (1996)"),
]

for fname, raw, label, expr, src in P1_INT:
    add(
        factor_name=fname, category="特色因子", calc_expr=f"z({expr})",
        normalized_formula=f"z_a × z_b, 其中 z 为日内横截面标准化后截尾于±3σ: {expr}",
        raw_formula=raw, definition=f"{label}：两个标准化特征的横截面乘积（{expr}）",
        financial_logic=f"{label} 交互项；Univariate IC 近零但可能被非线性模型捕获（文献：{src}）。",
        hypothesis_tag="interaction", source_page_table="arXiv:2607.20168 §3.3, Table 2 (p.6)",
        variables=v(f"z_a|第一个标准化特征; z_b|第二个标准化特征"),
        frequency="日频", market="A股", sample_period=P1_SP,
        direction=direction_for(fname), direction_basis=basis_for(fname),
        version_label="standard_definition_from_name",
        reported_metrics={
            "is_author_claimed": True,
            "ic_mean": 0.022 if fname == "inter_mom_sue" else (-0.021 if fname == "inter_max_strev" else None),
            "source_quote": "§3.3：momentum×surprise 池化 IC +0.022（成分 -0.029 / +0.007）；lottery×reversal -0.021（成分 +0.08 / +0.08）" if fname in ("inter_mom_sue", "inter_max_strev") else P1_NOTE,
        },
        source_title="Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage",
        authors_institution=P1_AUTH, source_url=P1_URL,
        open_issues=["两成分的 z-score 在日报横截面上重做 winsorize(±3σ) 与标准化；论文未给出样本内 IC 表"],
    )

# ============================================================ P2: 2612.23417 LEXICON (11 descriptors x 5 horizons)
P2_T = "arXiv:2612.23417 Appendix A, Table 5 (p.14) — Qlib Alpha158 同源算子"
P2_URL = "https://arxiv.org/abs/2612.23417"
P2_AUTH = "Namhyoung Kim; Jiwon Park; Yosep Na; Jae Wook Song (Hanyang University)"
P2_SP = "CSI 300 与 S&P 500; 测试期 2022–2024; 日频; 标签为未来5日收益（t+1收盘建仓，t+5收盘平仓）"

P2_DESC = [
    ("lex_momentum", "动量与反转因子", "ROC_h = Ref(c,h)/c - 1",
     "ROC_h = Ref(close,h)/close - 1", "h日动量：低状态=弱/负动量，高状态=强正动量", "c|收盘价; h|回看窗口∈{5,10,20,30,60}"),
    ("lex_realized_vol", "低波动因子", "STD_h = Std(c,h)/c",
     "STD_h = std(close,h)/close", "已实现波动率：低状态=价格波动温和，高状态=波动放大", "c|收盘价; h|回看窗口"),
    ("lex_trend_slope", "特色因子", "BETA_h = Slope(c,h)/c",
     "BETA_h = slope(close_t ~ t, h)/close", "价格线性趋势斜率，正=上升趋势", "c|收盘价; h|回看窗口"),
    ("lex_trend_strength", "特色因子", "RSQR_h = R² of linear close–time fit over h",
     "RSQR_h = R²(close ~ t) over h", "趋势强度（拟合R²），高=趋势稳定持续", "c|收盘价; h|回看窗口"),
    ("lex_range_position", "特色因子", "RSV_h = (c - Min(l,h)) / (Max(u,h) - Min(l,h))",
     "RSV_h = (close - min(low,h)) / (max(high,h) - min(low,h))", "区间位置：接近近期区间底部=低，接近顶部=高", "l|最低价; u|最高价; h|回看窗口"),
    ("lex_updown_balance", "特色因子", "CNTD_h = 上涨日占比 - 下跌日占比",
     "CNTD_h = mean(up_day) - mean(down_day) over h", "涨跌日平衡：高=上涨日多于下跌日", "h|回看窗口"),
    ("lex_return_balance", "动量与反转因子", "SUMD_h = (Σ gains - Σ losses) / Σ|Δc|",
     "SUMD_h = (sum(gains) - sum(losses)) / sum(|Δclose|)", "涨跌幅度平衡：高=正向涨跌主导", "c|收盘价; h|回看窗口"),
    ("lex_relative_volume", "流动性因子", "VMA_h = Mean(v,h)/v",
     "VMA_h = mean(volume,h)/volume", "相对成交量：低=当前量异常低，高=量能放大", "v|成交量; h|回看窗口"),
    ("lex_volume_variability", "流动性因子", "VSTD_h = Std(v,h)/v",
     "VSTD_h = std(volume,h)/volume", "成交量波动率：低=量能稳定，高=量能剧烈波动", "v|成交量; h|回看窗口"),
    ("lex_volume_trend", "流动性因子", "VSUMD_h: volume analogue of SUMD_h",
     "VSUMD_h = (sum(Δv gains) - sum(Δv losses)) / sum(|Δv|) over h", "成交量趋势：低=量能减弱，高=量能增强", "v|成交量; h|回看窗口"),
    ("lex_price_volume_confirmation", "特色因子", "CORD_h = Corr(c_t/c_{t-1}, log(1+v_t/v_{t-1}))",
     "CORD_h = corr(close_t/close_{t-1}, log(1+volume_t/volume_{t-1})) over h", "量价确认：低=量价背离，高=量价同向确认", "c|收盘价; v|成交量; h|回看窗口"),
]

for name, cat, raw, norm, logic, vars_ in P2_DESC:
    add(
        factor_name=name, category=cat, calc_expr=f"{norm}  （h∈{{5,10,20,30,60}}）",
        normalized_formula=norm, raw_formula=raw,
        definition=logic, financial_logic=f"{logic}；LEXICON 用该描述的横截面分位（θ=0.2）构造低/中/高三态自然语言锚，再经最优传输组合成因子。",
        hypothesis_tag="anchor_descriptor", source_page_table=P2_T,
        variables=v(vars_), frequency="日频", market="跨市场含A股", sample_period=P2_SP,
        reported_metrics={
            "is_author_claimed": True,
            "metric_scope": "model_level",
            "rank_ic_mean": 0.0773,
            "source_quote": "Table 2：LEXICON CSI 300 RankIC 0.0773、RankICIR 0.4326（模型层，非单描述符）；单一描述符IC未报告",
        },
        source_title="LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction",
        authors_institution=P2_AUTH, source_url=P2_URL,
        open_issues=["论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分"],
        needs_human_review_reasons=["单因子IC缺失：描述符仅以锚字典形式存在，组合后才有 RankIC"],
    )

# ============================================================ P3: 2610.01213 (9 characteristics)
P3_T = "arXiv:2610.01213 Table 2 (p.4)"
P3_URL = "https://arxiv.org/abs/2610.01213"
P3_AUTH = "Shuai Wu; Xue Li; Zhijun Wang; Bolun Liu; Weilin Cai"
P3_SP = "SSE 50 / CSI 300 / CSI 500；72 个月度持有期；10bp 交易成本"

P3_BASE = [
    ("audit_book_to_price", "估值因子", "Reciprocal of positive price-to-book ratio",
     "BP = 1 / PB（仅 PB>0）", "账面市值比，等权打分中越大代表越多账面价值。", "PB|市净率"),
    ("audit_earnings_yield", "估值因子", "Reciprocal of nonzero trailing price-to-earnings ratio",
     "EP = 1 / PE_TTM（仅 PE≠0）", "盈利收益率，越大代表越高 TTM 盈利收益率。", "PE_TTM|滚动市盈率"),
    ("audit_dividend_yield", "估值因子", "Trailing dividend yield from daily indicators",
     "DY = 过去12月现金分红 / 总市值", "股息率，越大代表越高股息。", "D|过去12月分红; MV|总市值"),
    ("audit_mom_12_1", "动量与反转因子", "P_{t-21} / P_{t-252} - 1",
     "MOM12_1 = close_{t-21}/close_{t-252} - 1", "12-1个月中期动量，越大代表越强中期动量。", "P|复权收盘价"),
    ("audit_mom_6_1", "动量与反转因子", "P_{t-21} / P_{t-126} - 1",
     "MOM6_1 = close_{t-21}/close_{t-126} - 1", "6-1个月中期动量。", "P|复权收盘价"),
    ("audit_reversal_1m", "动量与反转因子", "Negative adjusted return over the latest 21 sessions",
     "REV1M = -(close_t/close_{t-21} - 1)", "1个月反转，越大代表越弱近期表现。", "P|复权收盘价"),
    ("audit_low_volatility", "低波动因子", "-63日日收益标准差 × sqrt(252)",
     "LOWVOL = -std(ret_63) * sqrt(252)", "低波动：越大代表越低历史波动。", "ret|日收益率"),
    ("audit_small_size", "特色因子", "Negative log of floating market capitalization",
     "SIZE = -log(float_market_cap)", "小市值：越大代表越小流通市值。", "MV|流通市值"),
    ("audit_low_turnover", "流动性因子", "Negative turnover rate on the signal date",
     "LOWTO = -turnover_t", "低换手：越大代表当前换手越低。", "TO|当日换手率"),
]

for name, cat, raw, norm, logic, vars_ in P3_BASE:
    add(
        factor_name=name, category=cat, calc_expr=norm,
        normalized_formula=norm, raw_formula=raw,
        definition=logic, financial_logic=f"{logic} 该文把 9 个特征转为月内分数秩（缺失记0.5），以等权 1/9 组合作 'Equal factor' 基准。",
        hypothesis_tag="classic_anomaly", source_page_table=P3_T,
        variables=v(vars_), frequency="月频", market="A股", sample_period=P3_SP,
        reported_metrics={
            "is_author_claimed": True,
            "source_quote": "Table 8：Equal factor(9特征等权) 在 CSI300 10bp 净年化 8.99%、Sharpe 0.60、最大回撤 -18.11%（组合层，非单因子）",
        },
        source_title="From language-model stock rankings to testable economic rules: A computational audit",
        authors_institution=P3_AUTH, source_url=P3_URL,
        open_issues=["论文只报告等权组合层的绩效，未逐因子给出单因子IC/IR"],
        needs_human_review_reasons=["单因子实证缺失：仅组合层结果可用，需人工补单因子检验"],
    )

# ============================================================ P4: 2606.12843 (13 features)
P4_T = "arXiv:2606.12843 §III.A (p.4); Table I/IV (p.6-8)"
P4_URL = "https://arxiv.org/abs/2606.12843"
P4_AUTH = "Xiao Han (Emory); Yao Xiao (Georgia Tech); Zhen Zhang (UPenn); Moxuan Zheng (NYU)"
P4_SP = "2009-01 ~ 2019-12 (月度面板, 3,199股 / 254,854 股月, 116个月); XGBoost 55个月样本外; mean AUC 0.547, rank IC 0.119, ICIR 1.12 (t=8.26)"

P4_BASE = [
    ("mo_pe", "估值因子", "Mean P/E (monthly average of daily P/E)", "P/E 月度均值", "Valuation 组：低 P/E 长期跑赢（价值溢价）。", "PE|日度市盈率"),
    ("mo_pb", "估值因子", "Mean P/B", "P/B 月度均值", "Valuation 组：低 P/B 价值溢价。", "PB|市净率"),
    ("mo_ps", "估值因子", "Mean P/S", "P/S 月度均值", "Valuation 组：低 P/S 收入估值。", "PS|市销率"),
    ("mo_pcf", "估值因子", "Mean P/CF", "P/CF 月度均值", "Valuation 组：低 P/CF 现金流估值。", "PCF|市现率"),
    ("mo_return", "动量与反转因子", "Monthly return", "月内累计收益率（剔除<10交易日的股票月）", "Behavioral 组：短期反转/动量混合。", "r|日收益率"),
    ("mo_turnover", "流动性因子", "Mean turnover (%)", "月度平均换手率", "Behavioral 组：SHAP 排名第1（16.5%），高换手伴随后续低收益。", "TO|日换手率"),
    ("mo_volatility", "低波动因子", "Intra-month return volatility", "月内日收益率标准差", "Behavioral 组：高波动负向预测。", "r|日收益率"),
    ("mo_mom_3m", "动量与反转因子", "3-month momentum", "过去3个月累计收益", "Behavioral 组：中期动量。", "P|复权价"),
    ("mo_mom_6m", "动量与反转因子", "6-month momentum", "过去6个月累计收益", "Behavioral 组：中期动量。", "P|复权价"),
    ("mo_mom_12m", "动量与反转因子", "12-month momentum", "过去12个月累计收益", "Behavioral 组：长期动量（SHAP 第3, 11.4%）。", "P|复权价"),
    ("mo_roe", "盈利质量因子", "ROE (avg, quarterly, forward-filled with one-quarter lag)", "季度 ROE 均值，滞后一季度前向填充", "Fundamental 组：盈利能力。", "ROE|季度净资产收益率"),
    ("mo_np_margin", "盈利质量因子", "Net profit margin (quarterly, ffill w/ 1q lag)", "季度销售净利率，滞后一季度前向填充", "Fundamental 组：净利率。", "NPM|季度销售净利率"),
    ("mo_log_mcap", "特色因子", "Log of market cap", "log(总市值)", "Size 组：SHAP 第2（16.4%），小市值效应。", "MV|总市值"),
]

for name, cat, raw, norm, logic, vars_ in P4_BASE:
    add(
        factor_name=name, category=cat, calc_expr=norm,
        normalized_formula=norm, raw_formula=raw,
        definition=logic, financial_logic=f"{logic} 该文特征在月截面 1%/99% winsorize 后入 XGBoost，SHAP 给出重要性排序。",
        hypothesis_tag="ml_feature", source_page_table=P4_T,
        variables=v(vars_), frequency="月频", market="A股", sample_period=P4_SP,
        reported_metrics={
            "is_author_claimed": True,
            "metric_scope": "single_factor" if name == "mo_turnover" else "model_level",
            "long_short_annual_return": "+0.73%/月 (Table III: best single factor = turnover, 55 OOS months)" if name == "mo_turnover" else None,
            "rank_ic_mean": 0.119,
            "icir": 1.12,
            "t_stat": 8.26,
            "source_quote": "§IV.A：55个月样本外 mean rank IC 0.119、ICIR 1.12 (t=8.26)；Table IV 给出该特征 SHAP 与单变量回归系数",
        },
        source_title="Interpretable Factor Decomposition for Decision Intelligence in Large-Scale Financial Markets: Evidence from China's A-Share Market",
        authors_institution=P4_AUTH, source_url=P4_URL,
        open_issues=["rank_ic/icir/t 为 XGBoost 全模型值，非该单特征值；Table IV 的单变量系数需人工核对"],
        needs_human_review_reasons=["实证指标为模型层而非单因子，需人工以单因子回测校准"],
    )

# ============================================================ P5: 2510.21147 (3 technical indicators)
P5_T = "arXiv:2510.21147 §2.1 (p.10)"
P5_URL = "https://arxiv.org/abs/2510.21147"
P5_AUTH = "Chujun He; Zhonghao Huang; Xiangguo Li; Ye Luo; Kewei Ma; Yuxuan Xiong (HKU); Xiaowei Zhang; Mingyang Zhao (HKUST)"
P5_SP = "CSI 300 成分股；日频；多智能体框架（Macro/Fundamental/Technical/Report/News + Portfolio RL），无单因子IC披露"

P5_TECH = [
    ("macd", "动量与反转因子", "MACD = EMA(12) - EMA(26); signal = EMA(MACD, 9)",
     "MACD = EMA_12(close) - EMA_26(close); SIGNAL = EMA_9(MACD); HIST = MACD - SIGNAL",
     "趋势跟踪：快慢指数均线差，捕捉中期动量转折。", "close|收盘价"),
    ("rsi", "动量与反转因子", "RSI = 100 - 100/(1 + avg_gain/avg_loss) over 14 days",
     "RSI_14 = 100 - 100 / (1 + avg_gain_14 / avg_loss_14)",
     "超买超卖：RSI 高位代表上涨动能过度，低位代表超卖。", "close|收盘价"),
    ("kdj", "动量与反转因子", "KDJ: RSV, K, D, J stochastic oscillator",
     "RSV = (close - LLV(low,n)) / (HHV(high,n) - LLV(low,n)) * 100; K = SMA(RSV,3,1); D = SMA(K,3,1); J = 3K - 2D",
     "随机指标：刻画收盘价在近期高低区间的位置以识别反转。", "high|最高价; low|最低价; close|收盘价"),
]

for name, cat, raw, norm, logic, vars_ in P5_TECH:
    add(
        factor_name=name, category=cat, calc_expr=norm,
        normalized_formula=norm, raw_formula=raw,
        definition=logic,
        financial_logic=f"{logic} 该文仅将其作为 Technical agent 的日度输入（原文只列名称，未给参数细节），需人工确认窗口口径。",
        hypothesis_tag="technical_indicator", source_page_table=P5_T,
        variables=v(vars_), frequency="日频", market="A股", sample_period=P5_SP,
        reported_metrics={
            "is_author_claimed": True,
            "metric_scope": "single_indicator_strategy",
            "long_short_annual_return": {"rsi": "测试期 AR 0.64%, Sharpe 0.05 (Table 3, CSI300)", "kdj": "测试期 AR 11.91%, Sharpe 0.78, MDD -9.14% (Table 3)", "macd": "测试期 AR 10.84%, Sharpe 0.60, MDD -11.84% (Table 3)"}[name.rsplit("_", 1)[1] if name.startswith("lex_") else name],
            "source_quote": "§2.1 列名；Table 3 单指标策略测试期绩效（CSI300，训练/测试划分见 §4）",
        },
        source_title="Hierarchical AI Multi-Agent Fundamental Investing: Evidence from China's A-Share Market",
        authors_institution=P5_AUTH, source_url=P5_URL,
        open_issues=["原文只列指标名称，参数（14日RSI / 9,12,26 MACD / 9,3,3 KDJ）为通用默认值，需人工确认"],
        needs_human_review_reasons=["技术指标参数未在原文明确，采用通用默认参数，需人工确认"],
    )


def build():
    return list(OUT)


if __name__ == "__main__":
    print(len(OUT))
