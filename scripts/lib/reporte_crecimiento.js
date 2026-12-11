// Reporte local del paso 49 (scripts/49_reporte_crecimiento.R lo copia como reporte.js junto a index.html y datos.js).
// Lee window.REP (numeros de los 31 aglomerados de una corrida, escritos por 49 desde los archivos de los pasos 43-44).
// Parte 1: los aglomerados juntos. Parte 2: uno a eleccion, con mapas. Los graficos son SVG con <title> (pasaje del puntero).
(function () {
  const R = window.REP; ["cambios", "otras", "faltan", "orden"].forEach(k => R[k] = [].concat(R[k] || []));
  const A = R.anios, P = R.periodos, C = R.colores, N = R.nombres, TIP = R.tipos.slice(0, 3);
  const BASE = "#d4d4d4";   // ya construido en el primer anio: gris neutro, no es un tono de la paleta
  const $ = id => document.getElementById(id);
  const f1 = x => (Math.round(x * 10) / 10).toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  const f0 = x => Math.round(x).toLocaleString("en-US");
  const pc = (x, t) => t > 0 ? Math.round(100 * x / t) + " %" : "–";
  const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;");
  const per = p => p.replace("_", "–");
  const svg = (w, h, c) => `<svg viewBox="0 0 ${w} ${h}" width="100%" style="max-width:${w}px;min-width:${Math.min(w, 560)}px;display:block">${c}</svg>`;
  const leyenda = it => it.map(([c, t]) => `<span class="li"><i style="background:${c}"></i>${esc(t)}</span>`).join("");
  const paso = mx => { const e = Math.pow(10, Math.floor(Math.log10(mx || 1))); const k = mx / e; return (k > 5 ? 2 : k > 2 ? 1 : 0.5) * e; };
  const grilla = (x0, x1, y0, mx, sc, fmt = f0) => { let g = ""; const st = paso(mx);
    for (let v = st; v <= mx * 1.001; v += st) { const y = y0 - v * sc; g += `<line x1="${x0}" x2="${x1}" y1="${y}" y2="${y}" stroke="#eee"/><text x="${x0 - 4}" y="${y + 4}" text-anchor="end" fill="#777">${fmt(v)}</text>`; }
    return g; };
  const botones = (el, items, actual, fn) => {
    el.innerHTML = items.map(([v, t]) => `<button type="button" data-v="${v}" class="${v === actual ? "on" : ""}">${t}</button>`).join("");
    el.querySelectorAll("button").forEach(b => b.onclick = () => { el.querySelectorAll("button").forEach(x => x.classList.toggle("on", x === b)); fn(b.dataset.v); });
  };
  const sumK = (o, ks) => ks.reduce((s, k) => s + (o[k] || 0), 0);
  const nuevo = t => t.inf + t.ext + t.sal;

  // ---------- total de los 31 (misma forma que un aglomerado) ----------
  const ag = R.orden.map(s => R.aglos[s]);
  const T = { gisd: {}, corr: {}, flujos: {}, tip: {}, construido: {} };
  A.forEach(y => {
    T.gisd[y] = ag.reduce((s, d) => s + d.gisd[y], 0); T.corr[y] = ag.reduce((s, d) => s + d.corr[y], 0);
    T.construido[y] = ag.reduce((s, d) => s + d.construido[y], 0);
    const F = { bb: 0, road: 0, rem: {}, add: {} };
    ag.forEach(d => { const f = d.flujos[y]; F.bb += f.bb; F.road += f.road;
      ["rem", "add"].forEach(k => Object.entries(f[k] || {}).forEach(([c, v]) => F[k][c] = (F[k][c] || 0) + v)); });
    T.flujos[y] = F;
  });
  P.forEach(p => { T.tip[p] = {}; ["inf", "ext", "sal", "amb", "sac"].forEach(k => T.tip[p][k] = ag.reduce((s, d) => s + d.tip[p][k], 0)); });

  // ---------- cabecera ----------
  $("gen").textContent = "generated " + R.generado;
  let cab = `<p class="nota">${ag.length} of 31 agglomerations in this run`;
  if (R.faltan.length) cab += ` · <b>missing: ${R.faltan.map(esc).join(", ")}</b>`;
  cab += "."; if (R.base) cab += ` Rules: based on <code>${esc(R.base)}</code>`;
  if (R.cambios.length) cab += ", changes: " + R.cambios.map(esc).join("; ");
  cab += "</p>";
  if (R.otras.length) cab += `<p class="nota">Other runs: ${R.otras.map(o => `<a href="../${o}/index.html">${esc(o)}</a>`).join(" · ")}</p>`;
  $("cab").innerHTML = cab;

  // ---------- tiles ----------
  (function () {
    const t = T.tip["1990_2020"], n = nuevo(t), c0 = T.corr[1990], c1 = T.corr[2020];
    const tile = (v, s) => `<div class="tile"><b>${v}</b><span>${s}</span></div>`;
    $("tiles").innerHTML = tile(f0(c1) + " km²", `corrected built-up 2020 (GISD30: ${f0(T.gisd[2020])} km²)`)
      + tile(f0(c0) + " km²", `corrected built-up 1990 (GISD30: ${f0(T.gisd[1990])} km²)`)
      + tile("+" + pc(c1 - c0, c0), `growth 1990–2020: +${f0(c1 - c0)} km²`)
      + tile(f0(n) + " km²", `new built-up 1990–2020: infill ${pc(t.inf, n)}, extension ${pc(t.ext, n)}, leapfrog ${pc(t.sal, n)}`);
  })();

  // ---------- graficos de un objeto D (total o aglomerado) ----------
  function gConstruido(D, el) {
    const W = 680, H = 240, m = { l: 56, r: 10, t: 16, b: 28 }, bw = 34;
    const mx = Math.max(...A.map(y => Math.max(D.gisd[y], D.corr[y]))) * 1.12, sc = (H - m.t - m.b) / mx, y0 = H - m.b;
    let g = grilla(m.l, W - m.r, y0, mx, sc); const gx = (W - m.l - m.r) / A.length;
    A.forEach((y, i) => {
      const cx = m.l + gx * (i + 0.5);
      [["gisd", -1, C.gisd, "GISD30"], ["corr", 1, C.corr, "corrected"]].forEach(([k, s, col, t]) => {
        const v = D[k][y], hh = v * sc, x = cx + (s < 0 ? -bw - 1 : 1);
        g += `<rect x="${x}" y="${y0 - hh}" width="${bw}" height="${hh}" rx="3" fill="${col}"><title>${t} ${y}: ${f1(v)} km²</title></rect>`
          + `<text x="${x + bw / 2}" y="${y0 - hh - 4}" text-anchor="middle" fill="#333" font-size="11">${v >= 1000 ? f0(v) : f1(v)}</text>`;
      });
      const d = D.corr[y] - D.gisd[y];
      g += `<text x="${cx}" y="${H - 8}" text-anchor="middle" fill="#333">${y} <tspan fill="#777">(${d >= 0 ? "+" : "−"}${f1(Math.abs(d))})</tspan></text>`;
    });
    g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0}" y2="${y0}" stroke="#bbb"/>`;
    $(el).innerHTML = svg(W, H, g) + `<div class="ley">${leyenda([[C.gisd, "GISD30"], [C.corr, "corrected by the rules"]])} · km²; in brackets, corrected minus GISD30</div>`;
  }

  function gReglas(D, el) {
    const W = 680, H = 280, m = { l: 56, r: 10, t: 14, b: 26 }, bw = 52, REM = R.orden_rem, ADD = R.orden_add;
    const mxA = Math.max(...A.map(y => sumK(D.flujos[y].add, ADD)), 0.001), mxR = Math.max(...A.map(y => sumK(D.flujos[y].rem, REM)), 0.001);
    const sc = (H - m.t - m.b) / (mxA + mxR) / 1.08, y0 = m.t + mxA * sc * 1.04, st = paso(Math.max(mxA, mxR));
    let g = "";
    for (let v = st; v <= mxA * 1.001; v += st) g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0 - v * sc}" y2="${y0 - v * sc}" stroke="#eee"/><text x="${m.l - 4}" y="${y0 - v * sc + 4}" text-anchor="end" fill="#777">+${f0(v)}</text>`;
    for (let v = st; v <= mxR * 1.001; v += st) g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0 + v * sc}" y2="${y0 + v * sc}" stroke="#eee"/><text x="${m.l - 4}" y="${y0 + v * sc + 4}" text-anchor="end" fill="#777">−${f0(v)}</text>`;
    const gx = (W - m.l - m.r) / A.length;
    A.forEach((y, i) => {
      const x = m.l + gx * (i + 0.5) - bw / 2, F = D.flujos[y]; let up = y0, dn = y0;
      ADD.forEach(k => { const v = F.add[k] || 0; if (!v) return; const hh = v * sc; up -= hh;
        g += `<rect x="${x}" y="${up}" width="${bw}" height="${Math.max(hh - 1, 0.5)}" fill="${C[k]}"><title>${y} · added, ${N[k]}: ${f1(v)} km²</title></rect>`; });
      REM.forEach(k => { const v = F.rem[k] || 0; if (!v) return; const hh = v * sc;
        g += `<rect x="${x}" y="${dn + 1}" width="${bw}" height="${Math.max(hh - 1, 0.5)}" fill="${C[k]}"><title>${y} · removed, ${N[k]}: ${f1(v)} km²</title></rect>`; dn += hh; });
      g += `<text x="${x + bw / 2}" y="${up - 4}" text-anchor="middle" fill="#333">+${f1(sumK(F.add, ADD))}</text>`
        + `<text x="${x + bw / 2}" y="${dn + 13}" text-anchor="middle" fill="#333">−${f1(sumK(F.rem, REM))}</text>`
        + `<text x="${x + bw / 2}" y="${H - 6}" text-anchor="middle" fill="#333">${y}</text>`;
    });
    g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0}" y2="${y0}" stroke="#555"/>`;
    const usados = REM.concat(ADD).filter(k => A.some(y => (D.flujos[y].rem[k] || 0) + (D.flujos[y].add[k] || 0) > 0));
    $(el).innerHTML = svg(W, H, g) + `<div class="ley">${leyenda(usados.map(k => [C[k], N[k]]))} · km²; above the line added, below removed</div>`;
  }

  function sankey(D, el, anio) {
    const F = D.flujos[anio], W = 680, REM = R.orden_rem.filter(k => F.rem[k] > 0), ADD = R.orden_add.filter(k => F.add[k] > 0);
    const remT = sumK(F.rem, REM), addT = sumK(F.add, ADD), b0 = F.bb + F.road + remT, keep = F.bb + F.road, b1 = keep + addT;
    const y0 = 10, Hs = 300, gap = 18, tot = b0 + addT, k = tot ? (Hs - (addT && b0 ? gap : 0)) / tot : 0, h = v => v * k;
    const xL = 200, xR = W - 200, nw = 12, xm = (xL + nw + xR) / 2;
    const banda = (ya, yb, t, col, ttl) => { if (t <= 0) return ""; const tt = Math.max(t, 0.8), x0 = xL + nw;
      return `<path d="M${x0},${ya} C${xm},${ya} ${xm},${yb} ${xR},${yb} L${xR},${yb + tt} C${xm},${yb + tt} ${xm},${ya + tt} ${x0},${ya + tt} Z" fill="${col}" fill-opacity=".6" stroke="${col}" stroke-width=".4"><title>${ttl}</title></path>`; };
    const nodo = (x, y, t, a, b, izq, col) => t <= 0 ? "" : `<rect x="${x}" y="${y}" width="${nw}" height="${Math.max(t, 1)}" fill="${col}"/>`
      + `<text x="${izq ? x - 6 : x + nw + 6}" y="${y + Math.max(t, 1) / 2 - 2}" text-anchor="${izq ? "end" : "start"}" fill="#222" font-weight="600">${a}</text>`
      + `<text x="${izq ? x - 6 : x + nw + 6}" y="${y + Math.max(t, 1) / 2 + 12}" text-anchor="${izq ? "end" : "start"}" fill="#666">${b}</text>`;
    const yLN = y0 + h(b0) + (addT && b0 ? gap : 0), yRN = y0 + h(b1) + (remT && b1 ? gap : 0);
    let g = nodo(xL, y0, h(b0), `GISD30 built-up ${anio}`, `${f1(b0)} km²`, true, C.gisd)
      + nodo(xL, yLN, h(addT), "not built in GISD30", `${f1(addT)} km² become built`, true, "#999")
      + nodo(xR, y0, h(b1), `Corrected built-up ${anio}`, `${f1(b1)} km²`, false, C.corr)
      + nodo(xR, yRN, h(remT), "not built after the rules", `${f1(remT)} km² removed`, false, "#999");
    g += banda(y0, y0, h(F.bb), C.corr, `kept: ${f1(F.bb)} km² (${pc(F.bb, b0)} of GISD30)`);
    if (F.road) g += banda(y0 + h(F.bb), y0 + h(F.bb), h(F.road), C.od, `${N.od}: ${f1(F.road)} km² (${pc(F.road, b0)} of GISD30)`);
    let a = y0 + h(keep), b = yRN;
    REM.forEach(c => { g += banda(a, b, h(F.rem[c]), C[c], `removed, ${N[c]}: ${f1(F.rem[c])} km² (${pc(F.rem[c], b0)} of GISD30)`); a += h(F.rem[c]); b += h(F.rem[c]); });
    a = yLN; b = y0 + h(keep);
    ADD.forEach(c => { g += banda(a, b, h(F.add[c]), C[c], `added, ${N[c]}: ${f1(F.add[c])} km²`); a += h(F.add[c]); b += h(F.add[c]); });
    const H = Math.max(yLN + h(addT), yRN + h(remT)) + 12;
    const fila = (c, v, sg) => `<tr><td><i style="background:${C[c]}"></i>${esc(N[c])}</td><td>${sg}${f1(v)}</td><td>${pc(v, b0)}</td></tr>`;
    $(el).innerHTML = svg(W, H, g) + `<table class="tab"><tr><th>change, ${anio}</th><th>km²</th><th>% of GISD30</th></tr>${fila("bb", F.bb, "")}${F.road ? fila("od", F.road, "") : ""}`
      + REM.map(c => fila(c, F.rem[c], "−")).join("") + ADD.map(c => fila(c, F.add[c], "+")).join("") + `</table>`;
  }

  function gNuevo(D, el1, el2) {
    const W = 680, H = 250, m = { l: 56, r: 10, t: 16, b: 26 }, bw = 70;
    const tot = p => nuevo(D.tip[p]);
    const mx = Math.max(...P.map(tot), 0.001) * 1.1, sc = (H - m.t - m.b) / mx, y0 = H - m.b, gx = (W - m.l - m.r) / P.length;
    let g = grilla(m.l, W - m.r, y0, mx, sc);
    P.forEach((p, i) => {
      const x = m.l + gx * (i + 0.5) - bw / 2; let y = y0;
      TIP.forEach(t => { const v = D.tip[p][t.k], hh = v * sc; y -= hh;
        g += `<rect x="${x}" y="${y + 1}" width="${bw}" height="${Math.max(hh - 2, 0.5)}" fill="${t.c}"><title>${per(p)} · ${t.t}: ${f1(v)} km² (${pc(v, tot(p))})</title></rect>`;
        if (hh > 15) g += `<text x="${x + bw / 2}" y="${y + hh / 2 + 4}" text-anchor="middle" fill="#fff">${pc(v, tot(p))}</text>`; });
      g += `<text x="${x + bw / 2}" y="${y - 4}" text-anchor="middle" fill="#333">${f1(tot(p))}</text><text x="${x + bw / 2}" y="${H - 8}" text-anchor="middle" fill="#333">${per(p)}</text>`;
    });
    g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0}" y2="${y0}" stroke="#bbb"/>`;
    $(el1).innerHTML = svg(W, H, g) + `<div class="ley">${leyenda(TIP.map(t => [t.c, t.t]))} · new built-up in km²; labels: share of the period's new built-up</div>`;
    const dec = P.filter(p => p !== "1990_2020"), H2 = 200, mx2 = Math.max(...dec.map(p => tot(p) / 10), 0.001) * 1.15, sc2 = (H2 - m.t - m.b) / mx2, y2 = H2 - m.b;
    let g2 = grilla(m.l, W - m.r, y2, mx2, sc2, f1); const gx2 = (W - m.l - m.r) / dec.length;
    dec.forEach((p, i) => {
      const x = m.l + gx2 * (i + 0.5) - bw / 2; let y = y2;
      TIP.forEach(t => { const v = D.tip[p][t.k] / 10, hh = v * sc2; y -= hh;
        g2 += `<rect x="${x}" y="${y + 1}" width="${bw}" height="${Math.max(hh - 2, 0.5)}" fill="${t.c}"><title>${per(p)} · ${t.t}: ${f1(v)} km² a year</title></rect>`; });
      g2 += `<text x="${x + bw / 2}" y="${y - 4}" text-anchor="middle" fill="#333">${f1(tot(p) / 10)}</text><text x="${x + bw / 2}" y="${H2 - 8}" text-anchor="middle" fill="#333">${per(p)}</text>`;
    });
    g2 += `<line x1="${m.l}" x2="${W - m.r}" y1="${y2}" y2="${y2}" stroke="#bbb"/>`;
    $(el2).innerHTML = svg(W, H2, g2) + `<div class="ley">km² of new built-up a year, by decade</div>`;
  }

  // ---------- parte 1 ----------
  gConstruido(T, "t-g1");
  let anioT = String(A[A.length - 1]);
  botones($("t-anios"), A.map(a => [String(a), String(a)]), anioT, v => { anioT = v; sankey(T, "t-sankey", v); });
  sankey(T, "t-sankey", anioT);
  gNuevo(T, "t-g3", "t-g4");

  // cada aglomerado: lo que ya estaba al inicio del periodo + lo nuevo por tipo (km2), o el reparto de lo nuevo (%)
  let modo = "km", perA = "1990_2020";
  function gAglos() {
    const W = 860, fh = 22, m = { l: 230, r: 120, t: 8, b: 26 };
    const orden = R.orden.slice().sort((a, b) => R.aglos[b].corr[2020] - R.aglos[a].corr[2020]);
    const H = m.t + m.b + fh * orden.length, an = W - m.l - m.r;
    const fin = s => { const t = R.aglos[s].tip[perA]; return t.amb + nuevo(t); };
    const mx = modo === "km" ? Math.max(...orden.map(fin)) : 1, sc = an / mx;
    let g = "";
    const st = modo === "km" ? paso(mx) : 0.25;
    for (let v = 0; v <= mx * 1.001; v += st) { const x = m.l + v * sc;
      g += `<line x1="${x}" x2="${x}" y1="${m.t}" y2="${H - m.b}" stroke="#eee"/><text x="${x}" y="${H - 8}" text-anchor="middle" fill="#777">${modo === "km" ? f0(v) : Math.round(v * 100) + " %"}</text>`; }
    orden.forEach((s, i) => {
      const d = R.aglos[s], t = d.tip[perA], n = nuevo(t), y = m.t + i * fh + 3, hh = fh - 6;
      g += `<g class="clicable" data-s="${s}" style="cursor:pointer"><rect x="0" y="${y - 3}" width="${W}" height="${fh}" fill="transparent"/>`
        + `<text x="${m.l - 8}" y="${y + hh / 2 + 4}" text-anchor="end" fill="#222">${esc(d.nombre)}</text>`;
      let x = m.l;
      const seg = (v, col, ttl) => { const w = v * sc; if (w > 0) g += `<rect x="${x}" y="${y}" width="${Math.max(w - 2, 0.5)}" height="${hh}" rx="${w > 6 ? 2 : 0}" fill="${col}"><title>${esc(d.nombre)} · ${ttl}</title></rect>`; x += w; };
      if (modo === "km") {
        seg(t.amb, BASE, `built in ${perA.slice(0, 4)} and still built: ${f1(t.amb)} km²`);
        TIP.forEach(tp => seg(t[tp.k], tp.c, `${tp.t} ${per(perA)}: ${f1(t[tp.k])} km² (${pc(t[tp.k], n)} of the new)`));
        const c0 = d.corr[perA.slice(0, 4)], c1 = d.corr[perA.slice(5)];
        g += `<text x="${x + 6}" y="${y + hh / 2 + 4}" fill="#333">${f1(fin(s))} <tspan fill="#777">(${c1 >= c0 ? "+" : "−"}${pc(Math.abs(c1 - c0), c0)})</tspan></text>`;
      } else {
        TIP.forEach(tp => { const v = n > 0 ? t[tp.k] / n : 0; const x0 = x; seg(v, tp.c, `${tp.t} ${per(perA)}: ${f1(t[tp.k])} km² (${pc(t[tp.k], n)} of the new)`);
          if (v * sc > 34) g += `<text x="${x0 + v * sc / 2}" y="${y + hh / 2 + 4}" text-anchor="middle" fill="#fff">${pc(t[tp.k], n)}</text>`; });
        g += `<text x="${x + 6}" y="${y + hh / 2 + 4}" fill="#777">${f1(n)} km²</text>`;
      }
      g += `</g>`;
    });
    const ley = modo === "km"
      ? leyenda([[BASE, `built in ${perA.slice(0, 4)} and still built`]].concat(TIP.map(t => [t.c, t.t]))) + ` · km² inside the final boundary at the end of ${per(perA)}; in brackets, growth of the corrected built-up over the period (same as the table)`
      : leyenda(TIP.map(t => [t.c, t.t])) + ` · share of the new built-up of ${per(perA)}; on the right, the new built-up in km²`;
    $("t-aglos").innerHTML = svg(W, H, g) + `<div class="ley">${ley}. Click a bar to open the agglomeration.</div>`;
    $("t-aglos").querySelectorAll("g.clicable").forEach(e => e.onclick = () => abrir(e.dataset.s));
  }
  botones($("t-modo"), [["km", "km²"], ["pc", "% of the new"]], modo, v => { modo = v; gAglos(); });
  botones($("t-per"), P.map(p => [p, per(p)]), perA, v => { perA = v; gAglos(); });
  gAglos();

  // tabla de los aglomerados
  (function () {
    const th = ["agglomeration", "boundary", "GISD30 1990", "corrected 1990", "GISD30 2020", "corrected 2020", "growth 1990–2020",
      "new 1990–2020", "infill", "extension", "leapfrog"];
    const fila = (nm, lim, d, s) => { const t = d.tip["1990_2020"], n = nuevo(t), c0 = d.corr[1990], c1 = d.corr[2020];
      return `<tr${s ? ` class="clic" data-s="${s}"` : ""}><td>${s ? esc(nm) : `<b>${esc(nm)}</b>`}</td><td>${esc(lim)}</td><td>${f1(d.gisd[1990])}</td><td>${f1(c0)}</td><td>${f1(d.gisd[2020])}</td><td>${f1(c1)}</td>`
        + `<td>+${f1(c1 - c0)} (${pc(c1 - c0, c0)})</td><td>${f1(n)}</td>` + TIP.map(tp => `<td>${f1(t[tp.k])} (${pc(t[tp.k], n)})</td>`).join("") + `</tr>`; };
    $("t-tabla").innerHTML = `<table class="tab"><tr>${th.map(x => `<th>${x}</th>`).join("")}</tr>`
      + R.orden.map(s => fila(R.aglos[s].nombre, R.aglos[s].limite, R.aglos[s], s)).join("") + fila(`All ${ag.length}`, "", T, null) + `</table>`;
    $("t-tabla").querySelectorAll("tr.clic").forEach(e => e.onclick = () => abrir(e.dataset.s));
  })();

  // ---------- parte 2: un aglomerado ----------
  const ESRI = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}";
  const base = m => L.tileLayer(ESRI, { maxZoom: 19, attribution: "Imagery: Esri, Maxar, Earthstar Geographics" }).addTo(m);
  const m1 = L.map("m1", { zoomSnap: 0.25 }), m2 = L.map("m2", { zoomSnap: 0.25 }); base(m1); base(m2);
  const pI = m1.createPane("izq"), pD = m1.createPane("der"); pI.style.zIndex = 410; pD.style.zIndex = 410;
  const sw = $("sw"), linea = $("linea"), op1 = $("op1"), op2 = $("op2");
  let D = null, anio = String(A[A.length - 1]), perM = P[P.length - 1], oI = null, oD = null, o2 = null, l1 = null, l2 = null;
  const recorte = () => {
    const sz = m1.getSize(), x = sz.x * Number(sw.value);
    const nw = m1.containerPointToLayerPoint([0, 0]), se = m1.containerPointToLayerPoint(sz), cx = nw.x + x;
    pI.style.clip = `rect(${nw.y}px, ${cx}px, ${se.y}px, ${nw.x}px)`; pD.style.clip = `rect(${nw.y}px, ${se.x}px, ${se.y}px, ${cx}px)`;
    linea.style.left = x + "px";
  };
  const capas1 = () => {
    const op = 1 - op1.value / 100;
    if (oI) m1.removeLayer(oI); if (oD) m1.removeLayer(oD);
    oI = L.imageOverlay(D.dir + `gisd_${anio}.png`, D.bounds, { pane: "izq", opacity: op, className: "pix" }).addTo(m1);
    oD = L.imageOverlay(D.dir + `corr_${anio}.png`, D.bounds, { pane: "der", opacity: op, className: "pix" }).addTo(m1);
    $("et-izq").textContent = `GISD30 ${anio}: ${f1(D.gisd[anio])} km²`; $("et-der").textContent = `Corrected ${anio}: ${f1(D.corr[anio])} km²`;
    recorte();
  };
  const capas2 = () => { if (o2) m2.removeLayer(o2); o2 = L.imageOverlay(D.dir + `tip_${perM}.png`, D.bounds, { opacity: 1 - op2.value / 100, className: "pix" }).addTo(m2); };
  m1.on("move zoom resize viewreset", recorte); sw.oninput = recorte; L.DomEvent.disableClickPropagation(sw);
  op1.oninput = () => { const op = 1 - op1.value / 100; if (oI) oI.setOpacity(op); if (oD) oD.setOpacity(op); };
  op2.oninput = () => { if (o2) o2.setOpacity(1 - op2.value / 100); };
  botones($("a-anios"), A.map(a => [String(a), String(a)]), anio, v => { anio = v; capas1(); sankey(D, "a-sankey", anio); });
  botones($("a-per"), P.map(p => [p, per(p)]), perM, v => { perM = v; capas2(); });
  $("ley2").innerHTML = leyenda(R.tipos.map(t => [t.c, t.t])) + " · on the map";

  function tablas() {
    const fy = k => A.map(y => D[k][y]);
    const cab = `<tr><th>km²</th>${A.map(y => `<th>${y}</th>`).join("")}</tr>`;
    $("a-cmp").innerHTML = `<table class="tab">${cab}<tr><td>GISD30</td>${fy("gisd").map(v => `<td>${f1(v)}</td>`).join("")}</tr>`
      + `<tr><td>corrected</td>${fy("corr").map(v => `<td>${f1(v)}</td>`).join("")}</tr>`
      + `<tr><td>difference</td>${A.map(y => { const d = D.corr[y] - D.gisd[y]; return `<td>${d >= 0 ? "+" : "−"}${f1(Math.abs(d))}</td>`; }).join("")}</tr>`
      + `<tr><td>urban extent of the corrected layer</td>${fy("mancha").map(v => `<td>${f1(v)}</td>`).join("")}</tr></table>`;
    let tp = `<table class="tab"><tr><th>period</th><th>infill</th><th>extension</th><th>leapfrog</th><th>new, total</th><th>km² a year</th><th>removed by a rule</th></tr>`;
    P.forEach(p => { const t = D.tip[p], n = nuevo(t), an = +p.slice(5) - +p.slice(0, 4);
      tp += `<tr><td>${per(p)}</td>${TIP.map(x => `<td>${f1(t[x.k])} (${pc(t[x.k], n)})</td>`).join("")}<td>${f1(n)}</td><td>${f1(n / an)}</td><td>${f1(t.sac)}</td></tr>`; });
    $("a-tip").innerHTML = tp + `</table>`;
    const et = ["start (GISD30)", "after rule 0", "after rule 1", "after rule 2", "after rule 3"];
    let ps = cab.replace("km²", "layer");
    et.forEach((e, j) => { ps += `<tr><td>${e}</td>${A.map(y => { const x = D.pasos[y]; let s = f1(x.cb[j] + x.ob[j]);
      if (j > 0) s += ` <small>(+${f1(x.add[j])} / −${f1(x.rem[j])})</small>`; return `<td>${s}</td>`; }).join("")}</tr>`; });
    $("a-pasos").innerHTML = `<table class="tab">${ps}</table>`;
  }

  function abrir(s, ir = true) {
    D = R.aglos[s]; $("sel").value = s; $("a-lim").textContent = "boundary " + D.limite;
    [[m1, "l1"], [m2, "l2"]].forEach(([m, k]) => {
      const prev = k === "l1" ? l1 : l2; if (prev) m.removeLayer(prev);
      const l = L.geoJSON(D.geo, { interactive: false, style: { color: "#fff", weight: 2, dashArray: "6 5", fill: false } }).addTo(m);
      if (k === "l1") l1 = l; else l2 = l;
      m.invalidateSize(); m.fitBounds(l.getBounds());
    });
    capas1(); capas2();
    gConstruido(D, "a-g1"); gReglas(D, "a-g2"); sankey(D, "a-sankey", anio); gNuevo(D, "a-g3", "a-g4"); tablas();
    if (ir) $("ag").scrollIntoView({ behavior: "smooth" });
    try { history.replaceState(null, "", "#" + s); } catch (e) { }
  }
  $("sel").innerHTML = R.orden.map(s => `<option value="${s}">${esc(R.aglos[s].nombre)}</option>`).join("");
  $("sel").onchange = e => abrir(e.target.value);
  const h = decodeURIComponent(location.hash.slice(1));
  abrir(R.aglos[h] ? h : R.orden[0], !!R.aglos[h]);
})();
