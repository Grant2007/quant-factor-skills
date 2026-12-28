# 候选论文自动排序（auto_triage.py）

- 输入：38 篇；输出：27 篇（分数降序）；过滤：仅 factor_mining / factor_repro
- 说明：分数只表示**含可提取因子清单的概率**，不代表论文质量。
- hit_type 由 classify_hit_type.py 判定（因子挖掘 / 复现 / 观市 / 方法 / 宏观行业）。

| # | 分 | arXiv | hit_type | 标题 | 命中 |
|---|---|---|---|---|---|
| 1 | 32 | `2612.23417v1` | factor_mining | LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock R | +4×1:csi 300, +2×3:factor, +2×2:factors, +2×3:predict |
| 2 | 31 | `2304.04676v2` | factor_mining | Adjust factor with volatility model using MAXFLAT low-pass filter and  | +6×2:a share, +4×1:csi 300, +3×1:csi 500, +2×3:factor |
| 3 | 28 | `2606.12843v2` | factor_mining | Interpretable Factor Decomposition for Decision Intelligence in Large- | +6×2:a-share, +2×3:factor, +2×3:predict, +2×1:cross-section |
| 4 | 27 | `2607.20168v1` | factor_repro | Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a V | +6×1:a-share, +4×1:characteristic, +4×1:characteristics, +3×1:anomalies |
| 5 | 24 | `2501.08668v1` | factor_mining | Empirical Study on the Factors Influencing Stock Market Volatility in  | +6×2:chinese stock market, +2×2:factor, +2×1:factors, +2×3:ic  |
| 6 | 20 | `2610.01213v2` | factor_mining | From language-model stock rankings to testable economic rules: A compu | +3×1:csi 500, +4×1:characteristic, +4×1:characteristics, +2×1:factor |
| 7 | 20 | `2612.23917v1` | factor_mining | IG-FM: Imputation-Guided Flow Matching for Multivariate Time-Series Ge | +6×1:a share, +2×2:factor, +2×1:factors, +2×3:predict |
| 8 | 16 | `1511.01824v1` | factor_mining | Positive skewness, anti-leverage, reverse volatility asymmetry, and sh | +6×1:chinese stock market, +3×3:anomalies, +1×1:panel |
| 9 | 16 | `2112.03170v1` | factor_mining | A revised comparison between FF five-factor model and three-factor mod | +6×1:a-share, +2×3:factor, +2×2:factors |
| 10 | 16 | `2305.10693v1` | factor_mining | Gated Deeper Models are Effective Factor Learners | +2×3:factor, +2×3:factors, +2×2:predict |
| 11 | 16 | `2501.07274v4` | factor_mining | Mining Intraday Risk Factor Collections via Hierarchical Reinforcement | +4×1:csi 300, +2×3:factor, +2×3:factors, +2×1:predict |
| 12 | 16 | `2612.22609v1` | factor_mining | Learning Deep Sufficient Representation with Privacy Guarantee | +6×1:a share, +2×1:factor, +2×1:factors, +2×3:ic  |
| 13 | 16 | `2612.40343v1` | factor_mining | MOSAIC: Multi-task Orchestration via Sparse Atomic Interpolated Contro | +6×1:a share, +2×1:factor, +2×1:factors, +2×3:ic  |
| 14 | 15 | `2612.30212v1` | factor_mining | UniHand2Rob: Contact-Guided Cross-Morphology Latent Space for Unified  | +6×1:a share, +2×2:factor, +2×3:ic , -1×1:dataset |
| 15 | 14 | `2612.33618v1` | factor_mining | Beyond Correctness: Measuring Reasoning Diversity in Large Language Mo | +6×1:a share, +2×1:factor, +2×3:ic  |
| 16 | 13 | `2510.12183v1` | factor_repro | L2-relaxation for Economic Prediction | +2×1:factor, +2×3:predict, +2×2:ic , +1×1:panel |
| 17 | 12 | `2612.29153v1` | factor_mining | Growing in the Right Coordinates: Schur-Gated Function-Preserving Netw | +6×1:a share, +2×1:factor, +2×1:predict, +2×1:ic  |
| 18 | 12 | `2612.29695v1` | factor_mining | When Does a Charge Move Cargo? A Control-Based Framework for Demurrage | +6×1:a share, +2×1:factor, +2×1:factors, +2×1:ic  |
| 19 | 11 | `2604.19107v1` | factor_mining | Structural Dynamics of G5 Stock Markets During Exogenous Shocks: A Ran | +2×1:factor, +2×1:factors, +2×1:predict, +2×2:ic  |
| 20 | 10 | `2612.23822v1` | factor_mining | Warrant: The Wearable as Judge for Depth-Based Stress and Craving Sens | +6×1:a share, +2×1:factor, +2×1:predict |
| 21 | 8 | `1703.01369v1` | factor_mining | Collective Learning in China's Regional Economic Development | +2×1:factor, +2×3:ic  |
| 22 | 8 | `2612.31443v1` | factor_mining | Policy-Constrained Query Placement at the Edge: A Catalog Architecture | +6×1:a share, +2×1:factor |
| 23 | 8 | `2612.33029v1` | factor_mining | ShiftBench: Why the Type of Shift Matters in Continual Reinforcement L | +6×1:a share, +2×1:factor, +2×2:ic , -4:method/(transformer|gnn|graph neu |
| 24 | 8 | `2612.34801v1` | factor_mining | Everyone Learns, No One Experiments: Free-Riding in Collaborative Data | +6×1:a share, +2×1:factor |
| 25 | 6 | `2612.31185v1` | factor_mining | Hidden Transform Reuse as a Risk Factor for Multi-Exposure Face Templa | +6×1:a share, +2×1:factor, -1×2:dataset |
| 26 | 5 | `2308.00702v1` | factor_mining | An Empirical Study on the Holiday Effect of China's Time-Honored Compa | +3×1:anomalies, +2×1:ic  |
| 27 | 2 | `2007.09043v2` | factor_mining | Estimation of time-varying kernel densities and chronology of the impa | +2×1:factor |
