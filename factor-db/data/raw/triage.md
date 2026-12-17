# 候选论文自动排序（auto_triage.py）

- 输入：27 篇；输出：前 27 篇（分数降序）
- 说明：分数只表示**含可提取因子清单的概率**，不代表论文质量。

| # | 分 | arXiv | 标题 | 命中 |
|---|---|---|---|---|
| 1 | 33 | `2104.12484v1` | Constructing long-short stock portfolio with a new listwise learn-to-r | +6×1:a-share, +6×1:china a-share, +2×3:factor, +2×2:factors |
| 2 | 32 | `2612.23417v1` | LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock R | +4×1:csi 300, +2×3:factor, +2×2:factors, +2×3:predict |
| 3 | 31 | `2304.04676v2` | Adjust factor with volatility model using MAXFLAT low-pass filter and  | +6×2:a share, +4×1:csi 300, +3×1:csi 500, +2×3:factor |
| 4 | 28 | `2606.12843v2` | Interpretable Factor Decomposition for Decision Intelligence in Large- | +6×2:a-share, +2×3:factor, +2×3:predict, +2×1:cross-section |
| 5 | 27 | `2607.20168v1` | Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a V | +6×1:a-share, +4×1:characteristic, +4×1:characteristics, +3×1:anomalies |
| 6 | 24 | `2501.08668v1` | Empirical Study on the Factors Influencing Stock Market Volatility in  | +6×2:chinese stock market, +2×2:factor, +2×1:factors, +2×3:ic  |
| 7 | 24 | `2606.10297v2` | Decomposing Firm-Level Crisis Responses from Incomplete Market Signals | +6×1:a-share, +4×1:csi 300, +2×3:predict, +2×1:cross-section |
| 8 | 20 | `2610.01213v2` | From language-model stock rankings to testable economic rules: A compu | +3×1:csi 500, +4×1:characteristic, +4×1:characteristics, +2×1:factor |
| 9 | 20 | `2612.23917v1` | IG-FM: Imputation-Guided Flow Matching for Multivariate Time-Series Ge | +6×1:a share, +2×2:factor, +2×1:factors, +2×3:predict |
| 10 | 18 | `2510.21147v1` | Hierarchical AI Multi-Agent Fundamental Investing: Evidence from China | +6×2:a-share, +4×1:csi 300, +2×1:factor, +2×2:ic  |
| 11 | 16 | `1511.01824v1` | Positive skewness, anti-leverage, reverse volatility asymmetry, and sh | +6×1:chinese stock market, +3×3:anomalies, +1×1:panel |
| 12 | 16 | `2112.03170v1` | A revised comparison between FF five-factor model and three-factor mod | +6×1:a-share, +2×3:factor, +2×2:factors |
| 13 | 16 | `2305.10693v1` | Gated Deeper Models are Effective Factor Learners | +2×3:factor, +2×3:factors, +2×2:predict |
| 14 | 16 | `2501.07274v4` | Mining Intraday Risk Factor Collections via Hierarchical Reinforcement | +4×1:csi 300, +2×3:factor, +2×3:factors, +2×1:predict |
| 15 | 16 | `2612.22609v1` | Learning Deep Sufficient Representation with Privacy Guarantee | +6×1:a share, +2×1:factor, +2×1:factors, +2×3:ic  |
| 16 | 13 | `2510.12183v1` | L2-relaxation for Economic Prediction | +2×1:factor, +2×3:predict, +2×2:ic , +1×1:panel |
| 17 | 12 | `2612.25869v1` | FinDO: A Point-in-Time Financial Decision Ontology for Quantitative Re | +6×1:a share, +2×2:factor, +2×1:ic  |
| 18 | 11 | `2602.11918v1` | MEME: Modeling the Evolutionary Modes of Financial Markets | +3×1:anomalies, +2×1:predict, +2×3:ic  |
| 19 | 11 | `2604.19107v1` | Structural Dynamics of G5 Stock Markets During Exogenous Shocks: A Ran | +2×1:factor, +2×1:factors, +2×1:predict, +2×2:ic  |
| 20 | 11 | `2607.23682v1` | Extreme Volatility Warning under Label Scarcity via Multi-Source Anoma | +3×3:anomaly, +2×1:ic  |
| 21 | 10 | `2612.23822v1` | Warrant: The Wearable as Judge for Depth-Based Stress and Craving Sens | +6×1:a share, +2×1:factor, +2×1:predict |
| 22 | 8 | `1703.01369v1` | Collective Learning in China's Regional Economic Development | +2×1:factor, +2×3:ic  |
| 23 | 8 | `2307.08649v1` | Joint Latent Topic Discovery and Expectation Modeling for Financial Ma | +4×1:csi 300, +2×1:predict, +2×1:ic  |
| 24 | 5 | `2308.00702v1` | An Empirical Study on the Holiday Effect of China's Time-Honored Compa | +3×1:anomalies, +2×1:ic  |
| 25 | 4 | `2407.01896v1` | LogEval: A Comprehensive Benchmark Suite for Large Language Models In  | +3×2:anomaly, -1×2:benchmark suite |
| 26 | 2 | `2007.09043v2` | Estimation of time-varying kernel densities and chronology of the impa | +2×1:factor |
| 27 | 1 | `1802.01143v1` | The Power of Trading Polarity: Evidence from China Stock Market Crash | +2×1:cross-section, -1×1:dataset |
