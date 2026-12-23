# -*- coding: utf-8 -*-
"""③④ 跨源对照：我方字典 vs 公司来源(Hanming-C/factor-catalog) vs 实习生前端(oldcatkaltsit/getFactorFromPaper)

只读，确定性规则，不用 LLM。产出两份东西：
  data/raw/cross_source_compare.md    —— 同因子对照 + 格式差异 + 可补缺口清单
  data/raw/cross_source_gaps.csv      —— 可补缺口（外部有、我方没有、且字段在 22 列面板内）

外部快照（2026-12-22 抓取，已入库到 data/raw/external/）：
  catalog_dictionary_1125.csv  factor-catalog 的「因子字典.csv」     1125 条
  catalog_curated_48.csv       factor-catalog 的「A股中低频因子库.csv」 48 条（有 ICIR 实测）
  getfactorfrompaper_60.csv    getFactorFromPaper 的 factors_meta.csv   60 条

口径说明（诚实标注）：
  * 同因子匹配 = 概念级人工核对（ALIASES），不是字符串相等。原样归一会得出
    「重叠 2 条」的假结论，因为两边命名体系不同（我方 snake_case 英文为主，
    catalog 976/1125 是中文名，getFactorFromPaper 全是中文名）。
  * 「可补」只判字段可得性：公式/数据只用到我方面板 22 列里的字段。
    面板没有 high/low/指数/财务科目 —— 所以 AMPLITUDE_20/PLUS_20/KPLUS_20/
    SHADOW_RATIO_20（要 high-low）与 IVOL_60_MKT/BETA_252（要指数）都不算可补。
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

FDB = Path(__file__).resolve().parents[1]
QS = FDB.parent
DICT = QS / "factor_dict.json"
EXT = FDB / "data" / "raw" / "external"
OUT_MD = FDB / "data" / "raw" / "cross_source_compare.md"
OUT_GAPS = FDB / "data" / "raw" / "cross_source_gaps.csv"

# 我方面板 22 列（含 open/prev_close，2026-12-22 补）
PANEL_COLS = [
    "date", "code", "close", "volume", "total_turnover", "limit_up", "limit_down",
    "circulation_a", "listed_date", "de_listed_date", "is_st", "is_suspended",
    "turnover_rate", "float_mkt_cap", "daily_return", "stock_return",
    "pe_ttm", "pb", "ps_ttm", "pcf_ttm", "open", "prev_close",
    # 2026-12-23 七期: high/low (4 条 K 线微结构因子), eps_q/sue (inter_mom_sue)
    "high", "low", "eps_q", "sue",
    # 2026-12-23 七期 B: index_return (CSI300) -> IVOL_60_MKT
    "index_return",
]

# 同因子对照（概念级，已逐条核对公式）：我方名 -> (catalog 因子ID, getFactorFromPaper 中文名)
ALIASES = {
    "lottery_max": ("MAXRET_20", "最大日收益（21 日）"),
    "momentum_12_1": ("MOM_12_1", None),
    "reversal_1m": ("REV_1M", None),
    "standardized_earnings_surprise": ("SUE", "标准化未预期盈余（SUE）"),
    "audit_small_size": ("SIZE_FLOAT", None),
    "audit_low_turnover": ("TURNOVER_20", "126日平均换手率"),
    "audit_low_volatility": ("VOL_20", "收益波动率（21 日）"),
    "market_beta": ("BETA_252", None),
    "mo_pb": ("BP", None),
    "earnings_yield": ("EP_TTM", None),
    "roe": ("ROE_TTM", None),
    "roa": ("ROA_TTM", None),
    "debt_to_asset": ("LEV", None),
    "cfo_to_net_income": ("CFO_NI", None),
    "dividend_yield": ("DIVYIELD", None),
    "asset_turnover": ("GPOA", None),
    "percent_accruals": ("ACCRUALS", None),
    "sales_growth": ("REV_YOY", None),
    "earnings_growth": ("NP_YOY", None),
}

# 可补缺口：外部有、我方没有，且只用面板已有字段。
# why: 给出为什么判定「可算」（字段名对齐面板列）
GAPS = [
    ("AMIHUD_20", "20日Amihud非流动性", "流动性因子",
     "mean20(|daily_return| / total_turnover)", "daily_return, total_turnover",
     "面板有日收益与成交额，可直接算"),
    ("TURNOVER_20", "20日平均换手率", "流动性因子",
     "mean20(turnover_rate)", "turnover_rate",
     "面板有换手率；我方 audit_low_turnover 只用了当日值（-turnover_t）"),
    ("TURNOVER_CHANGE", "短长周期换手率偏离", "流动性因子",
     "mean20(turnover_rate)/mean252(turnover_rate) - 1", "turnover_rate",
     "同上，纯窗口运算"),
    ("TURNOVER_VOL_60", "60日换手率变异系数", "流动性因子",
     "std60(turnover_rate)/mean60(turnover_rate)", "turnover_rate",
     "同上"),
    ("NRET_20", "隔夜收益动量（20日）", "动量与反转因子",
     "mean20(open/prev_close - 1)", "open, prev_close",
     "依赖 2026-12-22 新补的 open/prev_close 两列"),
    ("INTRADAY_REV_20", "日内收益反转（20日）", "动量与反转因子",
     "-mean20(close/open - 1)", "open, close",
     "依赖新补的 open 列"),
    ("AMPLITUDE_20", "高低价振幅（20日）", "低波动因子",
     "mean20((high - low)/prev_close)", "high, low, prev_close",
     "2026-12-23 补 high/low 后已可算"),
    ("SHADOW_RATIO_20", "收盘价日内区间位置（20日）", "技术/收盘位置",
     "mean20((close - low)/(high - low))", "high, low, close",
     "2026-12-23 补 high/low 后已可算"),
    ("PLUS_20", "影线差PLUS（今收基准，20日）", "技术/K线微结构",
     "mean20((2*close - high - low)/prev_close)", "high, low, close, prev_close",
     "2026-12-23 补 high/low 后已可算"),
    ("KPLUS_20", "K线复合因子KPLUS（20日）", "技术/K线微结构",
     "mean20((2*close - high - low)/prev_close - (open/prev_close - 1))",
     "high, low, open, close, prev_close",
     "KPLUS=PLUS-NRet；2026-12-23 补 high/low 后已可算"),
    ("IVOL_60_MKT", "市场模型特质波动率（60日）", "低波动因子",
     "std60(OLS残差: daily_return ~ index_return)*sqrt(252)", "daily_return, index_return",
     "2026-12-23 补 index_return（沪深300，add_panel_index_cols.py）后已可算"),
]


def norm(s: str) -> str:
    return "".join(ch for ch in (s or "").lower() if ch.isalnum())


def main() -> None:
    d = json.loads(DICT.read_text(encoding="utf-8"))
    ours = {r["factor_name"]: r for r in d}

    cat = list(csv.DictReader(open(EXT / "catalog_dictionary_1125.csv", encoding="utf-8-sig")))
    cur = list(csv.DictReader(open(EXT / "catalog_curated_48.csv", encoding="utf-8-sig")))
    gfp = list(csv.DictReader(open(EXT / "getfactorfrompaper_60.csv", encoding="utf-8-sig")))
    cat_by = {r["factor"]: r for r in cat}
    cur_by = {r["因子ID"]: r for r in cur}
    gfp_by = {r["name_cn"]: r for r in gfp}

    # 精确归一命中的数量（说明为什么需要概念级匹配）
    exact_cat = len({norm(k) for k in ours} & {norm(r["factor"]) for r in cat})
    exact_gfp = len({norm(k) for k in ours} & {norm(r["name_cn"]) for r in gfp})

    L = []
    L.append("# 跨源对照：我方因子字典 vs 公司来源 vs 实习生前端")
    L.append("")
    L.append("快照：2026-12-22 抓取，原始文件见 `data/raw/external/`。")
    L.append("")
    L.append("## 一、三方规模与字段格式")
    L.append("")
    L.append("| | 我方 factor_dict | factor-catalog | getFactorFromPaper |")
    L.append("|---|---|---|---|")
    L.append(f"| 条数 | {len(d)} | {len(cat)}（精选 {len(cur)}）| {len(gfp)} |")
    L.append("| 名字语言 | 全英文 snake_case（0 条含中文）| 976/1125 是中文名 | 全中文名 |")
    L.append("| 命名风格 | `lottery_max` / `audit_low_turnover` | `MAXRET_20` / `TURNOVER_20` | `最大日收益（21 日）` |")
    L.append("| 主键 | `factor_name` + `_fingerprint` | `factor`（tier/rank_in_tier）| `factor_id`（LIT_ 前缀）|")
    L.append("| 公式字段 | `calc_expr`（中文口径）+ `std_formula`（可编译）| `formula`（中文描述式）| `formula_expr`（表达式）+ `formula_latex` |")
    L.append("| 实证字段 | `reported_metrics`（含作者自报）| `ic` / `icir`（96/60 条有值）| 无 |")
    L.append("| 分级 | `dict_tier` + `screening_status` + `review_priority` | `tier` A20/B40/C1065 | `trust_tier` 全 C |")
    L.append("| 类别体系 | 7 类（我方：估值/盈利质量/成长/动量反转/低波动/流动性/特色）| 以「技术/…」细分 12+ 类为主 | 5 类（技术/风险/基本面/基础/情绪）|")
    L.append("")
    L.append(f"**精确字符串归一命中**：我方↔catalog 仅 **{exact_cat}** 条，我方↔getFactorFromPaper **{exact_gfp}** 条 —— "
             "所以跨源对照必须做概念级映射（下表），字符串匹配会得出「没重叠」的假结论。")
    L.append("")
    L.append("## 二、同因子对照（概念级，已核对公式）")
    L.append("")
    L.append("| 我方因子 | catalog 因子 | catalog 公式 | getFactorFromPaper | 口径差异 |")
    L.append("|---|---|---|---|---|")
    def pictxt(fid):
        r = cat_by.get(fid)
        if not r:
            return "—"
        return (r.get("formula") or "")[:60]
    DIFF = {
        "lottery_max": "catalog MAXRET_20 是 20 日（负 IC），我方 20 日；一致",
        "momentum_12_1": "catalog 用「累计收益」文字式，我方是 close 比值式；等价但表达不同",
        "reversal_1m": "同上：他写累计收益取负，我方 −(close/close_{t-21}−1)",
        "standardized_earnings_surprise": "catalog/gfp 用一致预期口径；我方用 EPS_t−EPS_{t-4} 差分（无分析师数据）",
        "audit_small_size": "catalog SIZE_FLOAT 是 +ln(流通市值) 正向暴露；我方 audit_small_size 取负（-log）",
        "audit_low_turnover": "catalog TURNOVER_20 是 20 日均值；我方只用当日 turnover_t 取负",
        "audit_low_volatility": "catalog VOL_20 年化 ×sqrt(252)；我方 −std(ret_63) 用 63 日窗口",
        "market_beta": "catalog BETA_252 用滚动 OLS 对基准；我方 market_beta 同思路（需指数，面板暂无）",
        "mo_pb": "catalog BP 是 归母权益/总市值；我方 P/B 的倒数（1/PB）",
        "net_margin": "我方 SP_TTM? 见下：catalog SP_TTM=营收/市值，我方 net_margin=净利润/营收 —— 不同量",
        "earnings_yield": "catalog EP_TTM = 归母净利TTM/总市值；我方 1/PE_TTM（等价，亏损股处理不同）",
        "roe": "catalog ROE_TTM 用平均归母净资产；我方 ROE TTM 口径需核对分母",
        "roa": "catalog ROA_TTM 用平均总资产；我方同",
        "debt_to_asset": "一致（总负债/总资产）",
        "current_ratio": "catalog 无同名字段；映射到 LEV 不确切 —— 标为近似",
        "cfo_to_net_income": "一致（经营现金流TTM/归母净利TTM；分母近 0 置缺失）",
        "dividend_yield": "catalog DIVYIELD 用近 12 月实际派现；我方同口径",
        "asset_turnover": "catalog GPOA 是毛利/平均总资产；我方 asset_turnover 是营收/平均总资产 —— 不同",
        "percent_accruals": "我方 (NI−CFO)/|NI|；catalog ACCRUALS 是 /平均总资产 —— 分母不同",
        "sales_growth": "catalog REV_YOY 单季同比（累计数差分）；我方 TTM 同比",
        "earnings_growth": "catalog NP_YOY 单季同比；我方 TTM 同比",
    }
    for nm, (cid, gname) in ALIASES.items():
        if nm not in ours:
            continue
        L.append(f"| {nm} | {cid if cid in cat_by else (cid or '—')} | {pictxt(cid)} | "
                 f"{gname if gname and gname in gfp_by else '—'} | {DIFF.get(nm, '')} |")
    L.append("")
    L.append("## 三、口径/格式差异（做跨源合并前必须统一）")
    L.append("")
    L.append("1. **命名**：我方英文 snake_case，catalog 中文名/大写ID混用，getFactorFromPaper 全中文 —— 合并要先建 `alias` 映射。")
    L.append("2. **方向**：catalog 的 `ic` 带符号（如 MAXRET_20 ic=-0.0567），我方 `direction` 是字段（positive/negative），"
             "两边符号约定不同 —— 合并时不能直接比 ic。")
    L.append("3. **窗口**：catalog 多为 N 日窗口（VOL_20/TURNOVER_20），我方常用月频（mo_* 月度均值）—— 同一因子窗口差 5~20 倍。")
    L.append("4. **实证口径**：catalog 96/1125 有 ic、60/1125 有 icir（来自自有复现 A 级 20 条）；"
             "getFactorFromPaper 无实证字段；我方有 `reported_metrics`（作者自报）+ 本地八门实测。")
    L.append("5. **分级**：catalog A/B/C = 20/40/1065（A 级才是自有复现通过），我方 `screening_status` 只有 2 条 qualified_candidate。")
    L.append("")
    L.append("## 四、可补缺口（外部有、我方没有）")
    L.append("")
    L.append("| 因子 | 名称 | 我方类别 | 公式（按面板字段）| 需要字段 | 判定 |")
    L.append("|---|---|---|---|---|---|")
    for fid, zh, cat_ours, formula, fields, why in GAPS:
        L.append(f"| {fid} | {zh} | {cat_ours} | {formula} | {fields} | {why} |")
    L.append("")
    L.append("**字段阻塞（面板没有、暂不可补）**：high / low（4 条量价微结构）、指数收益（2 条），"
             "以及全部财务科目类（BP/EP/ROE/... 只能靠面板已有的 pb/pe_ttm/ps_ttm/pcf_ttm 近似）。")
    L.append("")
    L.append("## 五、下一步建议")
    L.append("")
    L.append("1. 先补 **6 条纯量价可算缺口**（AMIHUD_20 / TURNOVER_20 / TURNOVER_CHANGE / TURNOVER_VOL_60 / NRET_20 / INTRADAY_REV_20）"
             "—— 只需要面板现有 22 列，且都是「非风格」的流动性/反转族，正对当前 7 条全卡 residual_ic 的问题。")
    L.append("2. 跨源合并前先定 **方向符号 + 窗口 + 名字 alias** 三条统一规则，否则 ic 不可比。")
    L.append("3. high/low 一旦补上，可再补 AMPLITUDE_20 / PLUS_20 / KPLUS_20 / SHADOW_RATIO_20 四条（catalog 精选里有 ICIR 实测）。")
    L.append("")
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")

    # gaps csv（可补的 6 条 + 阻塞的 2 条都列出，标注可算性）
    with OUT_GAPS.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["factor_id", "zh_name", "our_category", "formula_panel_fields",
                    "required_fields", "computable_now", "note"])
        for fid, zh, cat_ours, formula, fields, why in GAPS:
            need = [x.strip() for x in fields.split(",")]
            ok = all(x in PANEL_COLS for x in need)
            w.writerow([fid, zh, cat_ours, formula, fields, "Y" if ok else "N", why])

    print(json.dumps({
        "ours": len(d), "catalog": len(cat), "curated": len(cur), "gfp": len(gfp),
        "exact_overlap_catalog": exact_cat, "exact_overlap_gfp": exact_gfp,
        "concept_matched": sum(1 for k in ALIASES if k in ours),
        "gaps": len(GAPS),
        "computable_now": sum(1 for g in GAPS if all(x.strip() in PANEL_COLS for x in g[4].split(","))),
        "md": str(OUT_MD),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
