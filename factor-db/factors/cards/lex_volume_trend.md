## lex_volume_trend

- **分类**：流动性因子 ｜ **方向**：positive ｜ **频率**：日频 ｜ **市场**：跨市场含A股
- **版本**：paper_definition ｜ **指纹**：`931fd7bf97f91f9e` ｜ **冻结**：2026-12-25T01:46:43Z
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

**冻结文件**：`factors/lex_volume_trend.json` ｜ **记录 sha**：`579c823855e97a86`

**待解决**：
- 论文未报告单个描述符的单因子IC（Table 2 为 LEXICON 模型层）；本记录按 Table 5 的确定性可观测量 φ_f 记录，未含语言锚 embedding 部分

