// Pagina de comparacion de corridas del paso 50 (50_hallazgos_reglas.R la copia como metodos.js junto a index.html).
// Lee window.MET (datos_metodos.js). Graficos SVG con <title> (pasaje del puntero) y una tabla al lado de cada uno.
(function () {
  const M = window.MET, A = M.anios.map(String), P = [].concat(M.periodos), C = M.colores, N = M.nombres;
  const TIP = M.tipos.slice(0, 3), R = M.corridas, E = R.map(r => r.etq), REC = M.recomendada;
  const COLR = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"];   // orden fijo, validado (paso 50)
  const col = e => COLR[E.indexOf(e) % COLR.length];
  const $ = id => document.getElementById(id);
  const f1 = x => x == null || !isFinite(x) ? "–" : (Math.round(x * 10) / 10).toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  const f0 = x => Math.round(x).toLocaleString("en-US");
  const pc = x => x == null || !isFinite(x) ? "–" : Math.round(100 * x) + " %";
  const sg = x => (x >= 0 ? "+" : "−") + f1(Math.abs(x));
  const esc = s => String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;");
  const per = p => p.replace("_", "–");
  const svg = (w, h, c) => `<svg viewBox="0 0 ${w} ${h}" width="100%" style="max-width:${w}px;min-width:${Math.min(w, 560)}px;display:block">${c}</svg>`;
  const leyenda = (it, dot) => it.map(([c, t]) => `<span class="li"><i class="${dot ? "dot" : ""}" style="background:${c}"></i>${esc(t)}</span>`).join("");
  const leyR = () => leyenda(E.map(e => [col(e), e === REC ? `${e} (recommended)` : e]));
  const paso = mx => { const e = Math.pow(10, Math.floor(Math.log10(mx || 1))); const k = mx / e; return (k > 5 ? 2 : k > 2 ? 1 : 0.5) * e; };
  const botones = (el, items, actual, fn) => {
    el.innerHTML = items.map(([v, t]) => `<button type="button" data-v="${v}" class="${v === actual ? "on" : ""}">${t}</button>`).join("");
    el.querySelectorAll("button").forEach(b => b.onclick = () => { el.querySelectorAll("button").forEach(x => x.classList.toggle("on", x === b)); fn(b.dataset.v); });
  };
  const md = s => esc(s).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\*(.+?)\*/g, "<i>$1</i>");
  const T = e => M.tot[e];
  const nuevo = t => t.inf + t.ext + t.sal;
  const des = e => ["1990_2000", "2000_2010", "2010_2020"].reduce((s, p) => s + T(e).tip[p].sac, 0);
  const nuevoDec = e => ["1990_2000", "2000_2010", "2010_2020"].reduce((s, p) => s + nuevo(T(e).tip[p]), 0);
  const tr = (e, cells) => `<tr class="${e === REC ? "rec" : ""}">${cells}</tr>`;
  const etqCel = e => `<td class="t"><span class="li"><i style="background:${col(e)}"></i><b>${e}</b></span>${e === REC ? '<span class="tag">recommended</span>' : ""}</td>`;

  $("sub").innerHTML = `${R.length} runs · ${M.n} agglomerations present in all of them · generated ${esc(M.generado)} · <a href="HALLAZGOS.md">same findings as markdown</a>`;

  // 1 · corridas
  $("corridas").innerHTML = `<table class="tab"><tr><th class="t">run</th><th class="t">folder</th><th>boundary</th><th class="t">what changes from the run it is based on</th><th class="t">report</th></tr>`
    + R.map(r => tr(r.etq, etqCel(r.etq) + `<td class="t"><code>${esc(r.id)}</code></td><td>${r.limite}</td>`
      + `<td class="t">${r.cambios && r.cambios.length ? [].concat(r.cambios).map(c => md(c)).join("<br>") : (r.base ? "–" : "the configuration Pedro reviewed (v18 boundaries)")}</td>`
      + `<td class="t"><a href="../reportes/${r.id}/index.html">page</a> · <a href="../reportes/${r.id}/REPORTE.md">md</a></td>`)).join("") + `</table>`;

  // 2 · resumen
  $("nota-resumen").textContent = `All ${M.n} agglomerations together. Corrected / GISD30: how much of GISD30's 2020 built-up the rules keep, net of what they add. Disappears: the three decades summed (section 5).`;
  $("resumen").innerHTML = `<table class="tab"><tr><th class="t">run</th><th>GISD30 2020</th><th>corrected 1990</th><th>corrected 2020</th><th>corrected / GISD30, 2020</th><th>growth 1990–2020</th><th>new 1990–2020</th><th>infill</th><th>extension</th><th>leapfrog</th><th>leapfrog without &lt; 1 ha</th><th>disappears next decade</th></tr>`
    + E.map(e => { const t = T(e), n = nuevo(t.tip["1990_2020"]), x = t.tip["1990_2020"], ch = t.chico["1990_2020"], c0 = t.corr["1990"], c1 = t.corr["2020"];
      return tr(e, etqCel(e) + `<td>${f1(t.gisd["2020"])}</td><td>${f1(c0)}</td><td>${f1(c1)}</td><td>${pc(c1 / t.gisd["2020"])}</td><td>${sg(c1 - c0)} (${pc((c1 - c0) / c0)})</td><td>${f1(n)}</td>`
        + `<td>${pc(x.inf / n)}</td><td>${pc(x.ext / n)}</td><td>${pc(x.sal / n)}</td><td>${ch == null ? "–" : pc((x.sal - ch) / (n - ch))}</td><td>${f1(des(e))} (${pc(des(e) / nuevoDec(e))})</td>`); }).join("") + `</table>`;

  // 3 · diferencia con GISD30 por anio (barras agrupadas, una escala)
  (function () {
    const W = 760, H = 270, m = { l: 60, r: 10, t: 14, b: 30 };
    const v = (e, y) => T(e).corr[y] - T(e).gisd[y];
    const vals = E.flatMap(e => A.map(y => v(e, y))), mx = Math.max(0, ...vals), mn = Math.min(0, ...vals);
    const rng = (mx - mn) * 1.15 || 1, sc = (H - m.t - m.b) / rng, y0 = m.t + (mx * 1.07) * sc, st = paso(rng / 1.15);
    let g = "";
    for (let t = 0; t <= mx * 1.07; t += st) if (t) g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0 - t * sc}" y2="${y0 - t * sc}" stroke="#eee"/><text x="${m.l - 4}" y="${y0 - t * sc + 4}" text-anchor="end" fill="#777">+${f0(t)}</text>`;
    for (let t = st; t <= -mn * 1.07; t += st) g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0 + t * sc}" y2="${y0 + t * sc}" stroke="#eee"/><text x="${m.l - 4}" y="${y0 + t * sc + 4}" text-anchor="end" fill="#777">−${f0(t)}</text>`;
    const gx = (W - m.l - m.r) / A.length, bw = Math.min(26, (gx - 24) / E.length);
    A.forEach((y, i) => {
      const x0 = m.l + gx * i + (gx - bw * E.length) / 2;
      E.forEach((e, j) => { const d = v(e, y), hh = Math.abs(d) * sc, x = x0 + j * bw;
        g += `<rect x="${x + 1}" y="${d >= 0 ? y0 - hh : y0}" width="${bw - 2}" height="${Math.max(hh, 0.5)}" rx="2" fill="${col(e)}"><title>${e} ${y}: corrected ${f1(T(e).corr[y])} km², GISD30 ${f1(T(e).gisd[y])} km², difference ${sg(d)} km²</title></rect>`; });
      g += `<text x="${m.l + gx * (i + 0.5)}" y="${H - 8}" text-anchor="middle" fill="#333">${y}</text>`;
    });
    g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0}" y2="${y0}" stroke="#555"/>`;
    $("g-dif").innerHTML = svg(W, H, g) + `<div class="ley">${leyR()} · km², corrected minus GISD30</div>`;
    $("t-dif").innerHTML = `<table class="tab"><tr><th class="t">km²</th>${A.map(y => `<th>${y}</th>`).join("")}</tr><tr><td class="t">GISD30</td>${A.map(y => `<td>${f1(T(E[0]).gisd[y])}</td>`).join("")}</tr>`
      + E.map(e => tr(e, etqCel(e) + A.map(y => `<td>${f1(T(e).corr[y])} <small style="color:#777">(${sg(v(e, y))})</small></td>`).join(""))).join("") + `</table>`
      + (E.some(e => A.some(y => Math.abs(T(e).gisd[y] - T(E[0]).gisd[y]) > 0.05)) ? `<p class="nota">GISD30 differs slightly between runs on different boundaries (Ref uses v18); the row above is ${E[0]}'s.</p>` : "");
  })();

  // 3b · causas: lo que sacan (izquierda) y suman (derecha) las reglas, por corrida
  let anioC = A[A.length - 1];
  function gCausas() {
    const W = 760, fh = 34, m = { l: 70, r: 20, t: 10, b: 28 }, H = m.t + m.b + fh * E.length, REM = M.orden_rem, ADD = M.orden_add;
    const F = e => T(e).flujos[anioC], sR = e => REM.reduce((s, k) => s + (F(e).rem[k] || 0), 0), sA = e => ADD.reduce((s, k) => s + (F(e).add[k] || 0), 0);
    const mxR = Math.max(...E.map(sR), 0.001), mxA = Math.max(...E.map(sA), 0.001), an = W - m.l - m.r - 130, sc = an / (mxR + mxA), xc = m.l + 65 + mxR * sc;   // 65 px a cada lado para los totales
    let g = ""; const st = paso(Math.max(mxR, mxA));
    for (let t = st; t <= mxR; t += st) g += `<line x1="${xc - t * sc}" x2="${xc - t * sc}" y1="${m.t}" y2="${H - m.b}" stroke="#eee"/><text x="${xc - t * sc}" y="${H - 10}" text-anchor="middle" fill="#777">−${f0(t)}</text>`;
    for (let t = st; t <= mxA; t += st) g += `<line x1="${xc + t * sc}" x2="${xc + t * sc}" y1="${m.t}" y2="${H - m.b}" stroke="#eee"/><text x="${xc + t * sc}" y="${H - 10}" text-anchor="middle" fill="#777">+${f0(t)}</text>`;
    E.forEach((e, i) => {
      const y = m.t + i * fh + 6, hh = fh - 12; let x = xc;
      g += `<text x="${m.l - 10}" y="${y + hh / 2 + 4}" text-anchor="end" fill="#222" font-weight="600">${e}</text>`;
      REM.forEach(k => { const v = F(e).rem[k] || 0; if (!v) return; const w = v * sc; x -= w;
        g += `<rect x="${x}" y="${y}" width="${Math.max(w - 1.5, 0.5)}" height="${hh}" fill="${C[k]}"><title>${e} ${anioC} · removed, ${N[k]}: ${f1(v)} km²</title></rect>`; });
      g += `<text x="${x - 5}" y="${y + hh / 2 + 4}" text-anchor="end" fill="#333">−${f1(sR(e))}</text>`;
      x = xc;
      ADD.forEach(k => { const v = F(e).add[k] || 0; if (!v) return; const w = v * sc;
        g += `<rect x="${x + 1.5}" y="${y}" width="${Math.max(w - 1.5, 0.5)}" height="${hh}" fill="${C[k]}"><title>${e} ${anioC} · added, ${N[k]}: ${f1(v)} km²</title></rect>`; x += w; });
      g += `<text x="${x + 6}" y="${y + hh / 2 + 4}" fill="#333">+${f1(sA(e))}</text>`;
    });
    g += `<line x1="${xc}" x2="${xc}" y1="${m.t}" y2="${H - m.b}" stroke="#555"/>`;
    const usados = REM.concat(ADD).filter(k => E.some(e => (F(e).rem[k] || 0) + (F(e).add[k] || 0) > 0));
    const tabla = `<table class="tab"><tr><th class="t">${anioC}, km²</th>${E.map(e => `<th>${e}</th>`).join("")}</tr>`
      + `<tr><td class="t"><i style="background:${C.od}"></i>${esc(N.od)}</td>${E.map(e => `<td>${f1(F(e).road)}</td>`).join("")}</tr>`
      + REM.filter(k => usados.includes(k)).map(k => `<tr><td class="t"><i style="background:${C[k]}"></i>removed: ${esc(N[k])}</td>${E.map(e => `<td>−${f1(F(e).rem[k] || 0)}</td>`).join("")}</tr>`).join("")
      + ADD.filter(k => usados.includes(k)).map(k => `<tr><td class="t"><i style="background:${C[k]}"></i>added: ${esc(N[k])}</td>${E.map(e => `<td>+${f1(F(e).add[k] || 0)}</td>`).join("")}</tr>`).join("") + `</table>`;
    $("g-causas").innerHTML = svg(W, H, g) + `<div class="ley">${leyenda(usados.map(k => [C[k], N[k]]))} · km²; left of the line removed, right added. Roads stay built-up (row in the table).</div><div class="tw">${tabla}</div>`;
  }
  botones($("b-anio"), A.map(a => [a, a]), anioC, v => { anioC = v; gCausas(); });
  gCausas();

  // 4 · tipo de crecimiento: barras 100 % por corrida
  let perT = "1990_2020", sinChico = "no";
  function gTipo() {
    const W = 760, fh = 34, m = { l: 70, r: 120, t: 10, b: 28 }, H = m.t + m.b + fh * E.length, an = W - m.l - m.r;
    let g = "";
    [0, 0.25, 0.5, 0.75, 1].forEach(t => g += `<line x1="${m.l + t * an}" x2="${m.l + t * an}" y1="${m.t}" y2="${H - m.b}" stroke="#eee"/><text x="${m.l + t * an}" y="${H - 10}" text-anchor="middle" fill="#777">${t * 100} %</text>`);
    E.forEach((e, i) => {
      const t = Object.assign({}, T(e).tip[perT]), ch = T(e).chico[perT]; if (sinChico === "si" && ch != null) t.sal -= ch;
      const n = nuevo(t), y = m.t + i * fh + 6, hh = fh - 12; let x = m.l;
      g += `<text x="${m.l - 10}" y="${y + hh / 2 + 4}" text-anchor="end" fill="#222" font-weight="600">${e}</text>`;
      TIP.forEach(tp => { const v = t[tp.k], w = n > 0 ? v / n * an : 0;
        g += `<rect x="${x}" y="${y}" width="${Math.max(w - 2, 0.5)}" height="${hh}" rx="2" fill="${tp.c}"><title>${e} ${per(perT)} · ${tp.t}: ${f1(v)} km² (${pc(v / n)})</title></rect>`;
        if (w > 40) g += `<text x="${x + w / 2}" y="${y + hh / 2 + 4}" text-anchor="middle" fill="#fff">${pc(v / n)}</text>`; x += w; });
      g += `<text x="${m.l + an + 8}" y="${y + hh / 2 + 4}" fill="#333">${f1(n)} km² new</text>`;
    });
    $("g-tipo").innerHTML = svg(W, H, g) + `<div class="ley">${leyenda(TIP.map(t => [t.c, t.t]))} · share of the new built-up of ${per(perT)}${sinChico === "si" ? "; leapfrog patches under 1 ha (about 11 pixels) left out of leapfrog and of the total" : ""}</div>`;
  }
  botones($("b-per"), P.map(p => [p, per(p)]), perT, v => { perT = v; gTipo(); });
  botones($("b-chico"), [["no", "included"], ["si", "left out"]], sinChico, v => { sinChico = v; gTipo(); });
  gTipo();

  // 5 · lo que desaparece por decada (barras agrupadas)
  (function () {
    const W = 760, H = 250, m = { l: 56, r: 10, t: 18, b: 30 }, D3 = ["1990_2000", "2000_2010", "2010_2020"];
    const mx = Math.max(...E.flatMap(e => D3.map(p => T(e).tip[p].sac)), 0.001) * 1.15, sc = (H - m.t - m.b) / mx, y0 = H - m.b, st = paso(mx);
    let g = ""; for (let t = st; t <= mx; t += st) g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0 - t * sc}" y2="${y0 - t * sc}" stroke="#eee"/><text x="${m.l - 4}" y="${y0 - t * sc + 4}" text-anchor="end" fill="#777">${f0(t)}</text>`;
    const gx = (W - m.l - m.r) / D3.length, bw = Math.min(40, (gx - 30) / E.length);
    D3.forEach((p, i) => {
      const x0 = m.l + gx * i + (gx - bw * E.length) / 2;
      E.forEach((e, j) => { const v = T(e).tip[p].sac, hh = v * sc, x = x0 + j * bw;
        g += `<rect x="${x + 1}" y="${y0 - hh}" width="${bw - 2}" height="${hh}" rx="2" fill="${col(e)}"><title>${e} · built in ${p.slice(0, 4)} and gone in ${p.slice(5)}: ${f1(v)} km²</title></rect>`
          + `<text x="${x + bw / 2}" y="${y0 - hh - 4}" text-anchor="middle" fill="#333" font-size="10.5">${f0(v)}</text>`; });
      g += `<text x="${m.l + gx * (i + 0.5)}" y="${H - 8}" text-anchor="middle" fill="#333">${p.slice(0, 4)} → ${p.slice(5)}</text>`;
    });
    g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0}" y2="${y0}" stroke="#bbb"/>`;
    $("g-des").innerHTML = svg(W, H, g) + `<div class="ley">${leyR()} · km²; totals over the three decades in the summary table</div>`;
  })();

  // 6 · cada aglomerado: puntos por corrida en una fila
  const MET = {
    ratio: { t: "corrected / GISD30 2020", f: x => x.c20 / x.g20, fmt: pc, ref: 1, nota: "Share of GISD30's 2020 built-up the rules keep, net of what they add. The line marks 100 %." },
    crec: { t: "growth 1990–2020", f: x => (x.c20 - x.c90) / x.c90, fmt: pc, nota: "Growth of the corrected built-up, 1990 to 2020." },
    salto: { t: "leapfrog share", f: x => x.sal / x.nuevo, fmt: pc, nota: "Leapfrog as a share of the new built-up 1990–2020 (patches under 1 ha included)." },
    salto1: { t: "leapfrog without < 1 ha", f: x => x.chico == null ? NaN : (x.sal - x.chico) / (x.nuevo - x.chico), fmt: pc, nota: "Leapfrog share once leapfrog patches under 1 ha are left out." },
    des: { t: "disappears next decade", f: x => x.sac, fmt: f1, nota: "km² of built-up that the next decade's corrected layer no longer has, three decades summed." },
    c20: { t: "corrected 2020 (km²)", f: x => x.c20, fmt: f1, nota: "Corrected built-up 2020 in km²; the scale is set by Gran Buenos Aires." }
  };
  let met = "ratio";
  function gAg() {
    const K = MET[met], W = 820, fh = 21, m = { l: 230, r: 60, t: 8, b: 28 }, ags = M.aglos.slice();
    const ordenE = REC && E.includes(REC) ? REC : E[E.length - 1];
    ags.sort((a, b) => (K.f(b.por[ordenE]) || 0) - (K.f(a.por[ordenE]) || 0));
    const vals = ags.flatMap(a => E.map(e => K.f(a.por[e]))).filter(isFinite);
    let mn = Math.min(...vals, K.ref != null ? K.ref : Infinity), mx = Math.max(...vals, K.ref != null ? K.ref : -Infinity);
    if (met !== "ratio" && met !== "crec") mn = Math.min(0, mn);
    const pad = (mx - mn) * 0.04 || 1; mn -= met === "ratio" || met === "crec" ? pad : 0; mx += pad;
    const H = m.t + m.b + fh * ags.length, an = W - m.l - m.r, X = v => m.l + (v - mn) / (mx - mn) * an;
    let g = ""; const st = paso(mx - mn);
    for (let t = Math.ceil(mn / st) * st; t <= mx; t += st) g += `<line x1="${X(t)}" x2="${X(t)}" y1="${m.t}" y2="${H - m.b}" stroke="#eee"/><text x="${X(t)}" y="${H - 10}" text-anchor="middle" fill="#777">${K.fmt(t)}</text>`;
    if (K.ref != null) g += `<line x1="${X(K.ref)}" x2="${X(K.ref)}" y1="${m.t}" y2="${H - m.b}" stroke="#555" stroke-dasharray="4 3"/>`;
    ags.forEach((a, i) => {
      const y = m.t + i * fh + fh / 2, vs = E.map(e => K.f(a.por[e])).filter(isFinite);
      const enl = a.por[ordenE] ? `../reportes/${R[E.indexOf(ordenE)].id}/index.html#${a.por[ordenE].slug}` : "#";
      g += `<a href="${enl}"><text x="${m.l - 8}" y="${y + 4}" text-anchor="end" fill="#1f4e79">${esc(a.nombre)}</text></a>`;
      if (vs.length > 1) g += `<line x1="${X(Math.min(...vs))}" x2="${X(Math.max(...vs))}" y1="${y}" y2="${y}" stroke="#ccc" stroke-width="2"/>`;
      E.forEach(e => { const v = K.f(a.por[e]); if (!isFinite(v)) return;
        g += `<circle cx="${X(v)}" cy="${y}" r="${e === REC ? 5.5 : 4.5}" fill="${col(e)}" stroke="#fff" stroke-width="1.5"><title>${esc(a.nombre)} · ${e}: ${K.fmt(v)}</title></circle>`; });
    });
    $("nota-met").textContent = K.nota + ` Sorted by run ${ordenE}; a name opens it in that run's report. Hover a dot for its value.`;
    $("g-ag").innerHTML = svg(W, H, g) + `<div class="ley">${leyenda(E.map(e => [col(e), e === REC ? `${e} (recommended)` : e]), true)}</div>`;
  }
  botones($("b-met"), Object.entries(MET).map(([k, v]) => [k, v.t]), met, v => { met = v; gAg(); });
  gAg();

  // 7 · casos de Pedro
  $("casos").innerHTML = [].concat(M.casos).map(cs => { const a = M.aglos.find(x => x.ag === cs); if (!a) return "";
    return `<div><h3>${esc(a.nombre)}</h3><div class="tw"><table class="tab"><tr><th class="t">run</th><th>GISD30 2020</th><th>corrected 2020</th><th>corr. / GISD30</th><th>growth 1990–2020</th><th>leapfrog</th><th>disappears</th></tr>`
      + E.map(e => { const x = a.por[e]; return tr(e, etqCel(e) + `<td>${f1(x.g20)}</td><td>${f1(x.c20)}</td><td>${pc(x.c20 / x.g20)}</td><td>${pc((x.c20 - x.c90) / x.c90)}</td><td>${pc(x.sal / x.nuevo)}</td><td>${f1(x.sac)}</td>`); }).join("")
      + `</table></div></div>`; }).join("");

  // 8 · lectura (markdown sencillo: titulos ###, vinetas, negrita, codigo)
  (function () {
    let h = "", lista = false;
    [].concat(M.lectura).forEach(l => {
      if (/^## /.test(l)) return;
      if (/^- /.test(l)) { if (!lista) { h += "<ul>"; lista = true; } h += `<li>${md(l.slice(2))}</li>`; return; }
      if (lista) { h += "</ul>"; lista = false; }
      if (/^### /.test(l)) h += `<h3>${md(l.slice(4))}</h3>`; else if (l.trim()) h += `<p>${md(l)}</p>`;
    });
    if (lista) h += "</ul>";
    $("lectura").innerHTML = h || `<p class="nota">No reading for this set of runs.</p>`;
  })();
})();
