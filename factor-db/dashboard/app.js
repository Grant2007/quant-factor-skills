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
  const k = [
    [d.total, "已收录因子"],
    [Object.keys(d.categories).length, "因子分类"],
    [S.data.papers.length, "来源论文"],
    [st["券商研报"] || 0, "券商研报因子"],
    [d.statuses.qualified_candidate || 0, "合格候选"],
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
boot();
