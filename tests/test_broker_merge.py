# -*- coding: utf-8 -*-
"""抓取环节的「滚动窗口」护栏测试。

背景：慧博「金融工程」分类页是滚动窗口（实测只 11 页 / 200 条 ≈ 5 周），
`arxiv_search.py` 的查询也只是「最新 N 条」。两个脚本原本都是**全量覆盖**写盘，
所以每次重跑都会冲掉窗口外还留着的旧线索，以及 `broker_enrich.py` 花请求
补出来的 `abstract_long` / `author` / `pages` / `em_pdf`。
"""
import importlib.util
from pathlib import Path

QFS = Path(__file__).resolve().parents[1]
SCRIPT = QFS / "factor-db" / "scripts" / "broker_search.py"


def _load():
    spec = importlib.util.spec_from_file_location("broker_search_under_test", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_merge_keeps_old_enriched_fields():
    """旧记录里 enrich 补出来的字段，不能被本次的空值覆盖掉。"""
    mod = _load()
    existing = [{"url": "u1", "title": "旧标题", "date": "2026-11-01", "org": "A",
                 "abstract": "旧摘要", "abstract_long": "enrich 补的长摘要",
                 "em_pdf": "https://pdf.dfcfw.com/pdf/H3_x_1.pdf"}]
    picked = [{"url": "u1", "title": "新标题", "date": "2026-12-20", "org": "A",
               "abstract": "新摘要", "abstract_long": "", "em_pdf": "",
               "match_score": 0.0}]
    out = mod.merge_existing(picked, existing)
    assert len(out) == 1
    r = out[0]
    assert r["abstract_long"] == "enrich 补的长摘要"   # 旧值保留
    assert r["em_pdf"].endswith("_1.pdf")             # 旧值保留
    assert r["title"] == "新标题"                      # 非空新值覆盖
    assert r["date"] == "2026-12-20"


def test_merge_keeps_old_entries_outside_window():
    """本轮滚动窗口没抓到的旧条，不能丢。"""
    mod = _load()
    existing = [{"url": "old", "title": "窗口外", "date": "2026-10-01"}]
    picked = [{"url": "new", "title": "本轮的", "date": "2026-12-20"}]
    out = mod.merge_existing(picked, existing)
    assert {x["url"] for x in out} == {"old", "new"}
    assert [x["url"] for x in out] == ["new", "old"]   # 按日期倒序


def test_merge_is_idempotent():
    """同一次抓取重复跑，结果不变（不会长出重复条目）。"""
    mod = _load()
    existing = [{"url": "u1", "title": "T", "date": "2026-12-01"}]
    once = mod.merge_existing([{"url": "u1", "title": "T", "date": "2026-12-01"}], existing)
    twice = mod.merge_existing([{"url": "u1", "title": "T", "date": "2026-12-01"}], once)
    assert once == twice
    assert len(once) == 1
