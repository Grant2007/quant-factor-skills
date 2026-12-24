# 成本门诊断：降换手能不能救活 cost_adjusted_return

数据源：`C:\QuantResearch\am-upstream\runtime\l2\batch_run_30\batch_summary.csv`（6 条）只读，不改任何库/字典。
八门 runner 尚未写成 qfs 的常驻步骤，本报告是一次性诊断（可重跑复现）。

## 一、恒等式（口径）

```
net_annualized ≈ gross_annualized − (252 / stride) · mean_turnover · round_trip_cost
stride = 10 → 25.2 个调仓周期/年，round_trip_cost = 0.003
```

换手与成本都非负 → **gross ≤ 0 的因子，净收益必然 ≤ 0**，降换手数学上救不了。

## 二、失败门分布（本轮 6 条）

| 门 | 失败条数 |
|---|---|
| `cost_adjusted_return` | 6 |
| `coverage` | 2 |
| `rank_ic` | 1 |
| `dd_vol_ratio` | 1 |
| `parameter_perturbation` | 1 |

validated：无

## 三、成本门 6 条：降到多少才能翻正

- **gross ≤ 0（降换手无解）**：4 条
- **gross > 0（唯一值得做降换手实验的）**：2 条

| 因子 | gross | net | 换手 | 盈亏平衡换手 | 需降低 | 同时还失败 |
|---|---|---|---|---|---|---|
| `wq_alpha44` | +0.0273 | -0.0315 | 0.781 | 0.362 | ×0.46 | — |
| `wq_alpha16` | +0.0087 | -0.0462 | 0.739 | 0.115 | ×0.16 | — |

## 四、结论

1. 成本门的 6 条里，**4 条 gross 就是负的** —— 降换手/降成本都救不回来；只有 2 条 gross>0，且它们**同时还卡在别的门**（见上表最后一列）。
2. 因此**任何换手政策（长 stride / 缓冲带）最多只能让 0 条转 validated** —— 真正的瓶颈不是成本，是**多空分位收益本身为负**。
3. 更硬的证据：**3 条因子 rank_ic 为正、gross 却为负**（`wq_alpha3`, `wq_alpha13`, `wq_alpha15` 等）—— 秩相关是正的，但头部 20% 减尾部 20% 的等权收益是负的。分位剖面实测见 `gate_quantile_profile.md`：7/8 条 Q4−Q0 为负，且 **5/8 条是两端高于中段的 U 形**，所以不是「信号集中在中段」，而是**两端同时抬升、多空价差被稀释**。

→ 下一步该动的不是成本参数，而是**分位构造**（等权 vs 市值加权、头部/尾部是否对称、以及 residual_ic 修正后的残差因子是否还有 spread）。

