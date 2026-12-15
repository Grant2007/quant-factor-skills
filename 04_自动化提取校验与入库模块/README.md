# 模块 04：自动化提取、校验与入库模块

## 1. 模块定位
承担整个工作流中确定性、重复性的工程处理，最大限度降低 AI 阅读全文的 Token 消耗，并把住“不合格不入库、重复不入库”的工程闸门。

## 2. 交付文件
- `key_page_extractor.py`：计算 PDF SHA-256 指纹，按公式/IC/样本关键词定位 Top-K 关键页喂给 AI。
- `factor_validator.py`：对照 `factor_schema.json` 执行结构校验与硬门槛拦截（无公式/缺 IC/高频逐笔因子直接拦截），输出 `needs_human_review` 队列。
- `factor_store.py`：SQLite 持久化引擎，实现“名称+标准化公式”完全重复跳过、核心变量 Jaccard 变体识别、`exploration_memory` 失败经验记忆及 CSV 导出。

## 3. 使用示例
```bash
# 1. 提取 PDF 关键页
python3 key_page_extractor.py --input paper.pdf --output key_pages.json --top-k 8

# 2. 校验因子 JSON
python3 factor_validator.py --input extracted.json --schema ../03_评分体系与标准规范模块/factor_schema.json

# 3. 查经验记忆 -> 入库 -> 导出 CSV
python3 factor_store.py --db data/candidate_factors.db --query-memory
python3 factor_store.py --db data/candidate_factors.db --insert extracted.json --export-csv factor_dict_export.csv
```
