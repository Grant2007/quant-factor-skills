💡 快速上手
AgentMatrix提交目录编译器与验证报告
分享
编辑
AgentMatrix提交目录编译器与验证报告
AgentMatrix 提交目录编译器与验证报告
版本：factor-ops 0.6.0 · 提交 ﻿c1046d3﻿　｜　范围
：只做格式适配与计算保真，不做因子有效性判断
仓库：Hanming-C/factor-ops　｜　目标端：﻿submissions/<name>/﻿
三文件契约
目标仓库状态：正文未被直接改动；已通过个人 fork 提交 PR #148（Open，1 个文件 +38/−14）
一、结论
1.
编译器做完了，并且已经推到自己的仓库：﻿src/factor_ops/target_agentmatrix.py﻿ + 三个工具（﻿compile_agentmatrix.py﻿、﻿verify_agentmatrix_bundles.py﻿、﻿agentmatrix_sync.py﻿），80 个测试全绿。
2.
用本库 87 条字典实跑：21 条编译成提交三文件（15 条在对方 demo 面板上算得出值，6 条缺 ﻿turnover_rate﻿ / ﻿index_returns﻿），其余 66 条逐条给出阻断原因，没有一条被"猜"过去。
3.
21 条产物全部通过格式与计算验证：﻿spec.json﻿ 能被对方的 ﻿FactorResearchSpec﻿ 直接构造、﻿factor.py﻿ 自包含、单测逐文件通过；在沪深300 真实面板（536,302 行）上与引擎逐点一致——最大绝对误差 0.0，缺失掩码 0 处不符。
4.
注意"有表达式"不等于"已经 OK"：87 条里有表达式的 62 条，目前能自动翻成对方标准格式的是 21 条；剩下 41 条不是格式问题，而是缺数据（22）、模型型（7）、非单因子写法（5）、窗口/写法待确认（4）、字段名写错（3）——第 十、十一节逐条列清该谁补什么。
5.
发现目标侧三个摩擦点（不改对方代码，只记录）：其 CI 脚本 ﻿summarize_factor_frame﻿ 导入失败、demo 面板只有 60 个交易日、demo 面板没有换手率与基准收益。
6.
已 fork 并提交 PR：修复上述三处，PR #148 已开（只改 ﻿scripts/ci_factor_validate.py﻿，1 文件 +38/−14）；组织仓库里没有我们的分支，改动只在个人 fork 上。
二、目标端到底怎么读（这是编译器的全部依据）
证据
规则
﻿submissions/README.md﻿
一个因子一个目录，三个文件必须有：﻿factor.py﻿、﻿spec.json﻿、﻿test_factor.py﻿
﻿scripts/ci_factor_validate.py﻿
﻿set(required_fields) <= set(panel.columns)﻿，不满足即 ﻿field_mapping_match failed﻿
同上
现造 demo 面板：60 交易日 × 8 只，seed=42，只有 date/code/open/high/low/close/volume/amount
同上
﻿importlib﻿ 载入 ﻿factor.py﻿ 后调 ﻿compute(panel)﻿，结果按 ﻿panel.index﻿ 拼帧
﻿contracts/factor_research.py﻿
﻿spec.json﻿ 字段集合 = ﻿FactorResearchSpec﻿ 的 18 个字段
其 CI 调用
按文件 ﻿pytest <dir>/test_factor.py﻿（同目录同名文件会 import mismatch）
三条由此推出的硬约束，编译器自己保证：
●
字段落底：﻿required_fields﻿ 只写面板真实存在的列——﻿returns → close﻿、﻿vwap → amount + volume﻿、﻿turn → turnover_rate﻿、﻿index_returns → index_returns﻿。派生字段写进 ﻿required_fields﻿ 会被对方判成缺字段。
●
自包含：﻿factor.py﻿ 只 import ﻿numpy﻿ / ﻿pandas﻿ / ﻿math﻿，不反向 import ﻿factor_ops﻿。
●
可单跑：﻿test_factor.py﻿ 自带确定性面板（320 交易日、两只股票、无随机数），不依赖外部数据文件。
三、编译流程
​
﻿spec.json﻿ 里 ﻿formula﻿ 只给人读，不参与计算；我们自己的可追溯信息放在 ﻿metadata﻿：﻿origin_factor_id﻿、﻿calc_expr﻿、﻿windows﻿、﻿functions﻿、﻿source_fields﻿、生成器版本。
四、编译结果（本库 87 条字典）
状态
条数
含义
﻿COMPILED﻿
15
三文件齐备，且能在对方 demo 面板上算出值
﻿COMPILED_DEMO_BLOCKED﻿
6
三文件齐备，但依赖 demo 面板没有的 ﻿turnover_rate﻿ / ﻿index_returns﻿
﻿BLOCKED_DATA﻿
22
字段已登记，但本库参考面板与目标 demo 都没有数据
﻿BLOCKED_EMPTY﻿
25
字典没有计算表达式
﻿BLOCKED_OP﻿
7
模型/流程型（﻿dl_predict﻿、﻿sde_vol﻿、﻿fama_macbeth﻿ 等），不该进算子库
﻿BLOCKED_SYNTAX﻿
5
不是单因子表达式（赋值、中文说明、非法运算符）
﻿BLOCKED_FIELD﻿
3
含未登记字段（﻿factor_returns﻿、﻿consensus_np_q﻿ 等）
﻿BLOCKED_WINDOW﻿
4
窗口没给或写法不认（﻿stddev(eps_est)﻿、﻿delay(x, report=1)﻿ 一类，回原文确认，不猜）
合计
87
21 条产物写入 ﻿build/agentmatrix_bundles/﻿
五、21 条产物的验证结果
七项检查，逐条落 ﻿verify_report.json﻿：
检查
结果
﻿spec_schema﻿ 能被 ﻿FactorResearchSpec(**spec)﻿ 构造、无未知键
21/21 通过
﻿isolation﻿ 导入仅 ﻿__future__/math/numpy/pandas﻿
21/21 通过
﻿unit_tests﻿ 逐文件 pytest
21/21 通过（各 7 个用例 + 黄金值 subtests）
﻿parity﻿ 真实面板 vs 引擎（主键 + 缺失掩码 + 数值）
21/21 通过，﻿max_abs_diff = 0.0﻿，﻿mask_mismatch = 0﻿
﻿demo_panel﻿ 对方 60×8 OHLCV 面板
10 通过；5 历史不足；6 缺字段
﻿target_ci﻿ 直接调对方 ﻿validate_submission﻿
15 条 ﻿target_error﻿（对方缺 ﻿summarize_factor_frame﻿）；6 条 ﻿failed﻿（field_mapping_match）
逐因子
目录
因子 ID
demo 面板
单测
一致性（有效点）
amihud_20
HM:AMIHUD_20
通过（320 点）
通过
0.0（530,302）
amplitude_20
HM:AMPLITUDE_20
通过（320）
通过
0.0（530,302）
beta_252
HM:BETA_252
缺 index_returns
通过
0.0（460,702）
intraday_rev_20
HM:INTRADAY_REV_20
通过（328）
通过
0.0（530,602）
ivol_60_mkt
HM:IVOL_60_MKT
缺 index_returns
通过
0.0（500,602）
kplus_20
HM:KPLUS_20
通过（320）
通过
0.0（530,302）
maxret_20
HM:MAXRET_20
通过（320）
通过
0.0（530,302）
mom_12_1
HM:MOM_12_1
历史不足
通过
0.0（460,702）
mom_24_1
HM:长期动量 MOM_24_1
历史不足
通过
0.0（385,102）
mom_6_1
HM:MOM_6_1
历史不足
通过
0.0（498,502）
nret_20
HM:NRET_20
通过（320）
通过
0.0（530,302）
pead_21
HM:PEAD_21
缺 index_returns
通过
0.0（530,002）
plus_20
HM:PLUS_20
通过（320）
通过
0.0（530,302）
rev_1m
HM:REV_1M
通过（312）
通过
0.0（530,002）
rev_3m
HM:REV_3M
历史不足
通过
0.0（517,402）
shadow_ratio_20
HM:SHADOW_RATIO_20
通过（328）
通过
0.0（530,602）
turnover_20
HM:TURNOVER_20
缺 turnover_rate
通过
0.0（526,756）
turnover_change
HM:TURNOVER_CHANGE
缺 turnover_rate
通过
0.0（457,852）
turnover_vol_60
HM:TURNOVER_VOL_60
缺 turnover_rate
通过
0.0（514,876）
vol_20
HM:VOL_20
通过（320）
通过
0.0（530,302）
vol_60
HM:VOL_60
历史不足
通过
0.0（518,302）
「历史不足」是 demo 面板只有 60 个交易日导致的：窗口 ≥ 60 的因子整段落在预热期。这不是实现错误——同样这些因子在真实面板上有 38.5 万–51.8 万个有效点。
六、目标侧三个摩擦点（只记录，不改）
1.
﻿summarize_factor_frame﻿ 不存在：﻿scripts/ci_factor_validate.py﻿ 从 ﻿research_core.factor_lab.evaluation﻿ 导入该名字会抛 ﻿ImportError﻿，其自身 CI 脚本在这一步中断。我们的验证器因此把「demo 面板执行」与「真实面板一致性」分开跑，不依赖这段是否修好。
2.
demo 面板只有 60 个交易日：252 / 504 日窗口的因子永远算不出值，CI 会显示 ﻿coverage_ratio = 0﻿，容易被误读成"实现有 bug"。建议把 demo 面板扩到 ≥ 320 个交易日（我们的确定性测试面板就是 320 天）。
3.
demo 面板没有 ﻿turnover_rate﻿ / ﻿index_returns﻿：换手率与基准相关因子（本库 6 条）在 demo 上无法验证。要在对方跑通，需其 demo 面板补这两列，否则只能按 ﻿COMPILED_DEMO_BLOCKED﻿ 交付。
七、命令与产物
产物：﻿build/agentmatrix_bundles/<slug>/{factor.py,spec.json,test_factor.py,manifest.json}﻿、﻿compile_report.{json,csv}﻿、﻿verify_report.json﻿。﻿build/﻿ 在 ﻿.gitignore﻿ 内，不入库；测试 56 → 68。
八、没做的事（明确边界）
●
没有向目标仓库提交任何东西：没建分支、没推提交、没开 PR，其工作区与 HEAD 保持原样。
●
没有做因子有效性验证（IC/ICIR/成本/样本外）——本轮只回答"这个公式被对方读懂后算出来是不是同一个数"。
●
没有为了让产物通过而改算子语义：缺字段、缺算子、窗口未绑定一律阻断并留原因。
九、新因子自动入库之后：增量同步（已做成自动）
以后字典里还会持续进带公式的新因子（人工收的、研报抓的、复现过的）。这一环不再是人工操作，
而是一条命令 + 一个每日定时任务：﻿tools/agentmatrix_sync.py﻿（新增于 0.6.0）。
三个关键设计
设计
为什么
指纹增量 + 幂等
新因子只编新的；第二次跑 0 产物、0 重编，不会把已有产物搅乱
库侧补齐自动转产物
阻断项每轮重新判定：算子登记好、数据接进来之后，不需要改字典，下一次同步自动把「上次被挡」的因子写成产物
不静默删除、不自动合并
字典里消失的标 ﻿RETIRED﻿（产物与目录名保留，别人不许复用）；同一表达式多个 ID 只报告不合并——这两件事必须由人决定
实测（本库 87 条 + 模拟未来入库）
场景
结果
首次全量
﻿NEW 87﻿，写出 21 个产物，待办：算子 7 / 字段 3 / 数据 23 / 定义 33
同一字典再跑
﻿UNCHANGED 87﻿，写出 0，产物哈希不变
字典追加 5 条（4 新增 + 1 改公式 + 含 1 组重复）
新目录 23 个，重复检测命中 2 组
再跑同一份
﻿UNCHANGED 91﻿，写出 0
只改 1 条表达式、并把 1 条从缺字段改成窗口未绑定
﻿CHANGED 2﻿，只重写 1 个产物，待办随之从 fields 转到 definitions
两个 ID 撞同一目录名
先到者占 ﻿vol_20﻿，后到者 ﻿vol_20_ad83c6﻿，且稳定不复用
端到端（含验证与导出）
21 个 READY 导出成 ﻿submissions/<slug>/{factor.py,spec.json,test_factor.py}﻿ 干净树
定时任务（已建，周频）
项
值
任务名
每周一 AgentMatrix 提交目录增量同步（﻿0ba3a21a1531﻿）
时间
每周一 10:00（Asia/Shanghai），下次 2026-12-21 10:00
为什么是 10:00
因子收取本身是周频（周一 09:00 高校论文、09:30 券商研报），10:00 在两者落库之后跑，避免与当天入库抢时间
工作目录
﻿~/Desktop/quant_research﻿，随带 ﻿factor-operator-library﻿ skill
汇报规则
有新增/变更/待办变化 → 简报；全 UNCHANGED → 一句话；验证 failed → 立即报失败因子与首个失败点
禁区
不改对方仓库、不推任何远端、不启动有效性验证、不为通过而放宽容差
以后每进一批新因子，你会在收件箱直接看到「新增了哪些、哪些 READY、卡在哪一类待办」。
十、有表达式 ≠ 已经 OK（87 条的真实分布）
这是最容易误读的一点，所以单独列清楚。
条数
说明
字典里根本没写计算公式
25
只有中文说明，没有可计算的式子（﻿BLOCKED_EMPTY﻿）
有表达式
62
下面再分
├─ 已翻成对方标准格式
21
15 条对方现有测试数据就能算出值；6 条格式合规但缺 ﻿turnover_rate﻿ / ﻿index_returns﻿
└─ 有表达式但翻不过去
41
缺数据 22 · 模型型 7 · 非单因子写法 5 · 窗口/写法待确认 4 · 字段名写错 3
结论：有表达式的 62 条里，现在能自动翻的是 21 条（约三分之一）。
卡住的 41 条不是格式问题，
是「料不够」：数据没有、公式本身不完整、或者压根不是单因子公式。
十一、卡在哪、该谁补
1）我们自己先要修的 7 条（不用等任何人）
因子
现在的写法
问题
怎么改
﻿HM:SUE﻿
﻿(np_q - consensus_np_q) / stddev(surprise, n)﻿
把窗口占位符 ﻿n﻿ 写成了字段名
回原文定窗口（如 8 个季度），并把时间轴写成报告期
﻿HM:INDUSTRY_MOM_12_1﻿
﻿mom_12_1 - industry_mean(mom_12_1, industry)﻿
把另一个因子的名字当符号用了
展开成 ﻿delay(close, 21) / delay(close, 252) - 1﻿
﻿HM:IVOL_60﻿
﻿stddev(ols_resid(returns, factor_returns, 60), 60) * sqrt(252)﻿
﻿factor_returns﻿ 没登记（库内写的是 ﻿index_returns﻿）
改成 ﻿index_returns﻿，或登记该字段口径
﻿HM:EST_DISPERSION﻿
﻿stddev(eps_est) / max(abs(ts_mean(eps_est)), 1e-8)﻿
两个滚动算子都没给窗口
回原文确认窗口（如 90 日）
﻿HM:FUND_HOLD_DELTA﻿
﻿... delay(fund_hold_mv / free_float_cap, report=1)﻿
﻿report=﻿ 这种写法我们不认
改成位置参数，或说明 ﻿report﻿ 指报告期还是天数
﻿HM:SHARECOUNT_CHANGE﻿
﻿holders / delay(holders, report=1) - 1﻿
同上
同上
﻿HM:同行相对现金盈利 PR-CP﻿
﻿... industry_median(..., peers=...)﻿
﻿peers=﻿ 不是我们的参数写法
改成 ﻿industry_median(x, industry)﻿
这 7 条改完能直接翻 3–4 条（其余仍受数据限制）。改法都在 ﻿todo/definitions.md﻿ 与 ﻿todo/fields.md﻿ 里。
2）对方侧要核的三件事（我们只记录，不改他代码）
#
发现
复现证据
建议改法
1
﻿scripts/ci_factor_validate.py﻿ 导入不存在的函数，脚本自身在该步中断
直接调用其 ﻿validate_submission()﻿ → ﻿ImportError: cannot import name 'summarize_factor_frame' from 'research_core.factor_lab.evaluation'﻿
﻿evaluation.py﻿ 里现有 ﻿build_factor_evaluation_report(...)﻿，返回的 ﻿summary.metrics[name]﻿ 正好含它要的 ﻿non_null_count﻿ / ﻿cross_section_count﻿ / ﻿coverage_ratio﻿ / ﻿rank_ic_mean﻿ / ﻿rank_ic_ir﻿ / ﻿long_short_mean﻿；换成这个函数即可，或补一个同名薄封装
2
demo 面板只有 60 个交易日
窗口 ≥ 60 的因子（﻿vol_60﻿、﻿mom_6_1﻿、﻿mom_12_1﻿、﻿mom_24_1﻿、﻿rev_3m﻿ 等）在该面板上有效点为 0，会被读成 ﻿coverage_ratio = 0﻿、误判成实现有 bug
把 demo 面板扩到 ≥ 320 个交易日（我们的确定性测试面板就是 320 天，已验证够用）
3
demo 面板没有 ﻿turnover_rate﻿ / ﻿index_returns﻿
换手率与基准类（本库 6 条）在其 ﻿field_mapping_match﻿ 一律失败
面板加这两列（﻿turnover_rate﻿ 小数口径、﻿index_returns﻿ 由基准收盘价派生），或允许提交方声明这两列的数据来源
3）要向老师要的数据（一次要齐，能解锁 22 条）
数据
字段
能解锁
涉及因子
财务报表（TTM/单季，含公告日）
﻿np_ttm﻿ ﻿rev_ttm﻿ ﻿cogs_ttm﻿ ﻿cfo_ttm﻿ ﻿ta﻿ ﻿equity﻿ ﻿total_liab﻿ ﻿np_q﻿ ﻿rev_q﻿ ﻿gp_q﻿ ﻿roe_q﻿ ﻿np_yoy﻿
15
EP_TTM、SP_TTM、CFP_TTM、BP、ROE_TTM、ROA_TTM、GPOA、CFO_NI、ACCRUALS、LEV、REV_YOY、NP_YOY、ROE_DELTA_YOY、GROSSPROFIT_YOY、NP_ACCEL
一致预期
﻿eps_fy1﻿
1
EPS_REV_3M
分析师评级变动
﻿n_up﻿ ﻿n_down﻿ ﻿n_cover﻿
1
ANALYST_UPDOWN_3M
目标价
﻿target_price﻿
1
TARGET_RETURN
质押与质押标的持股
﻿pledged_shares﻿ ﻿held_shares﻿
1
PLEDGE_RATIO
流通股本（当日已知）
﻿float_shares﻿
1
SIZE_FLOAT
全市场净股票发行额
﻿net_issuance﻿
1
总量净股票发行 NSI
分红（12 个月）
﻿dividend_12m﻿
1
DIVYIELD
要数据时必须带上的三件事：① 每张表的公告日
（不是报告期，否则前视偏差）；② 单位与口径
（元/万元、单季/累计）；③ 历史版本（修订前后能区分）。这三条不给，接到库里也不能算。
十二、下一步：三步走
第 1 步：核对老师那边有没有问题 —— ✅ 已完成
用可复现命令逐条验过，三条全部确认为问题（不是我们理解有误），原始输出见下：
提交
修复前
修复后
﻿submissions/momentum_20d﻿（老师自带）
﻿ImportError: cannot import name 'summarize_factor_frame'﻿
passed（non_null=2400, coverage=0.9375）
252 日动量因子
同上 ImportError
passed（non_null=544, coverage=0.2125）
换手率因子（﻿turnover_rate﻿）
﻿field_mapping_match failed﻿（缺失 turnover_rate）
passed（non_null=2408, coverage=0.9406）
60 日 Beta 因子（﻿index_returns﻿）
﻿field_mapping_match failed﻿（缺失 index_returns）
passed（non_null=2080, coverage=0.8125）
旧面板（60 交易日）下长窗口因子有效点：﻿mom_12_1﻿ 0/480、﻿mom_6_1﻿ 0/480、﻿rev_3m﻿ 0/480、﻿vol_60﻿ 0/480 —— 说明第 2 条是面板长度问题，不是因子实现问题。
第 2 步：提 PR 建议 —— ✅ 已提交 PR #148
项
值
PR
AgentMatrixLab/agentmatrix-research#148
状态
Open（作者 Hanming-C，base ﻿AgentMatrixLab:main﻿ ← head ﻿Hanming-C:fix/ci-submission-validation﻿）
改动面
只 1 个文件：﻿scripts/ci_factor_validate.py﻿，+38 / −14
提交
1 个 commit（﻿7209eb6﻿，fork 分支 SHA 已校核一致）
组织仓库
未被直接改动，也没有在组织仓库建分支（分支只在个人 fork 上）
回归
﻿python -m pytest research_core/factor_lab/ tests/ -q﻿ → 320 passed（与基线 main 一致）
三处改动：① 失效导入换成现存的 ﻿build_factor_evaluation_report﻿；② demo 面板 60 → 320 个交易日；③ 按 ﻿required_fields﻿ 补齐可合成字段（﻿turnover_rate﻿/﻿float_shares﻿/﻿returns﻿/﻿vwap﻿/﻿index_returns﻿），基本面与分析类字段故意不合成、仍明确报缺失。
一点提示：该 workflow 的 ﻿paths﻿ 过滤器不含 ﻿scripts/**﻿，所以这个 PR 不会自动跑 CI；已在 PR 描述里建议对方后续把 ﻿scripts/**﻿ 加进 ﻿paths﻿（本次没包含，避免扩大改动面）。
第 3 步：向老师要数据（PR 之后，待你开口）
按第 3 类清单一次要齐 22 条对应的字段，附上「要了哪一个字段、能解锁哪些因子、需要什么口径」。
数据一到，跑一次 ﻿tools/agentmatrix_sync.py﻿ 就会自动把这 22 条翻成产物，不用改代码。
之后再做的（不着急）
项
内容
A
21 条 READY 产物（已导出在 ﻿factor-ops/build/submissions_ready/﻿）按对方结构整理后提交
B
先只交 1–2 条最小样例（﻿vol_20﻿、﻿turnover_20﻿）走通对方 CI，再批量交
C
demo 缺字段的 6 条：等对方补数据，或与其确认字段替代口径（不自行顶替）
D
转回复现任务：用这批产物开启因子有效性复现
​
若有收获，就点个赞吧

Hanming

昨天 13:48

9

0
正文
Ctrl + ⇧ + 7有序列表
回复
4627字
关于语雀使用帮助数据安全服务协议
English
AI_Lab
投资知识库
搜索
Ctrl + J
首页
目录
崔晗鸣
12.18
因子公式编译器开发与维护_SKILL因子公式编译器开发与维…
Skills使用说明
Skills
AgentMatrix提交目录编译器与验证报告AgentMatrix提交目录编…
因子自动化与跨平台适配架构方案因子自动化与跨平台适配…
因子算子库建设建议
12.14
周世辉
蔡卓瑞
丁羽
郭盈含
王子成
叶泓毅
陈奕轩
SKILLS的测评和反馈
钟铭扬
徐毅杰
沈伟杰
翟天嘉
陈明
滕厚涵
YCX
大纲

AgentMatrix 提交目录编译器与验证报告
一、结论
二、目标端到底怎么读（这是编译器的全部依据）二、目标端到底怎么读（这是编译器…
三、编译流程
四、编译结果（本库 87 条字典）

五、21 条产物的验证结果
逐因子
六、目标侧三个摩擦点（只记录，不改）六、目标侧三个摩擦点（只记录，不…
七、命令与产物
八、没做的事（明确边界）

九、新因子自动入库之后：增量同步（已做成自动）九、新因子自动入库之后：增量同步…
三个关键设计
实测（本库 87 条 + 模拟未来入库）
定时任务（已建，周频）
十、有表达式 ≠ 已经 OK（87 条的真实分布）十、有表达式 ≠ 已经 OK（87 条的真…

十一、卡在哪、该谁补
1）我们自己先要修的 7 条（不用等任何人）1）我们自己先要修的 7 条（不用…
2）对方侧要核的三件事（我们只记录，不改他代码）2）对方侧要核的三件事（我们只…
3）要向老师要的数据（一次要齐，能解锁 22 条）3）要向老师要的数据（一次要齐…

十二、下一步：三步走
第 1 步：核对老师那边有没有问题 —— 第 1 步：核对老师那边有没有问题…✅ 已完成
第 2 步：提 PR 建议 —— ✅ 已提交 PR #148 已提…
第 3 步：向老师要数据（PR 之后，待你开口）第 3 步：向老师要数据（PR 之后…
之后再做的（不着急）