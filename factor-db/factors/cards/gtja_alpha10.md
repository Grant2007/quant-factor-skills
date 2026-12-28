## gtja_alpha10

- **分类**：技术/波动与价格 ｜ **方向**：negative ｜ **频率**：日频 ｜ **市场**：A股
- **版本**：gtja191_alpha ｜ **指纹**：`d40537efd9547742` ｜ **冻结**：2026-12-28T15:51:44Z
- **状态**：qualified_candidate ｜ **dict_tier**：candidate ｜ **复核优先级**：P1 ｜ **得分**：91.0

**投资逻辑**：当日收益为负时用 20 日收益波动率的平方、为正时用收盘价平方，取 5 日最大值后横截面排序：近期下跌且波动大的股票被排在高位（本身为负向因子）。

**定义**：RANK(MAX(IF(RETURN < 0, STD(RETURN, 20) * STD(RETURN, 20), CLOSE * CLOSE), 5))

**公式**

```
RANK(MAX(IF(RETURN < 0, STD(RETURN, 20) * STD(RETURN, 20), CLOSE * CLOSE), 5))
```

- 标准化（ASCII）：`RANK(MAX(IF(RETURN < 0, STD(RETURN, 20) * STD(RETURN, 20), CLOSE * CLOSE), 5))`（ok，面板可得：True）

- 字段：close

- 原始式：`RANK(MAX(IF(RETURN < 0, STD(RETURN, 20) * STD(RETURN, 20), CLOSE * CLOSE), 5))`
- 出处：Alpha191 公式表（alpha10）

**变量**

| 符号 | 含义 | 窗口/滞后 |
|---|---|---|
| RETURN | 日收益 | - |
| CLOSE | 收盘价 | - |

**数据需求**：A股日频价量（开高低收/成交量/成交额）

**自报指标出处**：batch_run_34_gtja（20 日口径，本地独立重算）: rank_ic=0.045377, t=8.3583, net_annual=0.021942, coverage=0.993895

**血缘**：公开因子库《国泰君安《Alpha191：短周期价量特征 191 个选股因子》/ 开源复现 wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191》（国泰君安证券金融工程团队，metadata） ← `add_dict_factors.py` ｜ https://github.com/wpwpwpwpwpwpwpwpwp/Alpha-101-GTJA-191

**冻结文件**：`factors/gtja_alpha10.json` ｜ **记录 sha**：`eb922c8faee79102`

**待解决**：
- 公式来源为国泰君安 Alpha191 公开研报，本地按公开开源实现复现（秩相关核对 1.0000）

