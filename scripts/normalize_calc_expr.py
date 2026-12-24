#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""normalize_calc_expr.py — 把 factor_dict.json 里含中文变量的 calc_expr 映射成 ASCII 字段名。

背景（2026-12-22）：97 条因子里有 61 条 `calc_expr` 仍写中文变量（「净利润(TTM) / 总市值」），
而验证器那一侧（am-upstream/runtime/l2/candidates.csv）的 formula / required_fields 是 ASCII
字段名。这一层只**换字段名**，不发明公式、不改语义：

  * 映射表：config/field_map.yaml（token=规范 ASCII 名，in_panel=本地面板是否可得）
  * 输出（新字段，不覆盖原 calc_expr）：
      std_formula      规范化后的表达式（中文变量已换成 ASCII）
      std_fields       用到的 ASCII 字段清单（可直接进 required_fields）
      std_in_panel     true=全部字段本地真值面板可得；false=需补数据源
      std_status       ok / partial / unmapped / placeholder
  * 幂等：同样输入重跑结果字节一致；不重算 _fingerprint（指纹只认 factor_name+calc_expr）

用法： python scripts/normalize_calc_expr.py            # 只报告
       python scripts/normalize_calc_expr.py --apply
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

QFS = Path(__file__).resolve().parents[1]
DICT = QFS / "factor_dict.json"
FMAP = QFS / "config" / "field_map.yaml"

CJK = re.compile(r"[\u4e00-\u9fff]")

# 2026-12-24 九期: 这些因子的 calc_expr 是「文字描述」（mean(up_day) - mean(down_day)、
# z(a × b) 之类），里没有 ASCII 字段 token，normalize 认不出任何列 → std_fields=[]、
# std_in_panel=false。但它们的字段确实都在 28 列面板里（且已过八门）。
# 手工登记一份显式覆盖，避免下次 normalize --apply 把登记清空。
MANUAL_FIELDS: dict[str, list[str]] = {
    "lex_updown_balance": ["close"],
    "lex_volume_trend": ["volume"],
    "lex_price_volume_confirmation": ["close", "volume"],
    "inter_max_strev": ["daily_return", "close"],
    "inter_mom_sue": ["close", "sue"],
    # 2026-12-24 九期：4 条 mo_* 的 calc_expr 是中文收益描述（「过去3个月累计收益」），
    # 短语映射后已经没有中文、status=ok，但式子本身没有 ASCII 字段 token → std_fields=[]
    # 会跟 ok 自相矛盾。它们全是 close 收益率（同族 momentum_12_1 = DELAY(CLOSE,21)/
    # DELAY(CLOSE,252)-1，已 in_panel）→ 手工登记 close。
    "mo_return": ["close"],
    "mo_mom_3m": ["close"],
    "mo_mom_6m": ["close"],
    "mo_mom_12m": ["close"],
    # 2026-12-24 十四期：mo_volatility = 月内日收益率标准差，calc_expr 是中文描述（无 ASCII
    # 字段 token）→ normalize 会给出 std_fields=[]。按门输入同一口径（STD(RETURN,21)）登记 daily_return。
    "mo_volatility": ["daily_return"],
    # 2026-12-24 十六期：面板已补 roe / np_margin 两列（akshare 业绩报表，按公告日 PIT）。
    # 只能逐因子登记：全局把 ascii token ROE 置 in_panel 会把因子 `roe`
    # （= net_income_attr_ttm / equity_attr，那两列面板仍没有）也误标成面板可得。
    "mo_roe": ["roe"],
    "mo_np_margin": ["np_margin"],
    # 2026-12-24 十七期：字典写静态 P/E、P/S、P/CF，面板只有 TTM 报价（pe_ttm/ps_ttm/pcf_ttm）。
    # 同样逐因子登记：全局把 ascii token PE/PS/PCF 置 in_panel 会误伤 audit_earnings_yield 等。
    "mo_pe": ["pe_ttm"],
    "mo_ps": ["ps_ttm"],
    "mo_pcf": ["pcf_ttm"],
    # 2026-12-24 十八期：面板补 mkt_cap = close * total_share（baostock totalShare，按 pubDate PIT）。
    # 同样逐因子登记：全局把 token mkt_cap 置 in_panel 会连带 earnings_yield /
    # dividend_yield / price_to_sales_ttm / hibor_* 的「面板可得」判断（它们还缺别的列）。
    "mo_log_mcap": ["mkt_cap"],
}


def load_map(path: Path) -> dict:
    import yaml

    cfg = yaml.safe_load(path.read_text(encoding="utf-8"))
    fields = cfg.get("fields", {}) or {}
    # ascii_fields 只是登记「原式里已经写对的 ASCII 符号」，让 normalize 认得它，
    # 不参与中文替换（否则会把 ROE 这类分子符号再换一遍）。
    ascii_fields = cfg.get("ascii_fields", {}) or {}
    return {
        "fields": fields,
        "ttm": cfg.get("ttm_suffix") or {},
        "phrases": cfg.get("phrases") or {},
        "ascii": ascii_fields,
    }


def normalize(expr: str, mp: dict) -> tuple[str, list[str], bool, str]:
    """返回 (std_formula, used_tokens, all_in_panel, status)。"""
    fields = mp["fields"]
    ttm = mp["ttm"]
    phrases = mp["phrases"]
    ascii_fields = mp["ascii"]

    if not expr:
        return "", [], False, "placeholder"
    if "待公式" in expr:
        return expr, [], False, "placeholder"

    out = expr
    used: list[str] = []

    # 1) 相位短语（长优先），只替换中文描述，不动符号
    for ph in sorted(phrases, key=len, reverse=True):
        if ph in out:
            out = out.replace(ph, phrases[ph])

    # 2) 带 (TTM) 的字段名先换，避免「营业收入」先吃掉「营业收入(TTM)」
    for name in sorted(fields, key=len, reverse=True):
        tok = fields[name]["token"]
        for suffix, post in ttm.items():
            combo = f"{name}{suffix}"
            if combo in out:
                out = out.replace(combo, tok + post)
                if tok + post not in used:
                    used.append(tok + post)

    # 3) 裸中文字段名
    for name in sorted(fields, key=len, reverse=True):
        if name in out:
            tok = fields[name]["token"]
            out = out.replace(name, tok)
            if tok not in used:
                used.append(tok)

    # 4) 原式里本来就写对的 ASCII 字段（只登记，不替换）
    for sym, meta in ascii_fields.items():
        if re.search(rf"(?<![A-Za-z0-9_]){re.escape(sym)}(?![A-Za-z0-9_])", expr):
            tok = meta["token"]
            if tok not in used:
                used.append(tok)

    in_panel_map = {f["token"]: bool(f.get("in_panel")) for f in fields.values()}
    in_panel_map.update({m["token"]: bool(m.get("in_panel")) for m in ascii_fields.values()})
    if used:
        in_panel = all(in_panel_map.get(t.rstrip("_ttm") if t.endswith("_ttm") else t,
                                        in_panel_map.get(t, False)) for t in used)
    else:
        in_panel = False
    if CJK.search(out):
        status = "partial" if used else "unmapped"
        # 2026-12-22 用户「稍微放宽」：partial 不再一律当作面板不可得。
        # 只要已登记的字段全部落在本地真值面板（in_panel 逐字段判过），就仍认
        # std_in_panel=true —— 残留的中文只是窗口/修饰短语（如「月末回溯20交易日」），
        # 不是缺字段。unmapped（一个字段都没认出）保持 false，仍不虚报。
    else:
        status = "ok"
    return out, used, in_panel, status


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dict", default=str(DICT))
    ap.add_argument("--map", default=str(FMAP))
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    mp = load_map(Path(args.map))
    path = Path(args.dict)
    records = json.loads(path.read_text(encoding="utf-8"))

    from collections import Counter

    stats: Counter = Counter()
    changed = 0
    for r in records:
        std, used, in_panel, status = normalize(r.get("calc_expr") or "", mp)
        manual = MANUAL_FIELDS.get(r.get("factor_name") or "")
        if manual:
            used = list(manual)
            in_panel = True
        new = {
            "std_formula": std,
            "std_fields": used,
            "std_in_panel": bool(in_panel),
            "std_status": status,
        }
        stats[status] += 1
        if any(r.get(k) != v for k, v in new.items()):
            changed += 1
            r.update(new)

    print("std_status:", dict(stats))
    print("n_records:", len(records), "| changed:", changed)
    ok = [r for r in records if r.get("std_status") == "ok"]
    print("ok 且 in_panel:", sum(1 for r in ok if r.get("std_in_panel")), "/", len(ok))
    print("样例:", ok[0]["factor_name"], "->", ok[0]["std_formula"][:90] if ok else "(none)")
    part = [r for r in records if r.get("std_status") == "partial"]
    print("partial 样例:", [(r["factor_name"], len(r["std_fields"])) for r in part[:5]])

    if args.apply:
        path.write_text(json.dumps(records, ensure_ascii=False, indent=1) + "\n",
                        encoding="utf-8", newline="\n")
        print(f"written -> {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
