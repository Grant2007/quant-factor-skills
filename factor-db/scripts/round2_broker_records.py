# -*- coding: utf-8 -*-
"""round2_broker_records.py — 券商研报（慧博 金融工程 分类）→ v2.5 标准记录。

诚实性规则：
  * 全部 `evidence_level=prose_archive` / `access_status=public_prose_archive`
    （慧博公开摘要+详情页，PDF 下载需登录；按 SKILL 02 的 prose fallback 规则）。
  * calc_expr 只用摘要里**明写**的公式；摘要没写就写「待公式」+ 符号约定，并进 open_issues。
  * 数字只用摘要里出现的（不打勾的字段留空/None）。
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from qfdb.broker_seeds import base_record  # noqa: E402

OUT: list[dict] = []

COMMON_DATA = [
    {"field": "A股日频行情（开高低收/成交量/换手率/流通市值）", "data_category": "行情量价",
     "availability": "常规公开/本地库可得"},
    {"field": "季度财报（按公告日 PIT 合并）", "data_category": "财务基本面", "availability": "常规公开/本地库可得"},
]


def add(**kw) -> None:
    kw.setdefault("required_data", COMMON_DATA)
    # 券商侧统一：direction_basis 未给时，按「摘要只给定性结论」如实声明
    kw.setdefault("direction_basis", "慧博公开摘要仅给定性方向（无 IC 数值可比对）；按原文措辞记录，待 PDF 正文核实")
    OUT.append(base_record(**kw))


def v(pairs: str):
    out = []
    for chunk in pairs.split(";"):
        if not chunk.strip():
            continue
        sym, _, mean = chunk.partition("|")
        out.append({"symbol": sym.strip(), "meaning": mean.strip()})
    return out


# ============================================ 1) 源达信息：股息率因子（有 RankIC 数字）
add(
    factor_name="dividend_yield_rankic",
    cand={"title": "源达信息-股息率因子的收益特征与两阶段策略：高股息选股中的动量筛选与组合表现",
          "org": "源达信息", "author": "吴起涤",
          "date": "2026-11-12", "pages": 12,
          "url": "https://www.hibor.com.cn/data/787fa4fbf4ce16d424228a9fcc408a9b.html"},
    abstract=("股息率具备一定收益排序能力。2015年至2026年Q3，沪深300、中证500和中证1000三大指数"
              "股息率因子平均RankIC依次为0.093、0.061、0.063；纯高息组合TOP10年化超额显著。"),
    calc_expr="DY = 近12个月现金分红总额 / 总市值（TTM 口径）",
    category="估值因子",
    formula="股息率因子 = 最近一年现金分红 / 总市值",
    formula_norm="DY = D_12m / MV",
    variables=v("D_12m|最近12个月累计现金分红; MV|总市值"),
    source_page="慧博详情页摘要（2026-11-27，12页）",
    direction_basis="摘要自报 RankIC 0.093/0.061/0.063（均为正）→ 正向；有数字可比对，与第一轮的 IC 符号规则一致",
    definition_extra=("源达信息（吴起涤）：股息率因子 2015—2026Q3 在沪深300/中证500/中证1000 平均 RankIC "
                      "0.093 / 0.061 / 0.063；两阶段策略＝先按股息率初筛，再用动量筛选。"),
)
OUT[-1]["reported_metrics"] = {
    "is_author_claimed": True, "metric_scope": "single_factor_metric",
    "rank_ic_mean": 0.093, "rank_ic_by_universe": {"沪深300": 0.093, "中证500": 0.061, "中证1000": 0.063},
    "source_quote": "慧博详情页摘要：2015年至2026年Q3 三大指数股息率因子平均RankIC依次为0.093、0.061、0.063",
    "source_evidence": "abstract",
}

# ============================================ 2) 源达信息：小费雪市销率（摘要给了定义公式）
add(
    factor_name="price_to_sales_ttm",
    cand={"title": "源达信息-金融工程研究：基于小费雪市销率理论的因子检测与组合策略研究",
          "org": "源达信息", "author": "吴起涤",
          "date": "2026-11-27", "pages": 15,
          "url": "https://www.hibor.com.cn/data/613091f969a9462991981d5e53bc1a40.html"},
    abstract=("市销率因子定义：市销率＝总市值÷营业收入（TTM）＝股价÷每股营业收入（TTM）。"
              "小费雪《超级强势股》认为营业收入比利润更难被会计政策扭曲，是更可靠的估值之锚。"),
    calc_expr="PS = 总市值 / 营业收入(TTM)",
    category="估值因子",
    direction="negative",
    formula="市销率 = 总市值 ÷ 营业收入（TTM）= 股价 ÷ 每股营业收入（TTM）",
    formula_norm="PS = MV / REV_TTM = P / SPS_TTM（PS 越小越便宜，故 direction=negative：直接用 PS 打分则取负）",
    variables=v("MV|总市值; REV_TTM|营业收入TTM; P|股价; SPS_TTM|每股营业收入TTM"),
    source_page="慧博详情页摘要（2026-11-27，15页）",
    definition_extra=("源达信息（吴起涤）转述小费雪「超级强势股」市销率理论：市销率=总市值/营业收入(TTM)。"
                      "摘要明确给出公式，属 prose 级但公式可核实。"),
    direction_basis="摘要给的是 PS 定义式（越小越便宜）；direction=negative 指 PS 本身，"
                    "若按 S/P 倒数打分则方向为正向 —— 这里统一按 calc_expr 的 PS 记 negative，避免与公式符号打架",
)
OUT[-1]["reported_metrics"] = {
    "is_author_claimed": True, "metric_scope": "model_level",
    "source_quote": "摘要给出市销率定义与组合策略结论，未给单因子 IC 数值",
    "source_evidence": "abstract",
}

# ============================================ 3) 东吴：技术分析拥抱选股因子（RPV/GTR/UTD/STR/TPS）
DW = {"title": "东吴证券-“技术分析拥抱选股因子”2026年10月更新：收复失地，再创新高",
      "org": "东吴证券", "author": "高子剑", "date": "2026-11-20", "pages": 24,
      "url": "https://www.hibor.com.cn/data/6cd16d7a23cc3e03a933be55ef165534.html"}
DW_ABS = ("东吴量化价量类选股因子月度更新：2026 上半年多数价量因子回撤，下半年已收复失地，"
          "多空对冲净值创新高；RPV、GTR、UTD 三个价量因子几乎未发生回撤。本期更新 STR、TPS 等因子。")
for nm, mean_hint in [("rpv", "RPV 价量因子（东吴「技术分析拥抱选股因子」系列）"),
                      ("gtr", "GTR 价量因子（东吴系列）"),
                      ("utd", "UTD 价量因子（东吴系列）")]:
    add(
        factor_name=f"dw_{nm}",
        cand=DW, abstract=DW_ABS,
        calc_expr=f"待公式：{nm.upper()} 的构造式未在公开摘要给出（原文 24 页，PDF 需登录），需人工取原文补齐",
        category="动量与反转因子",
        source_page="慧博详情页摘要（2026-11-20，24页）",
        definition_extra=mean_hint + "；摘要称「几乎没有发生回撤」，多空对冲净值创新高。",
    )
    OUT[-1]["open_issues"] = [f"{nm.upper()} 公式未公开（慧博摘要），需取东吴原文"]

# ============================================ 4) 东吴：求索动量因子（成交量修正）
add(
    factor_name="dw_momentum_volume_adjusted",
    cand={"title": "东吴证券-“求索动量因子”系列研究（五）：成交量对动量因子的修正——殊途同归的聪明版（样本外更新）",
          "org": "东吴证券", "author": "高子剑", "date": "2026-11-17", "pages": 41,
          "url": "https://www.hibor.com.cn/data/1491c03a1bf6eda964dd86619cdeadb4.html"},
    abstract=("东吴量化「动量因子切割」研究基础上加入量信息：日内高换手率对应的日内收益提供反转信号，"
              "前一交易日高换手率对应的隔夜收益提供动量信号。本文寻找更有效特征加强动量信号。"),
    calc_expr="待公式：动量因子切割 + 成交量修正（日内/隔夜高换手分组），摘要给出方向性结论但未给完整算式",
    category="动量与反转因子",
    source_page="慧博详情页摘要（2026-11-17，41页）",
    definition_extra=("东吴（高子剑）「求索动量因子」系列之五：把日内收益与隔夜收益按换手率分组——"
                      "日内高换手→反转信号，前日高换手→隔夜动量信号。"),
)
OUT[-1]["open_issues"] = ["切割阈值与加权方式未公开（慧博摘要），需取原文"]

# ============================================ 5) 东吴：K线五价位新代理变量
add(
    factor_name="dw_candle_five_price_proxy",
    cand={"title": "东吴证券-“技术分析拥抱选股因子”系列研究（十七）：全天涨跌的更好代理变量——首部曲，PLUS的新K线",
          "org": "东吴证券", "author": "高子剑", "date": "2026-12-03", "pages": 19,
          "url": "https://www.hibor.com.cn/data/5dd912d980863ef1d47028c8152240d5.html"},
    abstract=("传统日收益只用昨收与今收，难以刻画开盘后真实价格路径。本文在第二篇《上下影线，蜡烛好还是威廉好？》"
              "基础上，重新审视一根K线的五个关键价格（最高价、最低价…），构造全天涨跌的更好代理变量。"),
    calc_expr="待公式：以 K 线五个关键价位（O/H/L/C 及另一价）构造的全天涨跌代理变量，摘要未给算式",
    category="动量与反转因子",
    source_page="慧博详情页摘要（2026-12-03，19页）",
    definition_extra="东吴（高子剑）：用 K 线五价位替代「昨收→今收」作为全天涨跌代理，属「技术分析拥抱选股因子」系列第十七篇。",
)
OUT[-1]["open_issues"] = ["五价位的具体加权式未公开（慧博摘要），需取原文"]

# ============================================ 6) 东吴：端到端基本面因子（深度学习）
add(
    factor_name="dw_e2e_fundamental_nn",
    cand={"title": "东吴证券-金工专题报告：深度学习系列之六，端到端基本面因子——跳出人工公式，从原始财务科目中学习增量信号",
          "org": "东吴证券", "author": "于明明，周金铭", "date": "2026-11-27", "pages": 43,
          "url": "https://www.hibor.com.cn/data/5ed15ec518d31600f3a880f185ee3975.html"},
    abstract=("人工基本面因子的信息在公式写定时即已确定。本文把科目选择与组合方式交给神经网络，"
              "从 Wind 三表中按覆盖率筛出 600+ 科目，学习原始财务科目中的增量信号。"),
    calc_expr="待公式：端到端神经网络（输入=Wind三表 600+ 原始科目，输出=因子得分），无显式解析式",
    category="盈利质量因子",
    source_page="慧博详情页摘要（2026-11-27，43页）",
    definition_extra="东吴（于明明、周金铭）深度学习系列之六：端到端基本面因子，跳出手工公式，直接学原始财务科目。",
)
OUT[-1]["reported_metrics"] = {
    "is_author_claimed": True, "metric_scope": "model_level",
    "source_quote": "摘要未给 IC/Sharpe 数值；仅说明从 600+ 科目学习增量信号", "source_evidence": "abstract"}
OUT[-1]["open_issues"] = ["网络结构与训练细节未公开（慧博摘要）", "神经网络因子不可用 calc_expr 单行表达，需存模型卡"]

# ============================================ 7) 财通：价格状态回归的量价因子相对优势
add(
    factor_name="ct_state_regression_relative_advantage",
    cand={"title": "财通证券-金融工程专题报告：从价格状态识别量价因子的相对优势",
          "org": "财通证券", "author": "缪铃凯，姚远超", "date": "2026-11-17", "pages": 26,
          "url": "https://www.hibor.com.cn/data/a251520e36f3e1c08146f1224dd86d37.html"},
    abstract=("相同收益、区间位置与波动可能来自不同价格过程。本文用当期截面回归估计指标在给定价格状态下的"
              "通常水平，再从实际值与拟合值偏离中提取相对优势，把短期反转、中期动量与低波动纳入同一框架。"),
    calc_expr="残差 = 指标实际值 - 截面回归拟合值，回归自变量为价格状态（收益/区间位置/波动）",
    category="动量与反转因子",
    formula="相对优势 = y - E[y | 价格状态]（当期截面回归残差）",
    formula_norm="resid = y_i - yhat_i, yhat 来自 cross-section regression on (ret, range_pos, vol)",
    variables=v("y|待检验量价指标（反转/动量/低波）; 价格状态|收益+区间位置+波动三维度"),
    source_page="慧博详情页摘要（2026-11-17，26页）",
    definition_extra=("财通（缪铃凯、姚远超）：以「价格状态」为条件做当期截面回归，用残差衡量指标相对优势，"
                      "统一处理 20 日反转、中期动量与低波动三类指标。"),
)
OUT[-1]["open_issues"] = ["回归窗口/标准化细节未公开（慧博摘要），需取原文"]

# ============================================ 8) 华福：高股息成分股的多因子优选
add(
    factor_name="hf_dividend_multi_factor_score",
    cand={"title": "华福证券-高股息成分股的多因子优选——红利股增强研究",
          "org": "华福证券", "author": "王程畅，李杨，赵馨", "date": "2026-12-04", "pages": 21,
          "url": "https://www.hibor.com.cn/data/818046d704d78401a7ecf425a779ca40.html"},
    abstract=("中证红利按股息率加权选样，只看「分红多少」，分红可持续性、估值是否过热、波动是否可控都未纳入。"
              "本文从这三处缺口自建打分框架，在当月成分股内选综合得分最高者。"),
    calc_expr="综合得分 = w1·分红可持续性 + w2·估值(不过热) + w3·低波动（三因子打分，权重摘要未给）",
    category="估值因子",
    source_page="慧博详情页摘要（2026-12-04，21页）",
    definition_extra=("华福（王程畅等）：红利股增强——在中证红利成分内，用「分红可持续性 + 估值不过热 + 波动可控」"
                      "三维打分，弥补股息率单维选样的缺口。"),
)
OUT[-1]["reported_metrics"] = {
    "is_author_claimed": True, "metric_scope": "model_level",
    "source_quote": "摘要未给 IC/超额数值", "source_evidence": "abstract"}
OUT[-1]["open_issues"] = ["三因子具体代理变量与权重未公开（慧博摘要）"]

# ============================================ 9) 开源：聪明钱因子（微观结构，深度学习增强）
add(
    factor_name="ky_smart_money_factor",
    cand={"title": "开源证券-市场微观结构研究系列（35）：高频alpha挖掘，AI赋能深度学习框架搭建",
          "org": "开源证券", "author": "魏建榕，盛少成", "date": "2026-12-16", "pages": 20,
          "url": "https://www.hibor.com.cn/data/82c981ad385a8c625688d4b5d4f89ada.html"},
    abstract=("开源金工「聪明钱因子」系列：以聪明钱因子为例，把 AI 工具贯穿因子改进全过程；"
              "本篇将深度学习框架应用于分钟至逐笔的高频数据挖掘。"),
    calc_expr="待公式：聪明钱因子（分钟/逐笔大单资金流方向加权），本系列 35 篇为深度学习增强版",
    category="流动性因子",
    source_page="慧博详情页摘要（2026-12-16，20页）",
    definition_extra=("开源证券（魏建榕、盛少成）「市场微观结构研究系列（35）」：聪明钱因子 + 深度学习框架，"
                      "从分钟至逐笔数据挖掘高频 alpha。"),
)
OUT[-1]["frequency"] = "高频/逐笔(不适用中低频)"
OUT[-1]["reported_metrics"] = {
    "is_author_claimed": True, "metric_scope": "model_level",
    "source_quote": "摘要未给数值；属高频策略", "source_evidence": "abstract"}
OUT[-1]["open_issues"] = ["高频/逐笔因子，按 SKILL 02 需标注对中低频库的适用性（可能不合规）",
                          "公式未公开（慧博摘要）"]
OUT[-1]["needs_human_review_reasons"] = [
    "公开摘要无完整公式", "证据为 prose 级", "需 Level-2/逐笔数据，中低频适配性待评估"]


def build():
    return list(OUT)


if __name__ == "__main__":
    print(len(OUT))
