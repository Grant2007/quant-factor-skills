# 模块 03：评分体系与标准规范模块

## 1. 模块定位
将评价标准从主观描述升级为**参数化、可解释、可调整**的配置文件与评分引擎，确保重心落在因子本身质量，同时规范标准化输出字段。

## 2. 交付文件
- `scoring_config.yaml`：权重与路由配置（可复现与复用 60% + 因子内在质量与生态 40%）。
- `rankings_cache.json`：本地静态高校学科 3 年排名轨迹、量化人才密度与券商金工梯队缓存。
- `factor_schema.json`：标准化因子 JSON Schema（18+ 必填字段，含多版本公式、`hypothesis_tag`、多重检验与周期/容量评估）。
- `factor_scorer.py`：可配置评分器脚本。

## 3. 使用示例
```bash
python3 factor_scorer.py --input candidates.json --config scoring_config.yaml --cache rankings_cache.json --output scored.json
```
- 缺失机构或部分指标时不打 0 分误杀，自动触发 `insufficient_evidence` 按已核实权重归一化。
