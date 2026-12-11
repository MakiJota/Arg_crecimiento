// Paso 52: visor de las corridas lado a lado. Datos: window.MAP (mapas_datos.js, generado por 52_visor_metodos.R).
// Capas: ../reportes/<corrida>/capas/<slug>/{gisd,corr}_<anio>.png y tip_<periodo>.png (paso 49).
// Landsat: ../../../docs/visor/datos_v18/<slug>/landsat_<anio>.jpg (mismo marco que las capas).
(() => {
  const M = window.MAP;
  const ESRI = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}";
  const LANDSAT = "../../../docs/visor/datos_v18/";
  const $ = id => document.getElementById(id);
  const km = v => v == null ? "–" : v.toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 }) + " km²";
  const pc = (a, b) => (a == null || !b) ? "–" : Math.round(100 * a / b) + " %";
  const perTxt = p => p.replace("_", "–");
  const h = new URLSearchParams(location.hash.slice(1));
  const st = {
    ag: h.get("ag") || (M.aglos.find(a => a.ag === "salta") || M.aglos[0]).ag,
    modo: h.get("modo") || "cons", anio: +(h.get("anio") || 1990), per: h.get("per") || "1990_2020",
    fondo: h.get("fondo") || "esri", op: +(h.get("op") || 85),
    ver: h.get("ver") ? h.get("ver").split(",") : ["GISD30", ...M.corridas.map(c => c.etq)]
  };
  const guardar = () => { history.replaceState(null, "", "#" + new URLSearchParams({ ag: st.ag, modo: st.modo, anio: st.anio,
    per: st.per, fondo: st.fondo, op: st.op, ver: st.ver.join(",") })); };

  // --- controles ---
  $("sub").textContent = `${M.corridas.length} runs, ${M.aglos.length} agglomerations, all on the final boundary they were run on. ` +
    `Generated ${M.generado}. Built-up includes roads. Numbers are read from each run's report (step 49); none is typed in.`;
  M.aglos.forEach(a => $("ag").add(new Option(a.nombre, a.ag)));
  $("ag").value = st.ag;
  $("anio").innerHTML = M.anios.map(y => `<button data-v="${y}">${y}</button>`).join("");
  $("per").innerHTML = M.periodos.map(p => `<button data-v="${p}">${perTxt(p)}</button>`).join("");
  $("cols").innerHTML += ["GISD30", ...M.corridas.map(c => c.etq)].map(e =>
    `<label class="chk"><input type="checkbox" data-e="${e}"${st.ver.includes(e) ? " checked" : ""}>${e}</label>`).join("");
  $("op").value = st.op;
  const marcarSeg = (id, v, attr) => $(id).querySelectorAll("button").forEach(b => b.classList.toggle("on", b.dataset[attr] == v));

  // --- mapas ---
  let mapas = [], sinc = false;
  const paneles = () => [{ etq: "GISD30", gisd: true }, ...M.corridas].filter(c => st.ver.includes(c.etq));
  function construir() {
    mapas.forEach(m => m.mapa && m.mapa.remove()); mapas = [];
    const A = M.aglos.find(a => a.ag === st.ag), P = paneles();
    const n = P.length, cols = n <= 3 ? n : n <= 4 ? 2 : 3, filas = Math.ceil(n / cols);
    const alto = Math.max(260, Math.floor((window.innerHeight - $("rejilla").getBoundingClientRect().top - 40) / filas));
    $("rejilla").style.gridTemplateColumns = `repeat(${cols}, minmax(0, 1fr))`;
    $("rejilla").innerHTML = P.map((c, i) => `<div class="panel${c.etq === M.recomendada ? " rec" : ""}">
      <div class="cab"><div class="t"><span>${c.gisd ? "GISD30 as it comes" : "Run " + c.etq + (c.etq === M.recomendada ? " · recommended" : "")}</span><span class="v" id="v${i}"></span></div>
      <div class="d" title="${c.gisd ? "" : (c.cambios || []).join("; ")}">${c.gisd ? "before any rule (same in every run)" : (c.cambios || []).join("; ")}</div>
      <div class="n" id="n${i}"></div></div>
      <div class="mapa" id="m${i}" style="height:${alto}px"></div></div>`).join("");
    const ref = A.por[M.recomendada] || Object.values(A.por).slice(-1)[0];
    const fb = A.vista ? L.latLngBounds(A.vista) : M.geo[ref.slug] ? L.geoJSON(M.geo[ref.slug]).getBounds() : L.latLngBounds(ref.bounds);
    P.forEach((c, i) => {
      const d = c.gisd ? ref : A.por[c.etq];
      if (!d) { $("m" + i).outerHTML = `<div class="falta" style="height:${alto}px">no data for this run</div>`; mapas.push({}); return; }
      const mapa = L.map("m" + i, { zoomControl: i === 0, attributionControl: i === P.length - 1, zoomSnap: 0.25 });
      mapa.createPane("ls").style.zIndex = 250;
      const geo = M.geo[d.slug];
      const lim = geo ? L.geoJSON(geo, { style: { color: "#ffffff", weight: 1.6, fill: false, dashArray: "4 3" }, interactive: false }) : null;
      mapas.push({ mapa, c, d, lim, capa: null, fondo: null, i });
      mapa.fitBounds(fb, { padding: [4, 4] });
      mapa.on("move", () => { if (sinc) return; sinc = true; const z = mapa.getZoom(), ce = mapa.getCenter();
        mapas.forEach(o => o.mapa && o.mapa !== mapa && o.mapa.setView(ce, z, { animate: false })); sinc = false; });
    });
    pintar();
  }
  function pintar() {
    const A = M.aglos.find(a => a.ag === st.ag);
    $("g-anio").style.display = st.modo === "cons" ? "" : "none";
    $("g-per").style.display = st.modo === "tip" ? "" : "none";
    marcarSeg("modo", st.modo, "m"); marcarSeg("anio", st.anio, "v"); marcarSeg("per", st.per, "v"); marcarSeg("fondo", st.fondo, "f");
    $("ley").innerHTML = st.modo === "cons"
      ? `<span><i class="sw" style="background:#d7301f"></i>GISD30</span><span><i class="sw" style="background:#2166ac"></i>corrected</span><span>white dashed: final boundary</span>`
      : M.tipos.slice(0, 3).map(t => `<span><i class="sw" style="background:${t.c}"></i>${t.t}</span>`).join("") + `<span>white dashed: final boundary</span>`;
    const anioLs = st.modo === "cons" ? st.anio : +st.per.split("_")[1];
    mapas.forEach(o => {
      if (!o.mapa) return;
      const { mapa, c, d, i } = o;
      if (o.capa) mapa.removeLayer(o.capa); if (o.fondo) mapa.removeLayer(o.fondo); o.capa = o.fondo = null;
      if (st.fondo === "esri") o.fondo = L.tileLayer(ESRI, { maxZoom: 19, attribution: "Imagery: Esri, Maxar, Earthstar Geographics" }).addTo(mapa);
      else if (st.fondo === "landsat" && (d.landsat || []).includes(anioLs))
        o.fondo = L.imageOverlay(`${LANDSAT}${d.slug}/landsat_${anioLs}.jpg`, d.bounds, { pane: "ls", attribution: "Landsat · USGS" }).addTo(mapa);
      const dir = `../reportes/${d.corrida}/capas/${d.slug}/`;
      if (st.modo === "cons") {
        o.capa = L.imageOverlay(dir + (c.gisd ? `gisd_${st.anio}.png` : `corr_${st.anio}.png`), d.bounds, { opacity: st.op / 100, className: "pix" }).addTo(mapa);
        const v = c.gisd ? d.gisd[st.anio] : d.corr[st.anio];
        $("v" + i).textContent = km(v);
        $("n" + i).textContent = c.gisd ? `built-up in ${st.anio}` : `built-up in ${st.anio} · ${pc(v, d.gisd[st.anio])} of GISD30`;
      } else if (c.gisd) {
        $("v" + i).textContent = ""; $("n" + i).textContent = "GISD30 has no typology: shown as built-up at the end of the period";
        o.capa = L.imageOverlay(dir + `gisd_${anioLs}.png`, d.bounds, { opacity: st.op / 100, className: "pix" }).addTo(mapa);
      } else {
        o.capa = L.imageOverlay(dir + `tip_${st.per}.png`, d.bounds, { opacity: st.op / 100, className: "pix" }).addTo(mapa);
        const t = d.tip[st.per] || {}, tot = (t.inf || 0) + (t.ext || 0) + (t.sal || 0);
        $("v" + i).textContent = km(tot);
        $("n" + i).textContent = `new ${perTxt(st.per)}: infill ${pc(t.inf, tot)} · extension ${pc(t.ext, tot)} · leapfrog ${pc(t.sal, tot)}`;
      }
      if (o.lim && !mapa.hasLayer(o.lim)) o.lim.addTo(mapa);
    });
    const ls = mapas.find(o => o.d) ? (mapas.find(o => o.d).d.landsat || []) : [];
    $("nota").innerHTML = (st.fondo === "landsat" && !ls.includes(anioLs) ? `No Landsat image for ${anioLs} in this agglomeration. ` : "") +
      `Each run's layer is read from its own report folder; the GISD30 panel shows the input layer of run ${M.recomendada || "last"}. ` +
      `Landsat images are median composites of the year (USGS Collection 2, Planetary Computer); grey parts have no clear scene yet. ` +
      `Panels zoom and pan together. The link in the address bar keeps the current view.`;
    guardar();
  }

  // --- eventos ---
  $("ag").onchange = e => { st.ag = e.target.value; construir(); };
  $("modo").onclick = e => { if (e.target.dataset.m) { st.modo = e.target.dataset.m; pintar(); } };
  $("anio").onclick = e => { if (e.target.dataset.v) { st.anio = +e.target.dataset.v; pintar(); } };
  $("per").onclick = e => { if (e.target.dataset.v) { st.per = e.target.dataset.v; pintar(); } };
  $("fondo").onclick = e => { if (e.target.dataset.f) { st.fondo = e.target.dataset.f; pintar(); } };
  $("op").oninput = e => { st.op = +e.target.value; mapas.forEach(o => o.capa && o.capa.setOpacity(st.op / 100)); guardar(); };
  $("cols").onchange = () => { st.ver = [...$("cols").querySelectorAll("input:checked")].map(x => x.dataset.e); construir(); };
  let tr; window.addEventListener("resize", () => { clearTimeout(tr); tr = setTimeout(construir, 250); });
  construir();
})();
