## lex_range_position

- **分类**：特色因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`2ee42b61d116caab` ｜ **冻结**：2026-12-23T07:08:35Z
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

**冻结文件**：`factors/lex_range_position.json` ｜ **记录 sha**：`365440fe4fd4dbfa`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

