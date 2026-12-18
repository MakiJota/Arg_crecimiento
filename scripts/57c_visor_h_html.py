# Paso 57c: visor de la corrida final H, generado desde final_rules_cut.html (nuevo, 2026-12-15).
# Copia docs/visor/final_rules_cut.html a docs/visor/final_rules_h.html con la misma pagina (barra de arriba,
# panel izquierdo de reglas, panel derecho de cifras y graficos, leyenda, grafico de flujos, densidad, edificios,
# Landsat, GISD30 original en rojo, MapBiomas) y cambia UNA cosa: no corre el motor de reglas. Lee lo que la
# corrida ya calculo, docs/visor/datos_h/<slug>/e_<anio>.png (paso 57: R = estado al empezar, G = estado final,
# B = clase del pixel). Las capas intermedias (despues de la regla 0, 1, 2) se arman con la causa final de cada
# pixel: un pixel cuya causa es de la regla j cambia en la etapa j; los demas quedan como al empezar.
# MapBiomas: datos_h/<slug>/mb_2020.png (paso 57b), solo 2020.
# Uso: python Rpipe/scripts/57c_visor_h_html.py   (correr despues de 57 y 57b; se vuelve a correr si cambia final_rules_cut.html)
from pathlib import Path

V = Path(__file__).resolve().parents[1] / "docs" / "visor"
s = (V / "final_rules_cut.html").read_text(encoding="utf-8")


def rep(a, b, n=1):
    global s
    k = s.count(a)
    if k != n:
        raise SystemExit(f"esperaba {n} vez/veces, hay {k}: {a[:90]!r}")
    s = s.replace(a, b)


rep("<title>Final rules cut</title>", "<title>Final rules · run H (precomputed)</title>")
rep('<h1>Final rules · built / not built<small>Each rule takes a built / not built layer and hands on another; the city, its edge and the tract densities are recomputed from built-up between rules · white dashed line: final boundary (v21)</small></h1>',
    '<h1>GISD30 corrected · final run H<small>Saved results of the final run, nothing is recomputed: rules, then census (step 53) and no demolitions (step 51) · white dashed line: final boundary (v21)</small></h1>')

# panel izquierdo: sin corridas guardadas ni "guardar ajustes"; nota de que son los ajustes de H, solo lectura
rep('<span class="rotulo">Rules on built / not built · applied in sequence</span>',
    '<span class="rotulo">Rules of run H · saved results, read only</span>\n'
    '      <p class="ayuda" id="h-nota" style="margin:0 0 10px"></p>')
rep("</style>", "#rb-pre, #rb-aj { display: none !important; }\n#reglas-izq .regla input:disabled, #reglas-izq .regla select:disabled { opacity: .8; }\n</style>")
rep('<button data-v="0">Start</button><button data-v="1">Rule 0</button><button data-v="2">Rule 1</button><button data-v="3">Rule 2</button><button data-v="4">Rule 3</button>',
    '<button data-v="0">Start</button><button data-v="1">Rule 0</button><button data-v="2">Rule 1</button><button data-v="3">Rule 2</button><button data-v="4" title="rule 3, then census (step 53) and no demolitions (step 51)">Final</button>')
rep('<button data-v="1">What the next rule sees</button>', '<button data-v="1" style="display:none">What the next rule sees</button>')
rep('<div class="seg" id="r-vb" style="grid-template-columns:repeat(3,1fr)">', '<div class="seg" id="r-vb" style="grid-template-columns:repeat(2,1fr)">')
rep('<div class="f-it"><span>Version</span>', '<div class="f-it" style="display:none"><span>Version</span>')

# clases de los pasos 53 y 51
rep('const KN = ["", "rb", "ru", "oo", "rr", "ro", "rf", "of", "ow", "oc", "on", "od", "re", "rx", "fa", "nc"];',
    'const KN = ["", "rb", "ru", "oo", "rr", "ro", "rf", "of", "ow", "oc", "on", "od", "re", "rx", "fa", "nc", "cd", "ma"];')
rep('const RC = {\n', 'const RC = {\n  cd: { c: "#b8860b", t: "added: dense census tract (step 53)" },\n'
    '  ma: { c: "#5e3c99", t: "kept: built the decade before, no demolitions (step 51)" },\n')
rep('rf: "open land filled (rule 2)", x: "other" };', 'rf: "open land filled (rule 2)", cd: "dense census tract (step 53)", ma: "no demolitions (step 51)", x: "other" };')
rep('ORD_A = ["nc", "fa", "of", "rf", "x"];', 'ORD_A = ["nc", "fa", "of", "rf", "cd", "ma", "x"];')
rep('nom = ["start", "rule 0", "rule 1", "rule 2", "rule 3"][s];', 'nom = ["start", "rule 0", "rule 1", "rule 2", "the final layer"][s];')
rep('nom = ["the start", "rule 0", "rule 1", "rule 2", "rule 3"][e];', 'nom = ["the start", "rule 0", "rule 1", "rule 2", "the final steps"][e];')
rep('const et = ["start", "rule 0", "rule 1", "rule 2", "rule 3"];', 'const et = ["start", "rule 0", "rule 1", "rule 2", "final (rule 3, census, no demolitions)"];')
rep('if (modo3() !== "no") it("rx", { piso: "removed: below the percentile floor", tope: "removed: over the dwelling cap", huella: "removed: over the footprint cap, no building" }[modo3()]);',
    'if (modo3() !== "no") it("rx", { piso: "removed: below the percentile floor", tope: "removed: over the dwelling cap", huella: "removed: over the footprint cap, no building" }[modo3()]);\n'
    '      h += sec("After the rules · steps 53 and 51");\n'
    '      it("cd", "added: dense census tract (step 53)");\n'
    '      it("ma", "kept: built the decade before, no demolitions (step 51)");')

# cifras: construido = de la ciudad o no (los pasos 53 y 51 agregan pixeles que no siempre son de la ciudad del motor)
rep("built0: T[0].cb, built1: T[4].cb,", "built0: T[0].cb + T[0].ob, built1: T[4].cb + T[4].ob,")
rep('const nomE = ["Start · GISD30", "After rule 0", "After rule 1", "After rule 2", "After rule 3"];',
    'const nomE = ["Start · GISD30", "After rule 0", "After rule 1", "After rule 2", "Final (rule 3 + steps 53, 51)"];')
rep('$("der-titulo").textContent = `${c.nombre} · ${a} (census ${CENSO[a]}) · rules`;',
    '$("der-titulo").textContent = `${c.nombre} · ${a} (census ${CENSO[a]}) · run H`;')
rep('h += cifra("Urbanized at the end", fmt1(C.built1) + " km²", `GISD30 city built-up ${fmt1(C.built0)} km²',
    'h += cifra("Built-up, final", fmt1(C.built1) + " km²", `GISD30 built-up ${fmt1(C.built0)} km²')
rep('  if (OV[st.slug] && C.acu) {\n',
    '  h += cifra("Census step (53)", "+" + fmt1(C.cdK) + " km²", "built the next decade and its census tract has at least 2,000 persons per km² (from 2020 with the 2022 census)");\n'
    '  h += cifra("No demolitions (51)", "+" + fmt1(C.maK) + " km²", "built in an earlier decade, so kept built in this one");\n'
    '  if (OV[st.slug] && C.acu) {\n')
rep('{ n: "airports (rule 0)", c: RC.fa.c, v: S.map(x => !x ? NaN : x.oAer), w: 2.4 } ] });',
    '{ n: "airports (rule 0)", c: RC.fa.c, v: S.map(x => !x ? NaN : x.oAer), w: 2.4 },\n'
    '    { n: "census (step 53)", c: RC.cd.c, v: S.map(x => !x ? NaN : x.cdK), w: 2.4 },\n'
    '    { n: "no demolitions (step 51)", c: RC.ma.c, v: S.map(x => !x ? NaN : x.maK), w: 2.4 } ] });')
rep('$("g1-sub").textContent = "km² of city built-up. Dashed grey: GISD30 as is; blue: with the rules. Click a year to show it.";',
    '$("g1-sub").textContent = "km² of built-up inside the boundary. Dashed grey: GISD30 as is; blue: run H. Click a year to show it.";')
rep('{ n: "with the rules", c: "#1f4e79"', '{ n: "run H", c: "#1f4e79"')
rep('''$("g4-sub").textContent += ` Rule 2 fills only in tracts at or right of the orange line${st.r.p2b <= 100 ? `; bigger patches from percentile ${st.r.p2b} (${fmt0(C.dHi)} p/km²)` : ""}${st.r.p2t <= 100 ? `; all open land inside from percentile ${st.r.p2t} (${fmt0(C.dTot)} p/km²)` : ""}.`;''',
    '''$("g4-sub").textContent += ` Rule 2 fills only in tracts at or right of the orange line${st.r.p2b <= 100 ? `; bigger patches from percentile ${st.r.p2b}` : ""}${st.r.p2t <= 100 ? `; all open land inside from percentile ${st.r.p2t}` : ""}.`;''')
rep('$("der-pie").textContent = "Click or drag the histograms to move the thresholds. Exploratory: none of these numbers are project figures.";',
    '$("der-pie").textContent = "Saved results of run H: the thresholds are fixed here. To try other settings use final_rules_cut.html.";')

rep("MapBiomas urban, ${CENSO[st.anio]}</label></li>`;", "${st.anio === 2020 ? \"MapBiomas urban, 2020\" : `MapBiomas ${CENSO[st.anio]}, Angel extent (Pedro)`}</label></li>`;")
rep('if (!st.ver) h += `<li style="display:block;color:#8a5a00;font-size:11.5px;line-height:1.35">Live rules: each year is corrected separately, so built-up can disappear between decades. The saved runs with the consistency step (G, H) are in Version (top bar).</li>`;',
    'h += `<li style="display:block;color:var(--ink3);font-size:11.5px;line-height:1.35">Run H: built-up never disappears between decades (step 51).</li>`;')
# panel izquierdo plegable, como el derecho
rep('<label class="f-chk"><input type="checkbox" id="ver-der" checked> Right panel</label>',
    '<label class="f-chk"><input type="checkbox" id="ver-izq" checked> Left panel</label><label class="f-chk"><input type="checkbox" id="ver-der" checked> Right panel</label>')
rep('panel("ver-der", "sin-der", "frc_der");', 'panel("ver-der", "sin-der", "frc_der"); panel("ver-izq", "sin-izq", "frh_izq");')
rep("</style>", "body.sin-izq #izq { display: none; }\nbody.sin-izq main { grid-template-columns: 1fr 540px; }\nbody.sin-izq.sin-der main { grid-template-columns: 1fr 0; }\n</style>")
# MapBiomas: texto (solo 2020)
a = s.index('? (!tienePMB() ? "No MapBiomas layer for this agglomeration and year."')
b = s.index('Do not use it to date growth.")', a) + len('Do not use it to date growth.")')
s = s[:a] + ('? (!tienePMB() ? "No MapBiomas layer for this agglomeration and year."\n'
             '      : st.anio === 2020 ? "MapBiomas Argentina collection 2, 2020, urban area (class 24), pixel by pixel on the same grid (step 57b). Red: MapBiomas urban, over the run H layer."\n'
             '      : `MapBiomas Argentina collection 2, ${CENSO[st.anio]}, from Pedro\'s platform layers (step 57d): the Angel extent over MapBiomas urban (urban + suburban + fringe + captured open space), not urban pixels, so it is wider than built-up. `\n'
             '        + "It covers only the old analysis perimeter box (red dotted line); outside it there is no data. Caution: MapBiomas 1991 and 2001 already look like the recent city in 28 of 31 agglomerations (Pedro). Do not use it to date growth.")') + s[b:]

# ajustes de H, ciudades de H, sin rg del enlace
rep("  if (h.rg) aplicarRg(h.rg);\n", "")
rep("""  TODAS = INDICE.ciudades.map(""", """  try { IH = await json(DATOS_H + "indice_h.json", { cache: "no-cache" }); }
  catch (e) { $("cargando").style.display = "block"; $("cargando").innerHTML = "Could not read <code>datos_h/indice_h.json</code> (step 57)."; return; }
  Object.assign(st.r, IH.ajustes);
  TODAS = INDICE.ciudades.map(""")
rep("INDICE.ciudades = TODAS.filter(c => !TODAS.some(o => base(o) === base(c) && ver(o) > ver(c)));",
    "INDICE.ciudades = TODAS.filter(c => IH.aglos[c.slug]);")
rep("  leerHash();\n  await cargarVersiones();\n", "  leerHash();\n  st.ver = \"\";\n  await cargarVersiones();\n  st.ver = \"\";\n")
rep("  armarReglas(); marcarPreset();\n", "  armarReglas(); marcarPreset(); bloquearReglas();\n"
    "  $(\"gisd-rojo\").onchange = e => { st.gisdRojo = e.target.checked; pintarGisd(); guardarHash(); };\n"
    "  $(\"wsf-amar\").onchange = e => { st.wsfOn = e.target.checked; pintarWsf(); };\n"
    "  $(\"hv2-on\").onchange = e => { st.hv2On = e.target.checked; pintarHv2(); };\n"
    "  $(\"hv4-on\").onchange = e => { st.hv4On = e.target.checked; pintarHv4(); };\n"
    "  $(\"ml-on\").onchange = e => { st.mlOn = e.target.checked; pintarMl(); };\n"
    "  $(\"h-on\").onchange = e => { st.hOff = !e.target.checked; map.getPane(\"clases\").style.display = st.hOff ? \"none\" : \"\"; };\n")
rep('<input type="checkbox" id="gisd-rojo"> GISD30 original (red)</label></div>',
    '<input type="checkbox" id="gisd-rojo"> GISD30 original (red)</label><input type="range" class="op-capa" data-capa="gisd" min="0" max="100" value="15" title="Transparency of this layer" style="width:70px;vertical-align:middle;margin-left:6px"></div>\n'
    '      <div class="f-it"><label title="WSF (DLR): WSF Evolution 30 m for 1990, 2000 and 2010 (step 57e); for 2020, WSF 2019 at 10 m, cells at least half built (step 57f)"><input type="checkbox" id="wsf-amar"> WSF Evolution (yellow)</label><input type="range" class="op-capa" data-capa="wsf" min="0" max="100" value="20" title="Transparency of this layer" style="width:70px;vertical-align:middle;margin-left:6px"></div>\n'
    '      <div class="f-it"><label id="hv2-lab" title="h_v2 (step 67c): in dry cities it is H; elsewhere H plus the GISD30 cells H removed for having no Overture building within 30 m or by the rule-3 trim. Cell by cell on H\'s final layer, not a rerun of the rules."><input type="checkbox" id="hv2-on"> h_v2 (violet; orange = added to H)</label><input type="range" class="op-capa" data-capa="hv2" min="0" max="100" value="25" title="Transparency of this layer" style="width:70px;vertical-align:middle;margin-left:6px"></div>\n'
    '      <div class="f-it"><label id="hv4-lab" title="h_v4 (step 67e): H minus the cells with no WSF Evolution cell within 165 m in that year, and the cells that are water (Overture water >= 25 %) or ESA wetland. Removed in a year means removed in every earlier year (no demolitions). Cell by cell on H\'s final layer."><input type="checkbox" id="hv4-on"> h_v4 (blue; black = removed from H)</label><input type="range" class="op-capa" data-capa="hv4" min="0" max="100" value="20" title="Transparency of this layer" style="width:70px;vertical-align:middle;margin-left:6px"></div>\n'
    '      <div class="f-it"><label id="ml-lab" title="Region model (step 67q --region): h_v3, but in uncertain cells (added, removed, or within 1 km of H) a logistic regression trained on the SPOT hand labels of the labelled cities in the same region (dry or humid) decides which of H\'s cells to REMOVE (it never adds); a cell removed in 2000 is removed in 1990 too; then cells with no WSF within 165 m, water or wetland are removed. 1990 and 2000, all agglomerations. In labelled cities the model has seen that city\'s own labels."><input type="checkbox" id="ml-on"> Region model (green; pink = H cells it removes)</label><input type="range" class="op-capa" data-capa="ml" min="0" max="100" value="20" title="Transparency of this layer" style="width:70px;vertical-align:middle;margin-left:6px"></div>\n'
    '      <div class="f-it"><label title="Show or hide the H result itself (the coloured classes), to look at the other layers alone"><input type="checkbox" id="h-on" checked> H (result) · its transparency is the Result transparency slider</label></div>')
rep("  if (st.m === \"reg\") ponerReglasIzq();\n", "  if (st.m === \"reg\") { ponerReglasIzq(); bloquearReglas(); }\n")

H = r'''
// ================= corrida H precalculada (57c_visor_h_html.py): estas funciones reemplazan a las del motor =================
const DATOS_H = "datos_h/";
map.createPane("wsf").style.zIndex = 415; map.getPane("wsf").style.pointerEvents = "none";
map.createPane("hv2").style.zIndex = 414; map.getPane("hv2").style.pointerEvents = "none";
map.createPane("hv4").style.zIndex = 4135; map.getPane("hv4").style.pointerEvents = "none";
map.createPane("hml").style.zIndex = 413; map.getPane("hml").style.pointerEvents = "none";
let IH = null;
const PRE = {};
// etapa (0-4) en la que cambia cada clase: regla 0 (y nucleo), 1, 2, y 3 + pasos 53 y 51
const STG = { nc: 1, ow: 1, oc: 1, on: 1, od: 1, of: 1, fa: 1, re: 2, rr: 2, rf: 3, ro: 3, rx: 4, cd: 4, ma: 4 };
const STGI = KN.map(k => STG[k] || 0);
async function preH(slug, anio) {
  const k = slug + anio;
  if (!PRE[k]) {
    const blob = await (await fetch(`${DATOS_H}${slug}/e_${anio}.png`)).blob();
    const bmp = await createImageBitmap(blob, { colorSpaceConversion: "none", premultiplyAlpha: "none" });
    const cv = document.createElement("canvas"); cv.width = bmp.width; cv.height = bmp.height;
    const cx = cv.getContext("2d", { willReadFrequently: true }); cx.drawImage(bmp, 0, 0);
    const d = cx.getImageData(0, 0, bmp.width, bmp.height).data, n = bmp.width * bmp.height;
    const E0 = new Uint8Array(n), E4 = new Uint8Array(n), cls = new Uint8Array(n);
    for (let i = 0, j = 0; i < n; i++, j += 4) { E0[i] = d[j]; E4[i] = d[j + 1]; cls[i] = d[j + 2]; }
    PRE[k] = { w: bmp.width, h: bmp.height, E0, E4, cls };
  }
  return PRE[k];
}
async function rdatos(slug, anio) {
  const k = slug + anio;
  if (!RDAT[k]) { await Promise.all([clase(slug, anio), preH(slug, anio)]); RDAT[k] = true; }
  return RDAT[k];
}
function rcalc(slug, anio) {
  const key = `${slug}|${anio}|${JSON.stringify(st.r)}`, guarda = anio === st.anio;
  const hit = RCALC[key];
  if (hit && (!guarda || hit.ET)) return hit;
  const P = PRE[slug + anio];
  if (!P || !CLASE[slug + anio] || !RADIOS[slug] || !RADIOS[slug][anio]) return null;
  const X = baseDe(slug, anio), n = P.E0.length;
  if (n !== X.n) throw new Error(`${slug} ${anio}: the run grid (${n}) is not the viewer grid (${X.n})`);
  const ET = [{ E: P.E0, ch: null, acuerdo: null }];
  for (let s = 1; s <= 4; s++) {
    const E = s === 4 ? P.E4 : new Uint8Array(n), ch = new Uint8Array(n);
    for (let i = 0; i < n; i++) {
      const q = P.cls[i], g = STGI[q];
      if (g === s) ch[i] = q;
      if (s < 4) E[i] = g && g <= s ? P.E4[i] : P.E0[i];
    }
    ET.push({ E, ch });
  }
  const S = resumenE(X, ET, guarda);
  let cd = 0, ma = 0;
  for (let i = 0; i < n; i++) { if (!X.PM[i]) continue; const q = P.cls[i]; if (q === K.cd) cd++; else if (q === K.ma) ma++; }
  S.cdK = cd * X.f; S.maK = ma * X.f;
  if (guarda) { if (SACT && SACT !== S) { SACT.ET = null; SACT.cls = null; SACT.et = null; } SACT = S; }
  return RCALC[key] = S;
}
function fijarRegla() { }
function bloquearReglas() {
  document.querySelectorAll("#reglas-izq .regla input, #reglas-izq .regla select").forEach(x => x.disabled = true);
  document.querySelectorAll("#reglas-izq .regla button").forEach(x => { if (!x.closest("#r-etapa") && !x.closest("#r-vb")) x.disabled = true; });
  const nt = $("h-nota");
  if (nt && IH) nt.innerHTML = `Run <code>${IH.corrida}</code>. The rule settings below are the ones the run used and cannot be changed here. `
    + `After rule 3 the run adds two steps: census (step 53) and no demolitions (step 51); "Final" shows the layer after both. `
    + `The layers after rule 0, 1 and 2 are rebuilt from each pixel's final cause, so a pixel changed twice shows only its last change.`;
}
async function pedroMB(slug, anio) {
  const k = slug + anio;
  if (!PMBC[k]) {
    const viejo = anio !== 2020;   // 1990-2010: capa de Pedro (paso 57d), 2020: pixeles de MapBiomas (paso 57b)
    const blob = await (await fetch(`${DATOS_H}${slug}/${viejo ? "mbp_" + anio : "mb_2020"}.png`)).blob();
    const bmp = await createImageBitmap(blob, { colorSpaceConversion: "none", premultiplyAlpha: "none" });
    const w = bmp.width, h = bmp.height, cv = document.createElement("canvas"); cv.width = w; cv.height = h;
    const cx = cv.getContext("2d", { willReadFrequently: true }); cx.drawImage(bmp, 0, 0);
    const d = cx.getImageData(0, 0, w, h).data, n = w * h, u = new Uint8Array(n), v = new Uint8Array(n);
    if (viejo) { for (let i = 0, j = 0; i < n; i++, j += 4) v[i] = d[j]; PMBC[k] = { w, h, v }; return PMBC[k]; }
    for (let i = 0, j = 0; i < n; i++, j += 4) u[i] = d[j] === 1 ? 1 : 0;
    // relleno = urbano (codigo 1); borde (bits 2-3 = 2) = urbano que toca un pixel no urbano
    for (let i = 0; i < n; i++) {
      if (!u[i]) continue;
      const x = i % w, y = (i - x) / w;
      const borde = x === 0 || y === 0 || x === w - 1 || y === h - 1 || !u[i - 1] || !u[i + 1] || !u[i - w] || !u[i + w];
      v[i] = 1 | (borde ? 2 << 2 : 0);
    }
    PMBC[k] = { w, h, v };
  }
  return PMBC[k];
}
let cajaMBP = null;
function pintarMBcaja() {
  // 1990-2010: la capa de Pedro cubre solo la caja del perimetro de analisis viejo; se dibuja su borde
  const a = IH && IH.aglos[st.slug], ver = st.mbOn && st.anio !== 2020 && a && a.mbp_lim && tienePMB();
  if (cajaMBP) { map.removeLayer(cajaMBP); cajaMBP = null; }
  if (ver) cajaMBP = L.rectangle(a.mbp_lim, { pane: "mapbiomas", interactive: false, color: MB_COL, weight: 1.5, dashArray: "2 5", fill: false }).addTo(map);
}
const WSF_IMG = {};
let capaW = null, capaWclave = null;
async function pintarWsf() {
  // WSF Evolution (paso 57e): R = bits 1 1990, 2 2000, 4 2010, 8 2015; WSF 2019 (paso 57f): bit 16.
  // El anio 2020 muestra WSF 2019 si esta, si no 2015
  const a = IH && IH.aglos[st.slug], c = ciudad();
  const x = $("wsf-amar"); if (x) { x.checked = !!st.wsfOn; x.disabled = !(a && a.wsf && a.wsf.length); }
  const bit = { 1990: 1, 2000: 2, 2010: 4, 2020: (a && a.wsf && a.wsf.includes(2019)) ? 16 : 8 }[st.anio];
  const clave = st.wsfOn && a && a.wsf && a.wsf.length && bit ? st.slug + st.anio : null;
  if (clave === capaWclave) return;
  if (capaW) { map.removeLayer(capaW); capaW = null; }
  capaWclave = clave; if (!clave) return;
  const slug = st.slug;
  if (!WSF_IMG[slug]) {
    WSF_IMG[slug] = await new Promise((ok, mal) => { const im = new Image(); im.onload = () => {
      const k = document.createElement("canvas"); k.width = im.width; k.height = im.height;
      const g = k.getContext("2d"); g.drawImage(im, 0, 0); ok(g.getImageData(0, 0, im.width, im.height)); };
      im.onerror = mal; im.src = `${DATOS_H}${slug}/wsf.png`; });
  }
  if (capaWclave !== clave) return;
  const D = WSF_IMG[slug], lz = document.createElement("canvas"); lz.width = D.width; lz.height = D.height; lz.className = "pixelado";
  const cx = lz.getContext("2d"), img = cx.createImageData(D.width, D.height), d = img.data, v = D.data;
  for (let j = 0; j < v.length; j += 4) if (v[j] & bit) { d[j] = 255; d[j + 1] = 214; d[j + 2] = 0; d[j + 3] = 255; }
  cx.putImageData(img, 0, 0);
  capaW = L.svgOverlay(lz, c.limites, { pane: "wsf", interactive: false, opacity: OPC.wsf }).addTo(map);
}
const HV2_IMG = {};
let capaV2 = null, capaV2clave = null;
async function pintarHv2() {
  // h_v2 (paso 67c): R = construido, G = agregado sobre H; bits 1 1990, 2 2000, 4 2010, 8 2020
  const a = IH && IH.aglos[st.slug], c = ciudad(), x = $("hv2-on"), lab = $("hv2-lab");
  if (x) { x.checked = !!st.hv2On; x.disabled = !(a && a.hv2); }
  if (lab && a && a.hv2) {
    const k = a.hv2.km2[st.anio], t = lab.childNodes[lab.childNodes.length - 1];
    t.textContent = a.hv2.seca ? " h_v2 (dry city: same as H)" : ` h_v2 (violet; orange = added to H: +${(k[1] - k[0]).toFixed(1)} km²)`;
  }
  const bit = { 1990: 1, 2000: 2, 2010: 4, 2020: 8 }[st.anio];
  const clave = st.hv2On && a && a.hv2 ? st.slug + st.anio : null;
  if (clave === capaV2clave) return;
  if (capaV2) { map.removeLayer(capaV2); capaV2 = null; }
  capaV2clave = clave; if (!clave) return;
  const slug = st.slug;
  if (!HV2_IMG[slug]) {
    HV2_IMG[slug] = await new Promise((ok, mal) => { const im = new Image(); im.onload = () => {
      const k = document.createElement("canvas"); k.width = im.width; k.height = im.height;
      const g = k.getContext("2d"); g.drawImage(im, 0, 0); ok(g.getImageData(0, 0, im.width, im.height)); };
      im.onerror = mal; im.src = `${DATOS_H}${slug}/hv2.png`; });
  }
  if (capaV2clave !== clave) return;
  const D = HV2_IMG[slug], lz = document.createElement("canvas"); lz.width = D.width; lz.height = D.height; lz.className = "pixelado";
  const cx = lz.getContext("2d"), img = cx.createImageData(D.width, D.height), d = img.data, v = D.data;
  for (let j = 0; j < v.length; j += 4) {
    if (v[j + 1] & bit) { d[j] = 245; d[j + 1] = 130; d[j + 2] = 0; d[j + 3] = 255; }
    else if (v[j] & bit) { d[j] = 128; d[j + 1] = 60; d[j + 2] = 200; d[j + 3] = 255; }
  }
  cx.putImageData(img, 0, 0);
  capaV2 = L.svgOverlay(lz, c.limites, { pane: "hv2", interactive: false, opacity: OPC.hv2 }).addTo(map);
}
const HV4_IMG = {};
let capaV4 = null, capaV4clave = null;
async function pintarHv4() {
  // h_v4 (paso 67e): R = construido, G = celdas de H que saca; bits 1 1990, 2 2000, 4 2010, 8 2020
  const a = IH && IH.aglos[st.slug], c = ciudad(), x = $("hv4-on"), lab = $("hv4-lab");
  if (x) { x.checked = !!st.hv4On; x.disabled = !(a && a.hv4); }
  if (lab && a && a.hv4) {
    const k = a.hv4.km2[st.anio], t = lab.childNodes[lab.childNodes.length - 1];
    t.textContent = ` h_v4 (blue; black = removed from H: −${(k[0] - k[1]).toFixed(1)} km²)`;
  }
  const bit = { 1990: 1, 2000: 2, 2010: 4, 2020: 8 }[st.anio];
  const clave = st.hv4On && a && a.hv4 ? st.slug + st.anio : null;
  if (clave === capaV4clave) return;
  if (capaV4) { map.removeLayer(capaV4); capaV4 = null; }
  capaV4clave = clave; if (!clave) return;
  const slug = st.slug;
  if (!HV4_IMG[slug]) {
    HV4_IMG[slug] = await new Promise((ok, mal) => { const im = new Image(); im.onload = () => {
      const k = document.createElement("canvas"); k.width = im.width; k.height = im.height;
      const g = k.getContext("2d"); g.drawImage(im, 0, 0); ok(g.getImageData(0, 0, im.width, im.height)); };
      im.onerror = mal; im.src = `${DATOS_H}${slug}/hv4.png`; });
  }
  if (capaV4clave !== clave) return;
  const D = HV4_IMG[slug], lz = document.createElement("canvas"); lz.width = D.width; lz.height = D.height; lz.className = "pixelado";
  const cx = lz.getContext("2d"), img = cx.createImageData(D.width, D.height), d = img.data, v = D.data;
  for (let j = 0; j < v.length; j += 4) {
    if (v[j + 1] & bit) { d[j] = 15; d[j + 1] = 15; d[j + 2] = 15; d[j + 3] = 255; }
    else if (v[j] & bit) { d[j] = 40; d[j + 1] = 100; d[j + 2] = 210; d[j + 3] = 255; }
  }
  cx.putImageData(img, 0, 0);
  capaV4 = L.svgOverlay(lz, c.limites, { pane: "hv4", interactive: false, opacity: OPC.hv4 }).addTo(map);
}
const ML_IMG = {};
// transparencia de cada capa (barras .op-capa junto a cada casilla)
const OPC = { gisd: 0.85, wsf: 0.8, hv2: 0.75, hv4: 0.8, ml: 0.8 };
function capaDe(k) { return { gisd: capaGH, wsf: capaW, hv2: capaV2, hv4: capaV4, ml: capaM }[k]; }
document.querySelectorAll(".op-capa").forEach(r => { r.oninput = e => {
  const k = e.target.dataset.capa; OPC[k] = 1 - e.target.value / 100; const l = capaDe(k); if (l) l.setOpacity(OPC[k]); }; });
let capaM = null, capaMclave = null;
async function pintarMl() {
  // modelo (paso 67d): R = construido, G = agrega sobre H, B = quita de H; bits 1 1990, 2 2000, 4 2010, 8 2020
  const a = IH && IH.aglos[st.slug], c = ciudad(), x = $("ml-on"), lab = $("ml-lab");
  const hay = !!(a && a.ml && a.ml.km2[st.anio]);
  if (x) { x.checked = !!st.mlOn; x.disabled = !hay; }
  if (lab) {
    const t = lab.childNodes[lab.childNodes.length - 1];
    if (hay) { const k = a.ml.km2[st.anio]; t.textContent = ` Region model (green ${k[1].toFixed(1)} km²; pink = H cells it removes −${k[3].toFixed(1)})`; }
    else t.textContent = a && a.ml ? ` Region model (only for ${a.ml.anios.join(", ")})` : " Region model (not built for this city yet)";
  }
  const bit = { 1990: 1, 2000: 2, 2010: 4, 2020: 8 }[st.anio];
  const clave = st.mlOn && hay ? st.slug + st.anio : null;
  if (clave === capaMclave) return;
  if (capaM) { map.removeLayer(capaM); capaM = null; }
  capaMclave = clave; if (!clave) return;
  const slug = st.slug;
  if (!ML_IMG[slug]) {
    ML_IMG[slug] = await new Promise((ok, mal) => { const im = new Image(); im.onload = () => {
      const k = document.createElement("canvas"); k.width = im.width; k.height = im.height;
      const g = k.getContext("2d"); g.drawImage(im, 0, 0); ok(g.getImageData(0, 0, im.width, im.height)); };
      im.onerror = mal; im.src = `${DATOS_H}${slug}/hml.png?v=${IH.ml_v || 0}`; });
  }
  if (capaMclave !== clave) return;
  const D = ML_IMG[slug], lz = document.createElement("canvas"); lz.width = D.width; lz.height = D.height; lz.className = "pixelado";
  const cx = lz.getContext("2d"), img = cx.createImageData(D.width, D.height), d = img.data, v = D.data;
  for (let j = 0; j < v.length; j += 4) {
    if (v[j + 1] & bit) { d[j] = 170; d[j + 1] = 230; d[j + 2] = 40; d[j + 3] = 255; }
    else if (v[j] & bit) { d[j] = 20; d[j + 1] = 130; d[j + 2] = 60; d[j + 3] = 255; }
    else if (v[j + 2] & bit) { d[j] = 240; d[j + 1] = 90; d[j + 2] = 170; d[j + 3] = 255; }
  }
  cx.putImageData(img, 0, 0);
  capaM = L.svgOverlay(lz, c.limites, { pane: "hml", interactive: false, opacity: OPC.ml }).addTo(map);
}
let lienzoG = null, capaGH = null, capaGHclave = null;
function pintarGisd() {
  pintarWsf(); pintarHv2(); pintarHv4(); pintarMl();
  // GISD30 tal como viene (estado al empezar de la corrida), en rojo, con su casilla
  const c = ciudad(), P = st.gisdRojo ? PRE[st.slug + st.anio] : null, clave = P ? st.slug + st.anio : null;
  const x = $("gisd-rojo"); if (x) { x.checked = !!st.gisdRojo; x.disabled = false; }
  if (clave === capaGHclave) return;
  if (capaGH) { map.removeLayer(capaGH); capaGH = null; }
  capaGHclave = clave; if (!clave) return;
  lienzoG = document.createElement("canvas"); lienzoG.width = P.w; lienzoG.height = P.h; lienzoG.className = "pixelado";
  const cx = lienzoG.getContext("2d"), img = cx.createImageData(P.w, P.h), d = img.data;
  for (let i = 0, j = 0; i < P.E0.length; i++, j += 4) if (P.E0[i] & EB) { d[j] = 215; d[j + 1] = 25; d[j + 2] = 28; d[j + 3] = 255; }
  cx.putImageData(img, 0, 0);
  capaGH = L.svgOverlay(lienzoG, c.limites, { pane: "gisdRojo", interactive: false, opacity: OPC.gisd }).addTo(map);
}
'''
rep("\niniciar();\n</script>", H + "\niniciar();\n</script>")
rep("const tienePMB = () => { const c = ciudad(); return !!(c && c.pedro_mb && c.pedro_mb.includes(st.anio)); };",
    "const tienePMB = () => { const a = IH && IH.aglos[st.slug]; return !!(a && (st.anio === 2020 ? a.mb : (a.mbp || []).includes(st.anio))); };")
rep("  pintarMB();\n  if (st.edOn) await ovDatos(st.slug);", "  pintarMB(); pintarMBcaja();\n  if (st.edOn) await ovDatos(st.slug);")
rep("const tieneReglas = () => { const c = ciudad(); return !!(c && c.etiquetas); };",
    "const tieneReglas = () => !!(IH && st.slug && IH.aglos[st.slug]);")

(V / "final_rules_h.html").write_text(s, encoding="utf-8")
print("final_rules_h.html:", len(s), "caracteres")
