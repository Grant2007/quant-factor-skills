#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""apply_pdf_formula_patches.py — 用研报 PDF 正文补齐「待公式」的券商因子。

背景：factor_dict.json 里 40 条 `calc_expr` 是「待公式」占位（慧博网页版只给
141-151 字摘要）。PDF 只能走慧博客户端（HiborClient.exe）手工下载，落到本机后
由本脚本把人工核对过的原文构造段写回字典（含页码出处），并重算：

  * formula_versions / calc_expr / definition / variables / sample_period
  * reported_metrics（单因子月度 IC 等，作者自报）
  * direction / direction_basis（按原文 IC 符号，不按文献约定）
  * evidence_level=full_text / access_status=open_fulltext / evidence_tier=single_factor_metric
  * _fingerprint（calc_expr 变了，指纹必须重算，否则去重键失配）
  * screening_status / review_priority（重跑 factor_validator，保持其唯一真源）
  * dict_tier（= dictionary_only 当且仅当 rejected）

用法：
    python factor-db/scripts/apply_pdf_formula_patches.py --dry-run
    python factor-db/scripts/apply_pdf_formula_patches.py --apply
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

QFS = Path(__file__).resolve().parents[2]
DICT = QFS / "factor_dict.json"
VALIDATOR = QFS / "04_自动化提取校验与入库模块" / "factor_validator.py"

sys.path.insert(0, str(QFS / "factor-db"))
from qfdb.records import fingerprint  # noqa: E402

DW = "东吴证券《“技术分析拥抱选股因子”2026年10月更新：收复失地，再创新高》PDF"
MOM = "东吴证券《“求索动量因子”系列研究（五）：成交量对动量因子的修正》PDF"

PATCHES: Dict[str, Dict[str, Any]] = {
    "dw_rpv": {
        "page": f"{DW} p10 §5.1 因子构造",
        "calc_expr": (
            "RPV = neutralize_mv( z(CCOIV) - z(COV) ); "
            "CCOIV = corr_20d(close-open, intraday_turnover); "
            "COV = corr_20d(open-prev_close, prev_turnover); "
            "intraday_turnover = turnover - call_auction_turnover（月末横截面计算）"
        ),
        "raw_formula": (
            "每日计算日内涨跌（收盘价减开盘价）、日内换手率（全天换手率减开盘集合竞价换手率），"
            "月末回看20个交易日求二者相关系数得CCOIV；每日计算隔夜涨跌（当日开盘价减前收盘价）并取前一日"
            "全天换手率，月末回看20个交易日求相关系数得COV；月末分别横截面标准化后，以标准化CCOIV减去"
            "标准化COV，再做市值中性化，得到RPV。"
        ),
        "definition": "新价量相关性 RPV：日内价量相关（CCOIV）与隔夜价量相关（COV）之差，市值中性化后作为月度选股因子；因子值越低、下期收益越高（原文分组1－分组10 为正）。",
        "variables": [
            {"symbol": "CCOIV", "meaning": "日内涨跌与日内换手率的20日相关系数（月末计算）"},
            {"symbol": "COV", "meaning": "隔夜涨跌与前一日换手率的20日相关系数（月末计算）"},
            {"symbol": "intraday_turnover", "meaning": "全天换手率 − 开盘集合竞价换手率"},
        ],
        "metrics": {
            "is_author_claimed": True,
            "ic_mean": -0.028,
            "rank_ic_mean": -0.046,
            "icir": -1.83,
            "long_short_annual_return": "15.20%（年化，月度胜率72.73%，最大回撤5.52%）",
            "source_quote": "表4 新价量相关性 RPV 标准回测绩效指标（2014年1月至2026年10月）：月度IC均值 -0.028、年化ICIR -1.83、月度RankIC均值 -0.046、年化RankICIR -2.65、年化收益15.20%、最大回撤5.52%",
        },
        "sample_period": "2014-01 ~ 2026-10（月度调仓，全体A股，剔除ST/停牌/上市不足60个交易日次新股）",
        "direction_basis": "原文表4 自报月度IC均值 -0.028、RankIC -0.046 → 负向（因子值越低下期收益越高）",
        "issues": ["公式已从 PDF 正文补齐；尚需按本地面板落实现（集合竞价换手率字段）"],
    },
    "dw_gtr": {
        "page": f"{DW} p12-13 §7.1 因子构造",
        "calc_expr": "GTR = neutralize_mv( std_20d( turnover_t / turnover_{t-1} - 1 ) )（月末计算，横截面市值中性化）",
        "raw_formula": "逐日计算换手率变化率，即当日换手率除以前一日换手率再减1。每月月底回溯过去20个交易日，计算日换手率变化率的标准差，并在月末横截面上做市值中性化，得到GTR。",
        "definition": "换手率变化率的稳定 GTR：日换手率变化率的20日标准差，市值中性化后的月度选股因子。",
        "variables": [
            {"symbol": "turnover_t", "meaning": "当日换手率"},
            {"symbol": "std_20d", "meaning": "过去20个交易日的标准差（月末回溯）"},
        ],
        "metrics": {
            "is_author_claimed": True,
            "ic_mean": -0.025,
            "rank_ic_mean": -0.039,
            "icir": -1.82,
            "long_short_annual_return": "11.84%（年化，月度胜率64.29%，最大回撤5.50%）",
            "source_quote": "表6 换手率变化率的稳定 GTR 标准回测绩效指标（2014年1月至2026年10月）：月度IC均值 -0.025、年化ICIR -1.82、月度RankIC均值 -0.039、年化RankICIR -2.62、年化收益11.84%、最大回撤5.50%",
        },
        "sample_period": "2014-01 ~ 2026-10（月度调仓，全体A股，剔除ST/停牌/上市不足60个交易日次新股）",
        "direction_basis": "原文表6 自报月度IC均值 -0.025、RankIC -0.039 → 负向",
        "issues": ["公式已从 PDF 正文补齐；尚需按本地面板落实现"],
    },
    "dw_utd": {
        "page": f"{DW} p20-21 §13.1 因子构造",
        "calc_expr": (
            "UTD = neutralize_mv( std_20d(TurnVol_daily) / mean_20d(TurnVol_daily) ); "
            "TurnVol_daily = std( 分钟成交量 / 流通股本 )（当日分钟换手率的标准差，月末回溯20交易日）"
        ),
        "raw_formula": "每日用分钟成交量除以当日流通股本得到分钟换手率；计算当日分钟换手率的标准差得TurnVol_daily；每月月底回溯过去20个交易日，分别计算TurnVol_daily的均值和标准差，用20日标准差除以20日均值，并在月末横截面上做市值中性化，得到UTD。",
        "definition": "换手率分布均匀度 UTD：日内分钟换手率标准差的20日均值调整后水平（20日std / 20日均值），市值中性化后的月度选股因子。",
        "variables": [
            {"symbol": "TurnVol_daily", "meaning": "当日分钟换手率（分钟成交量/流通股本）的标准差"},
            {"symbol": "mean_20d / std_20d", "meaning": "过去20个交易日的均值 / 标准差（月末回溯）"},
        ],
        "metrics": {
            "is_author_claimed": True,
            "ic_mean": -0.041,
            "rank_ic_mean": -0.069,
            "icir": -2.63,
            "long_short_annual_return": "19.83%（年化，月度胜率79.22%，最大回撤7.88%）",
            "source_quote": "表12 换手率分布均匀度 UTD 标准回测绩效指标（2014年1月至2026年10月）：月度IC均值 -0.041、年化ICIR -2.63、月度RankIC均值 -0.069、年化RankICIR -3.91、年化收益19.83%、最大回撤7.88%",
        },
        "sample_period": "2014-01 ~ 2026-10（月度调仓，全体A股，剔除ST/停牌/上市不足60个交易日次新股）",
        "direction_basis": "原文表12 自报月度IC均值 -0.041、RankIC -0.069 → 负向",
        "issues": ["公式已从 PDF 正文补齐；依赖分钟级成交量，本地真值面板目前仅日频，需另取分钟数据"],
        "extra_data": {"field": "A股分钟行情（分钟成交量/成交额，用于分钟换手率）", "data_category": "行情量价", "availability": "待确认"},
    },
    "dw_momentum_volume_adjusted": {
        "page": f"{MOM} p8/p13/p15/p22-23（§1.2、§1.3.5、§2、§3.2）",
        "calc_expr": (
            "mom_1430_smart = z(day_smart) + z(night_1430); "
            "day_smart = z(am_tr_smart_am_ret) + z(pm_tr_smart_pm_ret); "
            "night_1430 = z(part1) - z(part5); "
            "聪明指标 = abs(分钟涨跌幅) / sqrt(分钟成交量)，上午/下午各取最大的20%（各24分钟）作为聪明时段"
        ),
        "raw_formula": "分钟“聪明”指标=|分钟股价涨跌幅|/分钟成交量的平方根；每个交易日上下午各筛选聪明指标最大的20%（各24分钟）作为聪明时段，用聪明时段成交量替代原上下午成交量，得到聪明换手率并切割上下午收益率得日内因子，标准化相加得day_smart；隔夜收益按前一交易日14:31-15:00换手率分5组，取第1组与第5组标准化后相减得night_1430；day_smart与night_1430标准化后相加得mom_1430_smart。",
        "definition": "殊途同归聪明版动量 mom_1430_smart：上午/下午“聪明时段”换手率切割的日内收益因子，与 14:31-15:00 换手率切割的隔夜因子，横截面标准化后等权相加的月度动量因子。",
        "variables": [
            {"symbol": "聪明指标", "meaning": "|分钟涨跌幅| / sqrt(分钟成交量)，衡量单根分钟K线的知情交易强度"},
            {"symbol": "day_smart", "meaning": "聪明时段换手率切割得到的日内因子（上午＋下午标准化相加）"},
            {"symbol": "night_1430", "meaning": "14:31-15:00 换手率切割隔夜收益得到的隔夜因子（低换手组 − 高换手组）"},
        ],
        "metrics": {
            "is_author_claimed": True,
            "ic_mean": -0.046,
            "rank_ic_mean": -0.070,
            "icir": -2.26,
            "long_short_annual_return": "21.44%（年化，月度胜率76.35%，最大回撤7.83%）",
            "source_quote": "表6 改进前后日内因子、动量因子的10分组多空对冲绩效指标：mom_1430_smart IC -0.046、ICIR -2.26、RankIC -0.070、年化收益21.44%、最大回撤7.83%",
        },
        "sample_period": "2009-01-01 ~ 2026-05-29（IC 检验）；回测区间 2014-01-01 ~ 2026-05-29（全体A股，剔除ST/停牌/上市不足60个交易日次新股）",
        "direction_basis": "原文表6 自报 IC -0.046、RankIC -0.070；正文按因子值最小的10%建组合 → 负向",
        "issues": ["公式已从 PDF 正文补齐；依赖分钟级行情（分钟成交量/涨跌幅、14:31-15:00 换手率），本地面板仅日频"],
        "extra_data": {"field": "A股分钟行情（分钟成交量/涨跌幅、分时段换手率）", "data_category": "行情量价", "availability": "待确认"},
    },
    "dw_candle_five_price_proxy": {
        "page": "东吴证券《“技术分析拥抱选股因子”系列研究（十七）：全天涨跌的更好代理变量——首部曲，PLUS的新K线》PDF p8 §4.1 因子构造",
        "calc_expr": "KPLUS = [(2*C_t - H_t - L_t) - (O_t - C_{t-1})] / C_{t-1}; 月度因子 = neutralize_mv( mean_20d(KPLUS) )",
        "raw_formula": "KPLUS = PLUS − NRet = [(2C今 − H今 − L今) − (O今 − C昨)] / C昨；每月月底回溯过去20个交易日，计算每日KPLUS的平均值，再进行市值中性化，得到月度选股因子。",
        "definition": "KPLUS：以今日收盘价与昨日收盘价为参照的五价影线差（PLUS）减去隔夜收益（NRet）的全天涨跌代理变量，20日均值后市值中性化，月度选股用。",
        "variables": [
            {"symbol": "C_t / O_t / H_t / L_t", "meaning": "当日收盘/开盘/最高/最低价"},
            {"symbol": "C_{t-1}", "meaning": "前一交易日收盘价"},
            {"symbol": "PLUS", "meaning": "以今日收盘为参照的影线差：(2C今 − H今 − L今)/C昨"},
        ],
        "metrics": {
            "is_author_claimed": True,
            "ic_mean": -0.049,
            "rank_ic_mean": -0.049,
            "icir": -2.329,
            "long_short_annual_return": "25.87%（年化，月度胜率77.10%，最大回撤6.04%）",
            "source_quote": "表5 KPLUS标准回测绩效指标（2014/01/01-2024/12/31）：月度IC均值 -0.049、年化ICIR -2.329、月度RankIC均值 -0.049、年化RankICIR -1.977、年化收益25.87%、最大回撤6.04%",
        },
        "sample_period": "2014-01-01 ~ 2024-12-31（月度调仓，全体A股；参数敏感性另测40/60日窗口）",
        "direction_basis": "原文表5 自报月度IC均值 -0.049、RankIC -0.049，分组1（因子值最低）为多头 → 负向",
        "issues": ["公式已从 PDF 正文补齐；原文样本截至 2024-12-31，需本地重跑到最新交易日"],
    },
    "hibor_6cebfdfe": {
        "page": "华福证券《由指数四维状态驱动宽基择时》PDF p9「四维状态刻画的因子构成与算法说明」表、p35 策略总体框架",
        "calc_expr": (
            "四维投票 → 基础仓位（空仓/半仓/满仓三档）；票源："
            "趋势 = MA位置 C/MA(m)-1 与 唐奇安通道位置 (C-LL)/(HH-LL)；"
            "广度 = RDSI = Σ_i MV_i * 1[ret_i > median(ret_中证全指)] / Σ_i MV_i；"
            "拥挤 = 成交额占比 A_t / A_t(全A)；"
            "波动 = 下行波动比 DR = 下行波动/总波动、整体波幅 ATR = MA(TR,n)/C；"
            "估值层不投票，仅在基础仓位上额外压缩高估暴露"
        ),
        "raw_formula": (
            "表：四维状态刻画的因子构成与算法说明——趋势：均线位置 C/MA(m)-1；唐奇安通道位置 (C−LL)/(HH−LL)；"
            "广度：相对扩散指数 RDSI（个股收益高于中证全指成分同期收益中位数记1否则记0，再按指数内总市值权重加总）；"
            "拥挤：成交额占比 A_t/A_t^全A；波动：下行波动比 DR=下行波动/总波动；整体波幅 ATR=MA(TR,n)/C。"
            "合成规则：趋势、广度、拥挤度、波动各占一票，按有效票数形成空仓/半仓/满仓三档基础仓位；"
            "估值层不参与投票，在基础仓位之上按高估状态额外压缩仓位，形成最终每日仓位。"
        ),
        "definition": "指数四维状态择时：趋势（均线位置、唐奇安通道位置）、广度（RDSI）、拥挤（成交额占比）、波动（下行波动比 DR、ATR 波幅）四个维度各投一票，按有效票数给出空仓/半仓/满仓三档基础仓位；估值层再按高估读数压缩仓位。原文对沪深300/中证500/中证1000/创业板指分别择时。",
        "variables": [
            {"symbol": "C / MA(m)", "meaning": "收盘价 / m日均线；C/MA(m)-1 衡量相对均线偏离"},
            {"symbol": "LL / HH", "meaning": "近窗口最低 / 最高收盘价（唐奇安通道上下沿）"},
            {"symbol": "RDSI", "meaning": "相对扩散指数：成分股跑赢中证全指中位数的市值加权占比"},
            {"symbol": "DR", "meaning": "下行波动 / 总波动"},
            {"symbol": "ATR", "meaning": "MA(TR,n)/C，真实波幅区间均值与当日收盘价之比"},
        ],
        "metrics": {
            "is_author_claimed": True,
            "long_short_annual_return": "择时策略年化 8.90%/10.93%/12.28%/13.22%，夏普 0.875/0.734/0.794/0.730（沪深300/中证500/中证1000/创业板指，2015-01-05~2026-11-20）",
            "source_quote": "p41 四指数择时策略与指数基准全区间业绩：沪深300 择时年化 8.90% / 基准 3.38%，夏普 0.875 vs 0.263，最大回撤 -17.52% vs -46.06%；中证500 10.93% vs 2.43%；中证1000 12.28% vs 0.37%；创业板指 13.22% vs 4.38%",
        },
        "sample_period": "策略回测 2015-01-05 ~ 2026-11-20（日频信号，次日收盘执行；因子统计区间 2014-01-02 ~ 2026-09-30）",
        "direction": "positive",
        "direction_basis": "原文为择时策略而非单因子：策略年化/夏普均高于指数基准（p41）→ 记为正向（票数越高、仓位越高）",
        "evidence_tier": "single_factor_portfolio",
        "issues": [
            "公式已从 PDF 正文补齐（p9 算法表）；四条指数分别有一套阈值参数，需人工定 用哪一条",
            "属择时/仓位策略（非横截面选股因子），evidence_tier=single_factor_portfolio；能否进八门需按截面口径另定",
        ],
        "extra_data": {"field": "指数日频行情与成分股权重（收盘/最高/最低、成交额、流通市值）", "data_category": "行情量价", "availability": "常规公开/本地库可得"},
    },

}


def load_validator():
    import importlib.util

    spec = importlib.util.spec_from_file_location("fv_pdf_patch", str(VALIDATOR))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def apply_one(rec: Dict[str, Any], p: Dict[str, Any], fv, schema_validator, thresholds) -> None:
    rec["calc_expr"] = p["calc_expr"]
    rec["definition"] = p["definition"]
    rec["variables"] = p["variables"]
    rec["sample_period"] = p["sample_period"]
    rec["direction"] = p.get("direction", "negative")
    rec["direction_basis"] = p["direction_basis"]
    rec["formula_versions"] = [{
        "version_label": "paper_definition",
        "raw_formula": p["raw_formula"],
        "normalized_formula": p["calc_expr"],
        "source_page_table": p["page"],
    }]
    rec["reported_metrics"] = p["metrics"]
    rec["evidence_level"] = "full_text"
    rec["access_status"] = "open_fulltext"
    rec["evidence_tier"] = p.get("evidence_tier", "single_factor_metric")
    rec["needs_human_review_reasons"] = [
        "单因子 IC 为作者自报（未独立复现）",
        "需按本地面板落实现（原文口径变量与本地字段映射）",
    ]
    rec["open_issues"] = p["issues"]
    rec["factor_intrinsic_eval"] = {
        "reusability": "待人工评估：公式已从 PDF 正文补齐（见 formula_versions 出处页码），需按本地数据映射确认",
        "periodicity_and_stability": "待人工评估：原文报告 2014-01 起月度 IC 序列，未给分年度稳定性细节",
        "capacity_and_tradability": "待人工评估：原文未披露换手率/容量",
    }
    if p.get("extra_data"):
        rows: List[Dict[str, Any]] = list(rec.get("required_data") or [])
        if not any(r.get("field") == p["extra_data"]["field"] for r in rows):
            rows.append(p["extra_data"])
        rec["required_data"] = rows

    rec["_fingerprint"] = fingerprint(rec["factor_name"], rec["calc_expr"])

    rep = fv.validate_factor(rec, schema_validator, thresholds)
    rec["validator_report"] = rep
    rec["screening_status"] = rep.get("recommended_status", rec["screening_status"])
    rec["dict_tier"] = "dictionary_only" if rec["screening_status"] == "rejected" else "candidate"
    rec["review_priority"] = rep.get("review_priority")


def main() -> None:
    import yaml
    from jsonschema import Draft202012Validator

    ap = argparse.ArgumentParser()
    ap.add_argument("--dict", default=str(DICT))
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    fv = load_validator()
    schema = json.loads((QFS / "config" / "factor_schema.json").read_text(encoding="utf-8"))
    cfg = yaml.safe_load((QFS / "config" / "scoring_config.yaml").read_text(encoding="utf-8"))
    thresholds = dict(cfg.get("grading_thresholds", {}))
    if cfg.get("review_priority_thresholds"):
        thresholds["_review_priority"] = cfg["review_priority_thresholds"]
    v = Draft202012Validator(schema)

    path = Path(args.dict)
    records = json.loads(path.read_text(encoding="utf-8"))
    by_name = {r["factor_name"]: r for r in records}

    done, missing = [], []
    for name, p in PATCHES.items():
        rec = by_name.get(name)
        if rec is None:
            missing.append(name)
            continue
        apply_one(rec, p, fv, v, thresholds)
        done.append(f"{name}: {rec['screening_status']}/{rec['review_priority']}/{rec['dict_tier']}")

    print("\n".join(done))
    if missing:
        print("missing:", missing)
    if args.apply and not args.dry_run:
        with path.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(records, ensure_ascii=False, indent=1) + "\n")
        print(f"written -> {path}")


if __name__ == "__main__":
    main()
