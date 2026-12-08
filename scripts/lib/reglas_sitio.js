// Pagina de un aglomerado en la seccion "GISD30 corrected by rules" del sitio (la copia el paso 45 a docs/assets/reglas/).
// Lee window.RG (los numeros del aglomerado, escritos por 45 desde los archivos de los pasos 43-44) y arma:
//   parte 1: mapa con barra para comparar GISD30 (rojo) y el corregido (azul) por anio, graficos y sankey
//   parte 2: mapa de la tipologia por periodo y sus graficos
(function () {
  const D = window.RG, U = D.url, B = D.bounds;
  const $ = id => document.getElementById(id);
  const f1 = x => (Math.round(x * 10) / 10).toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  const pc = (x, t) => t > 0 ? Math.round(100 * x / t) + " %" : "";
  const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;");
  const C = D.colores, N = D.nombres;
  const ESRI = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}";
  const base = m => L.tileLayer(ESRI, { maxZoom: 19, attribution: "Imagery: Esri, Maxar, Earthstar Geographics" }).addTo(m);
  const limite = m => fetch(U + "limite.geojson").then(r => r.json()).then(g => {
    const l = L.geoJSON(g, { interactive: false, style: { color: "#fff", weight: 2, dashArray: "6 5", fill: false } }).addTo(m);
    m.fitBounds(l.getBounds());
  });
  const botones = (el, items, actual, fn) => {
    el.innerHTML = items.map(([v, t]) => `<button type="button" data-v="${v}" class="${v === actual ? "on" : ""}">${t}</button>`).join("");
    el.querySelectorAll("button").forEach(b => b.onclick = () => { el.querySelectorAll("button").forEach(x => x.classList.toggle("on", x === b)); fn(b.dataset.v); });
  };
  const leyenda = items => items.map(([c, t]) => `<span class="rg-li"><i style="background:${c}"></i>${t}</span>`).join("");

  // ---------- parte 1: mapa con barra ----------
  const m1 = L.map("rg-m1", { zoomSnap: 0.25 }); base(m1); m1.fitBounds(B); limite(m1);
  const pI = m1.createPane("rgIzq"), pD = m1.createPane("rgDer"); pI.style.zIndex = 410; pD.style.zIndex = 410;
  const sw = $("rg-sw"), linea = $("rg-linea"), op1 = $("rg-op1");
  let oI = null, oD = null, anio = String(D.anios[D.anios.length - 1]);
  const recorte = () => {
    const sz = m1.getSize(), x = sz.x * Number(sw.value);
    const nw = m1.containerPointToLayerPoint([0, 0]), se = m1.containerPointToLayerPoint(sz), cx = nw.x + x;
    pI.style.clip = `rect(${nw.y}px, ${cx}px, ${se.y}px, ${nw.x}px)`;
    pD.style.clip = `rect(${nw.y}px, ${se.x}px, ${se.y}px, ${cx}px)`;
    linea.style.left = x + "px";
  };
  const capas1 = () => {
    const op = 1 - op1.value / 100;
    if (oI) m1.removeLayer(oI); if (oD) m1.removeLayer(oD);
    oI = L.imageOverlay(U + `gisd_${anio}.png`, B, { pane: "rgIzq", opacity: op, className: "rg-pix" }).addTo(m1);
    oD = L.imageOverlay(U + `corr_${anio}.png`, B, { pane: "rgDer", opacity: op, className: "rg-pix" }).addTo(m1);
    $("rg-et-izq").textContent = `GISD30 ${anio}: ${f1(D.gisd[anio])} km²`;
    $("rg-et-der").textContent = `Corrected ${anio}: ${f1(D.corr[anio])} km²`;
    recorte();
  };
  m1.on("move zoom resize viewreset", recorte); sw.oninput = recorte;
  op1.oninput = () => { const op = 1 - op1.value / 100; if (oI) oI.setOpacity(op); if (oD) oD.setOpacity(op); };
  L.DomEvent.disableClickPropagation(sw);
  botones($("rg-anios"), D.anios.map(a => [String(a), String(a)]), anio, v => { anio = v; capas1(); sankey(); });
  capas1();

  // ---------- graficos (SVG, con <title> para el pasaje del puntero) ----------
  const svg = (w, h, cuerpo) => `<svg viewBox="0 0 ${w} ${h}" width="100%" style="max-width:${w}px;display:block;font:12px system-ui,sans-serif">${cuerpo}</svg>`;
  const eje = (x0, x1, y, txt) => `<line x1="${x0}" x2="${x1}" y1="${y}" y2="${y}" stroke="#bbb"/>` + (txt || "");
  const paso = mx => { const e = Math.pow(10, Math.floor(Math.log10(mx || 1))); const k = mx / e; return (k > 5 ? 2 : k > 2 ? 1 : 0.5) * e; };
  const grilla = (x0, x1, y0, h, mx, sc, fmt = f1) => {
    let g = ""; const st = paso(mx);
    for (let v = st; v <= mx * 1.001; v += st) { const y = y0 - v * sc; g += `<line x1="${x0}" x2="${x1}" y1="${y}" y2="${y}" stroke="#eee"/><text x="${x0 - 4}" y="${y + 4}" text-anchor="end" fill="#777">${fmt(v)}</text>`; }
    return g;
  };

  // A · construido por anio: GISD30 y corregido
  (function () {
    const W = 640, H = 240, m = { l: 50, r: 10, t: 16, b: 28 }, a = D.anios, bw = 34;
    const mx = Math.max(...a.map(y => Math.max(D.gisd[y], D.corr[y]))) * 1.12, sc = (H - m.t - m.b) / mx, y0 = H - m.b;
    let g = grilla(m.l, W - m.r, y0, H, mx, sc, v => Math.round(v).toLocaleString("en-US"));
    const gx = (W - m.l - m.r) / a.length;
    a.forEach((y, i) => {
      const cx = m.l + gx * (i + 0.5);
      [["gisd", -1, C.gisd, "GISD30"], ["corr", 1, C.corr, "corrected"]].forEach(([k, s, col, t]) => {
        const v = D[k][y], hgt = v * sc, x = cx + (s < 0 ? -bw - 1 : 1);
        g += `<rect x="${x}" y="${y0 - hgt}" width="${bw}" height="${hgt}" rx="3" fill="${col}"><title>${t} ${y}: ${f1(v)} km²</title></rect>`
          + `<text x="${x + bw / 2}" y="${y0 - hgt - 4}" text-anchor="middle" fill="#333">${f1(v)}</text>`;
      });
      const d = D.corr[y] - D.gisd[y];
      g += `<text x="${cx}" y="${H - 8}" text-anchor="middle" fill="#333">${y} <tspan fill="#777">(${d >= 0 ? "+" : "−"}${f1(Math.abs(d))})</tspan></text>`;
    });
    $("rg-g1").innerHTML = svg(W, H, g + eje(m.l, W - m.r, y0)) + `<div class="rg-ley">${leyenda([[C.gisd, "GISD30"], [C.corr, "corrected by the rules"]])} · km² inside the boundary; in brackets, corrected minus GISD30</div>`;
  })();

  // B · lo que las reglas sacan (abajo) y suman (arriba), por causa y anio
  (function () {
    const W = 640, H = 280, m = { l: 50, r: 10, t: 14, b: 26 }, a = D.anios, bw = 52;
    const REM = D.orden_rem, ADD = D.orden_add;
    const sum = (o, ks) => ks.reduce((s, k) => s + (o[k] || 0), 0);
    const mxA = Math.max(...a.map(y => sum(D.flujos[y].add, ADD)), 0.001), mxR = Math.max(...a.map(y => sum(D.flujos[y].rem, REM)), 0.001);
    const sc = (H - m.t - m.b) / (mxA + mxR) / 1.08, y0 = m.t + mxA * sc * 1.04;
    let g = "";
    const st = paso(Math.max(mxA, mxR));
    for (let v = st; v <= mxA * 1.001; v += st) g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0 - v * sc}" y2="${y0 - v * sc}" stroke="#eee"/><text x="${m.l - 4}" y="${y0 - v * sc + 4}" text-anchor="end" fill="#777">+${Math.round(v)}</text>`;
    for (let v = st; v <= mxR * 1.001; v += st) g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0 + v * sc}" y2="${y0 + v * sc}" stroke="#eee"/><text x="${m.l - 4}" y="${y0 + v * sc + 4}" text-anchor="end" fill="#777">−${Math.round(v)}</text>`;
    const gx = (W - m.l - m.r) / a.length;
    a.forEach((y, i) => {
      const x = m.l + gx * (i + 0.5) - bw / 2, F = D.flujos[y];
      let up = y0, dn = y0;
      ADD.forEach(k => { const v = F.add[k] || 0; if (!v) return; const hh = v * sc; up -= hh;
        g += `<rect x="${x}" y="${up}" width="${bw}" height="${Math.max(hh - 1, 0.5)}" fill="${C[k]}"><title>${y} · added, ${N[k]}: ${f1(v)} km²</title></rect>`; });
      REM.forEach(k => { const v = F.rem[k] || 0; if (!v) return; const hh = v * sc;
        g += `<rect x="${x}" y="${dn + 1}" width="${bw}" height="${Math.max(hh - 1, 0.5)}" fill="${C[k]}"><title>${y} · removed, ${N[k]}: ${f1(v)} km²</title></rect>`; dn += hh; });
      g += `<text x="${x + bw / 2}" y="${up - 4}" text-anchor="middle" fill="#333">+${f1(sum(F.add, ADD))}</text>`
        + `<text x="${x + bw / 2}" y="${dn + 13}" text-anchor="middle" fill="#333">−${f1(sum(F.rem, REM))}</text>`
        + `<text x="${x + bw / 2}" y="${H - 6}" text-anchor="middle" fill="#333">${y}</text>`;
    });
    g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y0}" y2="${y0}" stroke="#555"/>`;
    const usados = REM.concat(ADD).filter(k => a.some(y => (D.flujos[y].rem[k] || 0) + (D.flujos[y].add[k] || 0) > 0));
    $("rg-g2").innerHTML = svg(W, H, g) + `<div class="rg-ley">${leyenda(usados.map(k => [C[k], N[k]]))} · km²; above the line added, below removed</div>`;
  })();

  // C · sankey del anio elegido: de GISD30 al corregido
  function sankey() {
    const F = D.flujos[anio], W = 640, REM = D.orden_rem.filter(k => F.rem[k] > 0), ADD = D.orden_add.filter(k => F.add[k] > 0);
    const remT = REM.reduce((s, k) => s + F.rem[k], 0), addT = ADD.reduce((s, k) => s + F.add[k], 0);
    const b0 = F.bb + F.road + remT, keep = F.bb + F.road, b1 = keep + addT;
    const y0 = 10, Hs = 300, gap = 18, tot = b0 + addT, k = tot ? (Hs - (addT && b0 ? gap : 0)) / tot : 0, h = v => v * k;
    const xL = 190, xR = W - 190, nw = 12, xm = (xL + nw + xR) / 2;
    const banda = (ya, yb, t, col, ttl) => t <= 0 ? "" : (() => { const tt = Math.max(t, 0.8), x0 = xL + nw;
      return `<path d="M${x0},${ya} C${xm},${ya} ${xm},${yb} ${xR},${yb} L${xR},${yb + tt} C${xm},${yb + tt} ${xm},${ya + tt} ${x0},${ya + tt} Z" fill="${col}" fill-opacity=".6" stroke="${col}" stroke-width=".4"><title>${ttl}</title></path>`; })();
    const nodo = (x, y, t, a, b, izq, col) => t <= 0 ? "" : `<rect x="${x}" y="${y}" width="${nw}" height="${Math.max(t, 1)}" fill="${col}"/>`
      + `<text x="${izq ? x - 6 : x + nw + 6}" y="${y + Math.max(t, 1) / 2 - 2}" text-anchor="${izq ? "end" : "start"}" fill="#222" font-weight="600">${a}</text>`
      + `<text x="${izq ? x - 6 : x + nw + 6}" y="${y + Math.max(t, 1) / 2 + 12}" text-anchor="${izq ? "end" : "start"}" fill="#666">${b}</text>`;
    const yLN = y0 + h(b0) + (addT && b0 ? gap : 0), yRN = y0 + h(b1) + (remT && b1 ? gap : 0);
    let g = nodo(xL, y0, h(b0), `GISD30 built-up ${anio}`, `${f1(b0)} km²`, true, C.gisd)
      + nodo(xL, yLN, h(addT), "not built in GISD30", `${f1(addT)} km² become built`, true, "#999")
      + nodo(xR, y0, h(b1), `Corrected built-up ${anio}`, `${f1(b1)} km²`, false, C.corr)
      + nodo(xR, yRN, h(remT), "not built after the rules", `${f1(remT)} km² removed`, false, "#999");
    g += banda(y0, y0, h(F.bb), C.corr, `kept: ${f1(F.bb)} km² (${pc(F.bb, b0)} of GISD30)`);
    if (F.road) g += banda(y0 + h(F.bb), y0 + h(F.bb), h(F.road), C.od, `${N.od}: ${f1(F.road)} km² (${pc(F.road, b0)} of GISD30), still built-up`);
    let a = y0 + h(keep), b = yRN;
    REM.forEach(c => { g += banda(a, b, h(F.rem[c]), C[c], `removed, ${N[c]}: ${f1(F.rem[c])} km² (${pc(F.rem[c], b0)} of GISD30)`); a += h(F.rem[c]); b += h(F.rem[c]); });
    a = yLN; b = y0 + h(keep);
    ADD.forEach(c => { g += banda(a, b, h(F.add[c]), C[c], `added, ${N[c]}: ${f1(F.add[c])} km²`); a += h(F.add[c]); b += h(F.add[c]); });
    const H = Math.max(yLN + h(addT), yRN + h(remT)) + 12;
    const fila = (c, v, sg) => `<tr><td><i style="background:${C[c]}"></i>${esc(N[c])}</td><td>${sg}${f1(v)} km²</td><td>${pc(v, b0)}</td></tr>`;
    $("rg-sankey").innerHTML = `<p class="rg-tit">From GISD30 to the corrected layer, ${anio}</p>` + svg(W, H, g)
      + `<table class="rg-tab"><tr><th>change</th><th>km²</th><th>% of GISD30</th></tr>${fila("bb", F.bb, "")}${F.road ? fila("od", F.road, "") : ""}`
      + REM.map(c => fila(c, F.rem[c], "−")).join("") + ADD.map(c => fila(c, F.add[c], "+")).join("") + `</table>`;
  }
  sankey();

  // ---------- parte 2: crecimiento ----------
  const m2 = L.map("rg-m2", { zoomSnap: 0.25 }); base(m2); m2.fitBounds(B); limite(m2);
  const op2 = $("rg-op2"); let o2 = null, per = D.periodos[0];
  const capas2 = () => {
    if (o2) m2.removeLayer(o2);
    o2 = L.imageOverlay(U + `tip_${per}.png`, B, { opacity: 1 - op2.value / 100, className: "rg-pix" }).addTo(m2);
  };
  op2.oninput = () => { if (o2) o2.setOpacity(1 - op2.value / 100); };
  botones($("rg-periodos"), D.periodos.map(p => [p, p.replace("_", "–")]), per, v => { per = v; capas2(); });
  $("rg-ley2").innerHTML = leyenda(D.tipos.map(t => [t.c, t.t]));
  capas2();

  // D · lo nuevo por periodo y tipo, en km2 y en partes
  (function () {
    const W = 640, H = 250, m = { l: 50, r: 10, t: 16, b: 26 }, P = D.periodos, T = D.tipos.slice(0, 3), bw = 70;
    const tot = p => T.reduce((s, t) => s + D.tip[p][t.k], 0);
    const mx = Math.max(...P.map(tot)) * 1.1, sc = (H - m.t - m.b) / mx, y0 = H - m.b, gx = (W - m.l - m.r) / P.length;
    let g = grilla(m.l, W - m.r, y0, H, mx, sc, v => Math.round(v).toLocaleString("en-US"));
    P.forEach((p, i) => {
      const x = m.l + gx * (i + 0.5) - bw / 2; let y = y0;
      T.forEach(t => { const v = D.tip[p][t.k], hh = v * sc; y -= hh;
        g += `<rect x="${x}" y="${y}" width="${bw}" height="${Math.max(hh - 1, 0.5)}" fill="${t.c}"><title>${p.replace("_", "–")} · ${t.t}: ${f1(v)} km² (${pc(v, tot(p))})</title></rect>`;
        if (hh > 14) g += `<text x="${x + bw / 2}" y="${y + hh / 2 + 4}" text-anchor="middle" fill="#fff">${pc(v, tot(p))}</text>`; });
      g += `<text x="${x + bw / 2}" y="${y - 4}" text-anchor="middle" fill="#333">${f1(tot(p))}</text><text x="${x + bw / 2}" y="${H - 8}" text-anchor="middle" fill="#333">${p.replace("_", "–")}</text>`;
    });
    $("rg-g3").innerHTML = svg(W, H, g + eje(m.l, W - m.r, y0)) + `<div class="rg-ley">${leyenda(T.map(t => [t.c, t.t]))} · new built-up in km², labels are the share of the period's new built-up</div>`;
    // ritmo: km2 nuevos por anio en cada decada
    const dec = P.filter(p => p !== "1990_2020"), H2 = 200, mx2 = Math.max(...dec.map(p => tot(p) / 10)) * 1.15, sc2 = (H2 - m.t - m.b) / mx2, y2 = H2 - m.b;
    let g2 = grilla(m.l, W - m.r, y2, H2, mx2, sc2); const gx2 = (W - m.l - m.r) / dec.length;
    dec.forEach((p, i) => {
      const x = m.l + gx2 * (i + 0.5) - bw / 2; let y = y2;
      T.forEach(t => { const v = D.tip[p][t.k] / 10, hh = v * sc2; y -= hh;
        g2 += `<rect x="${x}" y="${y}" width="${bw}" height="${Math.max(hh - 1, 0.5)}" fill="${t.c}"><title>${p.replace("_", "–")} · ${t.t}: ${f1(v)} km² a year</title></rect>`; });
      g2 += `<text x="${x + bw / 2}" y="${y - 4}" text-anchor="middle" fill="#333">${f1(tot(p) / 10)}</text><text x="${x + bw / 2}" y="${H2 - 8}" text-anchor="middle" fill="#333">${p.replace("_", "–")}</text>`;
    });
    $("rg-g4").innerHTML = svg(W, H2, g2 + eje(m.l, W - m.r, y2)) + `<div class="rg-ley">km² of new built-up a year, by decade</div>`;
  })();
})();
