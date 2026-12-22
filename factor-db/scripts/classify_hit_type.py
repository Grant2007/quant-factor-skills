# -*- coding: utf-8 -*-
"""给候选文献打「命中类型」标签（确定性关键词规则，不用 LLM）。

背景（2026-12-22 张老师反馈）：候选池里很多是宏观 / 行研 / 观市观点类文章，
不是「因子挖掘 / 因子复现」，读它们纯属浪费 token。所以要显式标注命中类型，
下游才能只看 factor_mining / factor_repro 两类。

类型（hit_type）：
  factor_mining  因子挖掘：构造新因子 / 单因子检验 / 因子库
  factor_repro   因子复现：对已有因子复现、修正、样本外、失效检验
  factor_watch   因子跟踪：定期报告里的因子表现监控 / 因子库清单（有因子清单表，可读）
  strategy       策略回测：择时、轮动、指增、组合优化、资产配置
  market_view    观市 / 观点点评（量化观市、周度跟踪，纯观点无因子表）
  method         方法论 / 模型（深度学习、大模型 Agent、微观结构工具）
  macro_industry 宏观 / 行业研究
  other          非因子类（其他学科误命中）

用法: python scripts/classify_hit_type.py [--apply] [--report]
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

# 顺序敏感：先判「因子」，再判「观点/宏观」，最后兜底
RULES: list[tuple[str, tuple[str, ...]]] = [
    ("factor_repro", ("复现", "样本外", "因子失效", "因子衰减", "修正", "改进", "再检验",
                      "replicat", "out-of-sample", "revisit", "re-examin")),
    ("factor_mining", ("因子", "多因子", "单因子", "因子库", "因子挖掘", "选股因子",
                       "factor", "alpha factor", "因子构造", "新因子",
                       "market anomalies", "statistical anomalies")),
    ("market_view", ("观市", "周度跟踪", "周报", "月报", "日报", "情绪", "点评", "展望",
                     "策略周观点", "跟踪周")),
    ("strategy", ("择时", "轮动", "指数增强", "指增", "资产配置", "行业配置", "组合优化",
                  "回测", "策略", "portfolio", "timing", "allocation")),
    ("method", ("深度学习", "机器学习", "大模型", "agent", "微观结构", "图神经",
                "强化学习", "transformer", "神经网络", "llm")),
    ("macro_industry", ("宏观", "行业研究", "行业深度", "经济", "通胀", "利率", "政策",
                        "macro", "inflation", "monetary")),
]


# 标题就是「周报 / 观市 / 跟踪」的：讲的是因子表现与仓位跟踪，不是因子挖掘（张老师 2026-12-22）
WEEKLY_TITLE = ("观市", "周报", "周度跟踪", "周度量化信号", "跟踪周", "周跟踪", "月报", "日报",
                "月度跟踪", "市场追踪", "定期跟踪")
REPRO_TITLE = ("复现", "样本外", "因子失效", "因子衰减", "再检验")
# 定期报告里带「因子清单 / 因子表现监控」的 → factor_watch（有因子表，值得读；
# 张老师 2026-12-22 发的样板《高波动风格强势》就属此类，含 DFQ-2020 因子库清单表）
INV_WATCH = ("因子库", "因子清单", "因子列表", "因子表现", "因子跟踪", "因子监控",
             "因子暴露", "风格因子", "因子多空", "因子绩效")
# 标题直接说「因子表现/因子跟踪/因子暴露」的，就是因子表现监控类（如张老师样板
# 《高波动风格强势，短期反转因子表现突出》：无「周报」字样但通篇是因子表现表）
PERF_TITLE = ("因子表现", "因子跟踪", "因子监控", "因子绩效", "因子暴露", "因子多空", "因子拥挤")


def classify(title: str, abstract: str = "") -> tuple[str, str]:
    """返回 (hit_type, reason)。只看标题+摘要，标题权重更高（先判标题）。"""
    t = (title or "").lower()
    a = (abstract or "").lower()
    # 先把「定期跟踪/周报」从因子挖掘里摘出来（否则标题含「因子周报」会被判成挖掘）
    if not any(k in t for k in REPRO_TITLE):
        for kw in WEEKLY_TITLE:
            if kw in t:
                blob = t + " " + a
                for inv in INV_WATCH:
                    if inv in blob:
                        return "factor_watch", f"title:{kw}+{inv}"
                return "market_view", f"title:{kw}"
    # 无「周报」字样但标题点明因子表现/暴露的 → 同样是因子跟踪（样板研报即此类）
    if not any(k in t for k in REPRO_TITLE):
        for perf in PERF_TITLE:
            if perf in t:
                return "factor_watch", f"title:{perf}"
    for label, kws in RULES:
        for kw in kws:
            if kw in t:
                return label, f"title:{kw}"
    for label, kws in RULES:
        for kw in kws:
            if kw in a:
                return label, f"abstract:{kw}"
    return "other", "no-rule-hit"


FACTOR_CLASSES = ("factor_mining", "factor_repro", "factor_watch")


def is_factor_research(hit_type: str) -> bool:
    """可读因子类：挖掘 / 复现 / 跟踪（跟踪类含因子库清单表，如张老师发的样板研报）。"""
    return hit_type in FACTOR_CLASSES


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--dict", dest="dict_path", default="",
                    help="同时把 hit_type 写进 factor_dict.json（按 source_title+abstract 判定）")
    args = ap.parse_args()

    files = [RAW / "broker_candidates.json", RAW / "arxiv_candidates.json"]
    grand: Counter = Counter()
    for f in files:
        items = json.loads(f.read_text(encoding="utf-8"))
        c: Counter = Counter()
        for it in items:
            ht, why = classify(it.get("title", ""), it.get("abstract", ""))
            it["hit_type"] = ht
            it["hit_type_reason"] = why
            it["is_factor_research"] = is_factor_research(ht)
            c[ht] += 1
        grand.update(c)
        print(f"\n{f.name}: {len(items)} 条")
        for k, v in c.most_common():
            print(f"  {k:16s} {v:4d}")
        print(f"  因子类(factor_mining+repro): {c['factor_mining'] + c['factor_repro']}")
        if args.apply:
            f.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")

    if args.dict_path:
        dp = Path(args.dict_path)
        recs = json.loads(dp.read_text(encoding="utf-8"))
        # 候选池里已判过的，按 source_url 对齐（同一篇文献两处标签必须一致）
        pool_labels = {}
        for f in files:
            for it in json.loads(f.read_text(encoding="utf-8")):
                if it.get("hit_type"):
                    pool_labels[it.get("url", "")] = (it["hit_type"], it["hit_type_reason"])
                    pool_labels[it.get("arxiv_id", "")] = (it["hit_type"], it["hit_type_reason"])
        dc: Counter = Counter()
        drift = []
        for r in recs:
            url = r.get("source_url") or ""
            hit = pool_labels.get(url)
            if hit is None:
                # arxiv 版本号可能不同：按 abs/<id> 前缀再试一次
                m = re.search(r"arxiv\.org/abs/([\d.]+)", url)
                if m:
                    for k, v in pool_labels.items():
                        if k.startswith(m.group(1)):
                            hit = v
                            break
            if hit is None:
                hit = classify(r.get("source_title", ""), r.get("abstract", ""))
            else:
                self_ht, _ = classify(r.get("source_title", ""), r.get("abstract", ""))
                if self_ht != hit[0]:
                    drift.append((r.get("factor_name"), hit[0], self_ht))
            r["hit_type"] = hit[0]
            r["hit_type_reason"] = hit[1]
            r["is_factor_research"] = is_factor_research(hit[0])
            dc[hit[0]] += 1
        print(f"\nfactor_dict.json: {len(recs)} 条")
        for k, v in dc.most_common():
            print(f"  {k:16s} {v:4d}")
        print(f"  因子类(factor_mining+repro): {dc['factor_mining'] + dc['factor_repro']}")
        if drift:
            print(f"  [note] 候选池标签与字典自判不一致 {len(drift)} 条（以候选池为准）:", drift[:5])
        if args.apply:
            with dp.open("w", encoding="utf-8", newline="\n") as fh:
                fh.write(json.dumps(recs, ensure_ascii=False, indent=1) + "\n")
            print("wrote", dp)
        grand.update(dc)

    print("\n合计:", dict(grand))
    if args.report:
        out = RAW / "hit_type_report.md"
        lines = ["# 文献命中类型分布（classify_hit_type.py）", "", "| 类型 | 条数 |", "|---|---|"]
        lines += [f"| {k} | {v} |" for k, v in grand.most_common()]
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print("wrote", out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
