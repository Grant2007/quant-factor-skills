const S = { data: null, filter: { q: "", cat: "", status: "", freq: "", tier: "", hit: "" }, open: new Set() };

const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const STATUS_CLASS = { qualified_candidate: "ok", needs_human_review: "warn", rejected: "bad", reference_only: "warn" };

async function boot() {
  // file:// friendly: data.js sets window.FACTOR_DATA; falls back to fetch when served over http
  if (window.FACTOR_DATA) { S.data = window.FACTOR_DATA; }
  else { S.data = await (await fetch("factors.json")).json(); }
  renderKpis();
  renderBars("chart-cat", S.data.dictionary.categories);
  renderBars("chart-tier", S.data.dictionary.evidence_tiers);
  renderBars("chart-status", S.data.dictionary.statuses);
  if (S.data.dictionary.source_types) renderBars("chart-src", S.data.dictionary.source_types);
  if (S.data.dictionary.hit_types) renderBars("chart-hit", S.data.dictionary.hit_types);
  fillSelect("f-cat", Object.keys(S.data.dictionary.categories));
  fillSelect("f-status", Object.keys(S.data.dictionary.statuses));
  fillSelect("f-freq", Object.keys(S.data.dictionary.frequencies));
  if (S.data.dictionary.dict_tiers) fillSelect("f-tier", Object.keys(S.data.dictionary.dict_tiers));
  if (S.data.dictionary.hit_types) fillSelect("f-hit", Object.keys(S.data.dictionary.hit_types));
  renderTable();
  renderPool();
  renderGates();
  renderStrategy();
  renderReview();
  renderPapers();
  renderTracking();
  document.getElementById("gen").textContent = "生成于 " + (S.data.generated_at || "");
}

function fillSelect(id, vals) {
  const el = document.getElementById(id);
  vals.forEach(v => { const o = document.createElement("option"); o.value = v; o.textContent = v; el.appendChild(o); });
}

function renderKpis() {
  const d = S.data.dictionary, s = S.data.stats || {};
  const st = d.source_types || {};
  const gt = S.data.gates || {};
  const k = [
    [d.total, "已收录因子"],
    [Object.keys(d.categories).length, "因子分类"],
    [S.data.papers.length, "来源论文"],
    [st["券商研报"] || 0, "券商研报因子"],
    [gt.n_gated || 0, "已跑八门（实测）"],
    [gt.n_validated || 0, "八门全过·可入池"],
    [d.statuses.needs_human_review || 0, "待人工复核"],
    [s.n_review_open || 0, "复核队列条目"],
  ];
  document.getElementById("kpis").innerHTML = k.map(([n, l]) =>
    `<div class="kpi"><div class="n">${esc(n)}</div><div class="l">${esc(l)}</div></div>`).join("");
}

function renderBars(id, obj) {
  const tot = Object.values(obj).reduce((a, b) => a + b, 0) || 1;
  const rows = Object.entries(obj).sort((a, b) => b[1] - a[1]);
  document.getElementById(id).innerHTML = rows.map(([k, v]) => `
    <div class="bar"><div title="${esc(k)}">${esc(k)}</div>
      <div class="track"><div class="fill" style="width:${(v / tot * 100).toFixed(1)}%"></div></div>
      <div class="v">${v}</div></div>`).join("");
}

function renderTable() {
  const f = S.filter;
  const rows = S.data.factors.filter(x => {
    if (f.cat && x.category !== f.cat) return false;
    if (f.status && x.screening_status !== f.status) return false;
    if (f.freq && x.frequency !== f.freq) return false;
    if (f.tier && x.dict_tier !== f.tier) return false;
    if (f.hit && x.hit_type !== f.hit) return false;
    if (f.q) {
      const blob = [x.name, x.calc_expr, x.raw_formula, x.financial_logic, x.source_title].join(" ").toLowerCase();
      if (!blob.includes(f.q.toLowerCase())) return false;
    }
    return true;
  });
  document.getElementById("count").textContent = `${rows.length} / ${S.data.factors.length}`;
  const head = `<tr><th style="width:190px">因子</th><th style="width:80px">分类</th><th>计算定义 (calc_expr)</th>
    <th style="width:120px">频率/市场</th><th style="width:90px">来源</th><th style="width:96px">状态</th><th style="width:110px">入库层级</th><th style="width:120px">证据层级</th><th style="width:72px">评级</th></tr>`;
  const body = rows.map(x => {
    const open = S.open.has(x.id);
    const st = STATUS_CLASS[x.screening_status] || "";
    const tier = x.dict_tier === "dictionary_only" ? "仅结构化收录" : "候选";
    const src = x.source_type === "券商研报" ? "券商研报" : "高校论文";
    const grade = x.score_grade || "-";
    const pri = x.review_priority || "-";
    let html = `<tr class="row" data-id="${x.id}"><td><strong>${esc(x.name)}</strong></td>
      <td><span class="tag">${esc(x.category)}</span></td>
      <td><code>${esc(x.calc_expr)}</code></td>
      <td>${esc(x.frequency)}<br><span class="mono">${esc(x.market)}</span></td>
      <td><span class="tag">${esc(src)}</span></td>
      <td><span class="tag ${st}">${esc(x.screening_status)}</span></td>
      <td><span class="tag">${esc(tier)}</span></td>
      <td><span class="tag">${esc(x.evidence_tier || "-")}</span></td>
      <td><span class="tag">${esc(grade)}</span>${x.score_final != null ? `<br><span class="mono">${esc(String(x.score_final))}</span>` : ""}${x.review_priority ? `<br><span class="tag">${esc(pri)}</span>` : ""}</td></tr>`;
    if (open) html += `<tr class="detail"><td colspan="9">${detail(x)}</td></tr>`;
    return html;
  }).join("");
  document.getElementById("table").innerHTML = `<table>${head}${body}</table>`;
  document.querySelectorAll("tr.row").forEach(tr => tr.onclick = () => {
    const id = Number(tr.dataset.id);
    S.open.has(id) ? S.open.delete(id) : S.open.add(id);
    renderTable();
  });
}

function detail(x) {
  const m = x.metrics || {};
  const pri = x.review_priority || "-";
  const metricRows = [
    ["IC", m.ic_mean], ["RankIC", m.rank_ic_mean], ["ICIR", m.icir], ["t", m.t_stat], ["L/S 收益", m.ls_return],
  ].filter(([, v]) => v !== null && v !== undefined && v !== "");
  const vars = (x.variables || []).map(v => `<code>${esc(v.symbol)}</code> ${esc(v.meaning)}`).join(" · ") || "-";
  return `<div class="kv">
      <div class="k">评分</div><div>${esc(x.score_grade || "-")}${x.score_final != null ? ` ｜ 总分 <strong>${esc(String(x.score_final))}</strong>` : ""}${x.reproducibility != null ? ` ｜ 可复现 ${esc(String(x.reproducibility))}` : ""}${x.research_quality != null ? ` ｜ 研究质量 ${esc(String(x.research_quality))}` : ""}${x.score_completeness != null ? ` ｜ 证据完备度 ${esc(String(x.score_completeness))}` : ""}${x.review_priority ? ` ｜ 复核优先级 <strong>${esc(pri)}</strong>` : ""}<br><span class="mono">分数只排复核优先级，不做准入闸</span></div>
      <div class="k">方向</div><div><code>${esc(x.direction)}</code>　<span class="mono">${esc(x.direction_basis || "（无依据说明）")}</span></div>
      <div class="k">原文公式</div><div class="mono">${esc(x.raw_formula)}</div>
      <div class="k">标准化公式</div><div class="mono">${esc(x.normalized_formula)}</div>
      <div class="k">ASCII 字段公式</div><div class="mono">${esc(x.std_formula || "-")}${x.std_status ? ` <span class="tag">${esc(x.std_status)}</span>` : ""}${x.std_in_panel === true ? ` <span class="tag">面板可得</span>` : ""}${(x.std_fields && x.std_fields.length) ? `<br><span class="mono">字段：${esc(x.std_fields.join(", "))}</span>` : ""}</div>
      <div class="k">变量</div><div>${vars}</div>
      <div class="k">命中类型</div><div><code>${esc(x.hit_type || "-")}</code>${x.is_factor_research ? ` <span class="tag ok">因子类</span>` : ` <span class="tag warn">非因子类</span>`}${x.hit_type_reason ? ` <span class="mono">${esc(x.hit_type_reason)}</span>` : ""}<br><span class="mono">因子挖掘/复现/跟踪才算因子类；观市·行业·方法类不进提取队列</span></div>
      <div class="k">冻结版本</div><div><span class="mono">${esc(x.frozen_version || "-")}</span>${x.frozen_at ? ` <span class="tag">${esc(x.frozen_at)}</span>` : ""}${x.record_sha256 ? `<br><span class="mono">记录 sha：${esc(x.record_sha256)}</span>` : ""}${x.frozen_file ? `<br><span class="mono">${esc(x.frozen_file)}</span>` : ""}</div>
      <div class="k">金融逻辑</div><div>${esc(x.financial_logic)}</div>
      ${x.duplicate_of ? `<div class="k">重复关系</div><div>与 <code>${esc(x.duplicate_of)}</code> 八门指标向量逐位同值 → 留档副本，不入策略池</div>` : ""}
      <div class="k">样本期</div><div>${esc(x.sample_period)}</div>
      <div class="k">来源</div><div>${esc(x.source_title)}<br><span class="mono">${esc(x.source_url)}</span> · ${esc(x.authors_institution)}</div>
      <div class="k">实证指标</div><div>${metricRows.length ? metricRows.map(([k, v]) => `${k}: <code>${esc(v)}</code>`).join(" · ") : "<span class='tag'>无单因子指标</span>"}</div>
      <div class="k">口径引文</div><div>${esc(m.quote)}</div>
      ${x.review_reasons && x.review_reasons.length ? `<div class="k">复核原因</div><div><ul class="clean">${x.review_reasons.map(r => `<li>${esc(r)}</li>`).join("")}</ul></div>` : ""}
      ${x.open_issues && x.open_issues.length ? `<div class="k">待解问题</div><div><ul class="clean">${x.open_issues.map(r => `<li>${esc(r)}</li>`).join("")}</ul></div>` : ""}
    </div>`;
}

function fmt(v, d) {
  if (v === null || v === undefined || v === "") return "-";
  const n = Number(v);
  if (!isFinite(n)) return esc(String(v));
  return n.toFixed(d === undefined ? 4 : d);
}

const GATE_CN = {
  coverage: "覆盖度", rank_ic: "IC 显著性", oos_seal: "样本外封存", style_r2: "风格解释度",
  residual_ic: "残差 IC", cost_adjusted_return: "成本后收益", dd_vol_ratio: "回撤/波动比",
  parameter_perturbation: "参数扰动"
};

function poolHead(extra) {
  return `<tr><th style="width:170px">因子</th><th style="width:80px">分类</th>
    <th>计算公式（面板字段版）</th><th style="width:80px">实测 RankIC</th><th style="width:64px">t 值</th>
    <th style="width:96px">成本后年化</th><th style="width:78px">残差保留</th><th style="width:78px">覆盖度</th>
    <th style="width:96px">方向(实测/自报)</th>${extra || ""}</tr>`;
}

function poolRow(x, extra) {
  const dir = `${esc(x.direction_used || "-")}${x.direction_declared ? ` / ${esc(x.direction_declared)}` : ""}`;
  return `<tr><td><strong>${esc(x.name)}</strong></td><td><span class="tag">${esc(x.category)}</span></td>
    <td><code>${esc(x.std_formula || "-")}</code></td>
    <td class="mono">${fmt(x.rank_ic_mean)}</td><td class="mono">${fmt(x.rank_ic_t, 2)}</td>
    <td class="mono">${fmt(x.net_annualized, 3)}</td><td class="mono">${fmt(x.retention, 3)}</td>
    <td class="mono">${fmt(x.coverage, 3)}</td><td class="mono">${dir}</td>${extra || ""}</tr>`;
}

function renderPool() {
  const p = S.data.pool || { entries: [], near_pass: [], n_near_pass: 0 };
  document.getElementById("pool-rule").innerHTML =
    `${esc(p.rule || "")}　当前入池 <b>${p.n || 0}</b> 个；候补（只差一门）<b>${p.n_near_pass || 0}</b> 个。` +
    `<br>排序：实测 t 值从大到小。方向一栏「实测/自报」＝八门实际用的方向 / 论文自己声明的方向，两者不一致说明按实测方向跑的。`;
  const box = document.getElementById("pool-table");
  box.innerHTML = (p.entries || []).length
    ? `<table>${poolHead("")}${p.entries.map(x => poolRow(x)).join("")}</table>`
    : "<p class='note'>暂无八门全过的因子。</p>";
  const near = document.getElementById("near-table");
  near.innerHTML = (p.near_pass || []).length
    ? `<table>${poolHead('<th style="width:150px">差的那道关</th>')}` +
      p.near_pass.map(x => poolRow(x,
        `<td><span class="tag bad">${esc((x.failed_gates || []).map(g => GATE_CN[g] || g).join("、") || "-")}</span></td>`)).join("") +
      "</table>"
    : "<p class='note'>暂无。</p>";
}

function renderGates() {
  const g = S.data.gates || { n_gated: 0, failed_freq: {}, order: [] };
  const k = [
    [g.n_gated, "已跑八门"],
    [g.n_validated, "八门全过"],
    [g.n_rejected, "至少一门未过"],
    [g.n_in_panel, "可进面板（有公式）"],
    [g.n_pending, "还差数据没跑"],
  ];
  document.getElementById("gate-kpis").innerHTML = k.map(([n, l]) =>
    `<div class="kpi"><div class="n">${esc(n)}</div><div class="l">${esc(l)}</div></div>`).join("");
  const ff = g.failed_freq || {};
  const rows = Object.entries(ff).sort((a, b) => b[1] - a[1]);
  const tot = rows.reduce((a, [, v]) => a + v, 0) || 1;
  document.getElementById("gate-fails").innerHTML = rows.map(([kk, v]) => `
    <div class="bar"><div title="${esc(kk)}">${esc(GATE_CN[kk] || kk)}</div>
      <div class="track"><div class="fill" style="width:${(v / tot * 100).toFixed(1)}%"></div></div>
      <div class="v">${v}</div></div>`).join("") || "<p class='note'>无</p>";
  document.getElementById("gate-src").innerHTML =
    `数据来源：<span class="mono">${esc((g.sources || []).join(" ; ") || "-")}</span>` +
    ((g.pending_names || []).length
      ? `<br>还差数据的因子（已能进面板但没跑八门）：<code>${esc(g.pending_names.join("、"))}</code>`
      : "");
  const sel = document.getElementById("g-status");
  if (sel.options.length === 1) {
    ["validated", "rejected"].forEach(v => {
      const o = document.createElement("option"); o.value = v; o.textContent = v; sel.appendChild(o);
    });
  }
  renderGateTable();
}

function renderGateTable() {
  const want = document.getElementById("g-status").value;
  const rows = S.data.factors.filter(x => x.gate && (!want || x.gate.status === want))
    .sort((a, b) => (b.gate.rank_ic_t || 0) - (a.gate.rank_ic_t || 0));
  document.getElementById("g-count").textContent = `${rows.length} 条`;
  const head = `<tr><th style="width:170px">因子</th><th style="width:80px">结果</th>
    <th style="width:80px">实测 RankIC</th><th style="width:64px">t 值</th><th style="width:96px">成本后年化</th>
    <th style="width:80px">风格解释</th><th style="width:78px">残差保留</th><th style="width:78px">覆盖度</th>
    <th style="width:96px">方向(实测/自报)</th><th>未过的关</th></tr>`;
  const body = rows.map(x => {
    const gv = x.gate;
    const cls = gv.status === "validated" ? "ok" : "bad";
    const dir = `${esc(gv.direction_used || "-")}${gv.direction_declared ? ` / ${esc(gv.direction_declared)}` : ""}`;
    return `<tr><td><strong>${esc(x.name)}</strong></td>
      <td><span class="tag ${cls}">${esc(gv.status)}</span></td>
      <td class="mono">${fmt(gv.rank_ic_mean)}</td><td class="mono">${fmt(gv.rank_ic_t, 2)}</td>
      <td class="mono">${fmt(gv.net_annualized, 3)}</td><td class="mono">${fmt(gv.style_r2, 3)}</td>
      <td class="mono">${fmt(gv.retention, 3)}</td><td class="mono">${fmt(gv.coverage, 3)}</td>
      <td class="mono">${dir}</td>
      <td>${(gv.failed_gates || []).map(f => `<span class="tag bad">${esc(GATE_CN[f] || f)}</span>`).join(" ") || "<span class='tag ok'>全过</span>"}</td></tr>`;
  }).join("");
  document.getElementById("gate-table").innerHTML = rows.length
    ? `<table>${head}${body}</table>` : "<p class='note'>无。</p>";
}

function renderReview() {
  // reference_only 是留档副本（已在详情里注明重复了谁），不再进待复核队列 —— 与 review_worklist.csv 同口径
  const rows = S.data.factors.filter(x => x.screening_status !== "reference_only"
    && ((x.review_reasons || []).length || x.screening_status === "rejected"));
  const box = document.getElementById("review-list");
  if (!rows.length) { box.innerHTML = "<p class='note'>队列为空。</p>"; return; }
  box.innerHTML = `<table><tr><th style="width:200px">因子</th><th style="width:130px">状态</th><th>待复核事项</th></tr>` +
    rows.map(x => `<tr><td><strong>${esc(x.name)}</strong></td>
      <td><span class="tag ${STATUS_CLASS[x.screening_status] || ""}">${esc(x.screening_status)}</span></td>
      <td><ul class="clean">${(x.review_reasons || []).map(r => `<li>${esc(r)}</li>`).join("") || "<li>缺可核对实证指标</li>"}</ul></td></tr>`).join("") +
    "</table>";
}

function renderPapers() {
  const box = document.getElementById("papers");
  const papersHtml = S.data.papers.map(p => {
    const fs = S.data.factors.filter(f => f.source_title === p.title);
    return `<div class="paper"><h4>${esc(p.title)}</h4>
      <div class="meta">${esc(p.authors)} · ${esc(p.year)} · <span class="mono">${esc(p.url)}</span></div>
      <div class="kv"><div class="k">样本</div><div>${esc(p.sample)}</div>
        <div class="k">贡献因子</div><div>${fs.length} 条（${[...new Set(fs.map(f => f.category))].join("、")}）</div>
        <div class="k">主要指标</div><div>${esc(p.headline_metric)}</div></div></div>`;
  }).join("");

  // 券商研报：按来源标题聚合（慧博公开摘要，prose 级）
  const brokerTitles = [...new Set(S.data.factors.filter(f => f.source_type === "券商研报").map(f => f.source_title))];
  const brokerHtml = brokerTitles.map(t => {
    const fs = S.data.factors.filter(f => f.source_title === t);
    const f0 = fs[0];
    return `<div class="paper"><h4>${esc(t)}</h4>
      <div class="meta">${esc(f0.authors_institution)} · <span class="mono">${esc(f0.source_url)}</span> · 证据 = ${esc(f0.evidence_level)}</div>
      <div class="kv"><div class="k">贡献因子</div><div>${fs.length} 条（${[...new Set(fs.map(f => f.category))].join("、")}）</div>
        <div class="k">因子</div><div>${fs.map(f => `<code>${esc(f.name)}</code>`).join(" · ")}</div></div></div>`;
  }).join("");

  box.innerHTML =
    `<h3 style="margin:0 0 8px">高校论文（arXiv，full_text）</h3>${papersHtml}` +
    (brokerHtml ? `<h3 style="margin:22px 0 8px">券商研报（慧博金融工程，prose_archive）</h3>${brokerHtml}` : "");
}

function renderTracking() {
  const box = document.getElementById("tracking-list");
  const rows = S.data.tracking || [];
  if (!rows.length) { box.innerHTML = "<p class='note'>无跟踪线索。</p>"; return; }
  const byType = {};
  rows.forEach(r => { byType[r.report_type] = (byType[r.report_type] || 0) + 1; });
  const summary = Object.entries(byType).map(([k, v]) => `<span class="tag">${esc(k)} ${v}</span>`).join(" ");
  box.innerHTML = `<p class="note">共 <b>${rows.length}</b> 条跟踪线索 ${summary}</p>` +
    `<table><tr><th style="width:100px">日期</th><th style="width:110px">机构</th><th style="width:70px">类型</th>
      <th>研报标题</th><th style="width:150px">命中的因子词汇</th><th style="width:240px">摘要中的数值观测</th></tr>` +
    rows.map(r => `<tr>
      <td class="mono">${esc(r.date)}</td>
      <td>${esc(r.org)}</td>
      <td><span class="tag">${esc(r.report_type)}</span></td>
      <td><a href="${esc(r.url)}" target="_blank">${esc(r.title)}</a> <span class="mono">${esc(r.pages)}p</span></td>
      <td>${(r.factor_vocab || []).map(v => `<code>${esc(v)}</code>`).join(" ") || "-"}</td>
      <td>${(r.metric_quotes || []).map(q => `<div class="mono">${esc(q)}</div>`).join("") || "-"}</td></tr>`).join("") +
    "</table>";
}

function pct(v, d) {
  if (v === null || v === undefined || v === "") return "-";
  const n = Number(v);
  if (!isFinite(n)) return "-";
  return (n * 100).toFixed(d === undefined ? 2 : d) + "%";
}

function renderStrategy() {
  const s = S.data.strategy;
  const rule = document.getElementById("strat-rule");
  if (!s) {
    rule.textContent = "还没有策略回测结果（am-upstream 的 runtime/l2/strategy_run/strategy_brief.json 没找到）。";
    return;
  }
  const h = (s.signals || []).find(x => x.name === s.headline_signal) || {};
  rule.innerHTML =
    `做法：每 <b>${esc(s.stride)}</b> 个交易日调一次仓，按信号打分取前 <b>${esc(s.top_n)}</b> 只等权买入，` +
    `换手扣 <b>${pct(s.round_trip_total, 2)}</b> 的单边成本（来回合计）。` +
    `<br>顶部信号 = <b>${esc(s.headline_label || s.headline_signal)}</b>，含 ${(h.members || []).length} 条因子：` +
    `<code>${esc((h.members || []).join("、"))}</code>`;

  const f = h.full || {}, o = h.oos || {};
  const k = [
    [pct(f.annualized_return), "年化收益（全样本）"],
    [pct(f.annualized_excess), "年化超额（对基准）"],
    [pct(f.max_drawdown), "最大回撤"],
    [fmt(f.sharpe, 2), "夏普比"],
    [pct(o.annualized_return), "年化收益（样本外）"],
    [pct(o.annualized_excess), "年化超额（样本外）"],
    [f.observations || 0, "净值天数"],
  ];
  document.getElementById("strat-kpis").innerHTML = k.map(([n, l]) =>
    `<div class="kpi"><div class="n">${esc(n)}</div><div class="l">${esc(l)}</div></div>`).join("");

  document.getElementById("strat-src").innerHTML =
    `区间：顶部信号 ${esc(f.start_date || "-")} → ${esc(f.end_date || "-")}；` +
    `样本外 = ${esc((s.segment_definition || {}).oos || "最后一段")}。` +
    `<br>数据来源：<span class="mono">${esc(s.source_file || "-")}</span>（只搬运，不重算）`;

  drawStrategyCurve(s.nav_curve || []);

  const head = `<tr><th style="width:210px">信号</th><th style="width:120px">类型</th>
    <th style="width:90px">样本</th><th>年化</th><th>基准年化</th><th>年化超额</th>
    <th>波动</th><th>最大回撤</th><th>夏普</th><th style="width:70px">换手</th></tr>`;
  const rowsHtml = (s.signals || []).map(x => {
    const tag = x.kind === "composite" ? `<span class="tag ok">合成</span>`
      : (x.in_validated_pool ? `<span class="tag ok">入池</span>` : `<span class="tag warn">候补</span>`);
    const nm = `<strong>${esc(x.label || x.name)}</strong>` +
      (x.kind === "composite"
        ? `<div class="note mono">${esc((x.members || []).map(m => {
            const w = (x.weights || {})[m];
            return w ? `${m} ${(w * 100).toFixed(0)}%` : m;
          }).join(" + "))}</div>` +
          (x.weight_rule ? `<div class="note">${esc(x.weight_rule)}</div>` : "")
        : "");
    const seg = (label, m) => `<tr>
      <td>${label === "全样本" ? nm : ""}</td><td>${label === "全样本" ? tag : ""}</td>
      <td class="mono">${esc(label)}</td>
      <td class="mono">${pct(m.annualized_return)}</td>
      <td class="mono">${pct(m.benchmark_annualized)}</td>
      <td class="mono">${pct(m.annualized_excess)}</td>
      <td class="mono">${pct(m.volatility)}</td>
      <td class="mono">${pct(m.max_drawdown)}</td>
      <td class="mono">${fmt(m.sharpe, 2)}</td>
      <td class="mono">${fmt(m.mean_turnover, 2)}</td></tr>`;
    return seg("全样本", x.full || {}) + seg("样本外", x.oos || {});
  }).join("");
  document.getElementById("strat-table").innerHTML =
    `<table>${head}${rowsHtml}</table>`;

  const yearly = h.yearly || [];
  document.getElementById("strat-yearly").innerHTML = yearly.length
    ? `<table><tr><th style="width:80px">年份</th><th style="width:70px">天数</th>
        <th>策略收益</th><th>基准收益</th><th>超额</th></tr>` +
      yearly.map(y => `<tr><td class="mono">${esc(y.year)}</td><td class="mono">${esc(y.days)}</td>
        <td class="mono">${pct(y.strategy_return)}</td>
        <td class="mono">${pct(y.benchmark_return)}</td>
        <td class="mono">${pct(y.excess_return)}</td></tr>`).join("") + "</table>"
    : "<p class='note'>无。</p>";

  document.getElementById("strat-notes").innerHTML =
    (s.notes || []).map(n => `<li>${esc(n)}</li>`).join("") ||
    "<li>暂无说明</li>";
}

function drawStrategyCurve(curve) {
  const box = document.getElementById("strat-curve");
  if (!curve.length) { box.innerHTML = "<p class='note'>无净值数据。</p>"; return; }
  const W = 900, H = 300, PAD = 34;
  const navs = curve.map(c => c.nav), bms = curve.map(c => c.benchmark);
  const lo = Math.min(...navs, ...bms), hi = Math.max(...navs, ...bms);
  const span = (hi - lo) || 1;
  const x = i => PAD + (i * (W - PAD - 12) / Math.max(curve.length - 1, 1));
  const y = v => H - PAD - ((v - lo) / span) * (H - PAD - 14);
  const poly = arr => arr.map((v, i) => `${x(i).toFixed(1)},${y(v).toFixed(1)}`).join(" ");
  const years = [];
  curve.forEach((c, i) => { if (i === 0 || c.date.slice(0, 4) !== curve[i - 1].date.slice(0, 4)) years.push([i, c.date.slice(0, 4)]); });
  const gridLines = [lo, lo + span / 2, hi].map(v =>
    `<line x1="${PAD}" y1="${y(v).toFixed(1)}" x2="${W - 12}" y2="${y(v).toFixed(1)}" stroke="#2a2f3a"/>` +
    `<text x="2" y="${(y(v) + 4).toFixed(1)}" fill="#9aa3b2" font-size="10">${v.toFixed(2)}</text>`).join("");
  box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" width="100%" height="${H}" preserveAspectRatio="none">` +
    gridLines +
    `<polyline fill="none" stroke="#5a6478" stroke-width="1.2" points="${poly(bms)}"/>` +
    `<polyline fill="none" stroke="#4cc2ff" stroke-width="1.6" points="${poly(navs)}"/>` +
    years.map(([i, yr]) => `<text x="${x(i).toFixed(1)}" y="${H - 10}" fill="#9aa3b2" font-size="10">${yr}</text>`).join("") +
    `</svg>`;
}

document.querySelectorAll(".tab[data-view]").forEach(t => t.onclick = () => {
  document.querySelectorAll(".tab").forEach(x => x.classList.remove("active"));
  document.querySelectorAll(".view").forEach(x => x.classList.remove("active"));
  t.classList.add("active");
  document.getElementById("view-" + t.dataset.view).classList.add("active");
});
document.getElementById("q").oninput = e => { S.filter.q = e.target.value; renderTable(); };
["f-cat", "f-status", "f-freq", "f-tier", "f-hit"].forEach(id => document.getElementById(id).onchange = e => {
  S.filter[id === "f-cat" ? "cat" : id === "f-status" ? "status" : id === "f-freq" ? "freq" : id === "f-tier" ? "tier" : "hit"] = e.target.value; renderTable();
});
document.getElementById("g-status").onchange = () => renderGateTable();
boot();
