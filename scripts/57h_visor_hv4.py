# 57h · visor final del GISD30 corregido: docs/visor/final_h_v7.html (h_v7, por defecto) y final_h_v4.html (--version v4)
#
# Copia final_rules_h.html (paso 57c) con la barra de arriba (anio, aglomerado, fondos, MapBiomas, edificios), el grafico de
# flujos y la leyenda, y cambia (usuario, 2026-12-18 y 2026-12-21):
#   - los datos: lee e7_<anio>.png (paso 67k) o e4_<anio>.png (paso 67j) en vez de e_<anio>.png, asi el mapa y el grafico de
#     flujos describen h_v7 / h_v4; las celdas sacadas de H son clases nuevas (xw, xa, xc, xr, xg, xm, xh, xo) con color y causa;
#   - el panel izquierdo, en castellano: el metodo paso a paso de GISD30 a h_v4 y h_v7, lo que saca cada version en el
#     aglomerado y anio elegidos (indice_h.json, hv4.km2 y hv7.km2), y el puntaje en las etiquetas SPOT, del total y de la
#     ciudad y anio (leido de final_rules/HV7.md, paso 67k; ninguna cifra escrita a mano);
#   - la leyenda es el unico lugar para prender capas, cada una con color, casilla y transparencia: h_v7 (o h_v4), GISD30
#     original, WSF, lo que saca h_v4 de H, y en h_v7 lo que saca h_v7 ademas de h_v4. La barra de arriba ya no las repite;
#   - el panel derecho son notas por aglomerado para Pedro y Sol (planilla de Google por un Apps Script,
#     scripts/lib/notas_apps_script.gs; URL en notas_config.json, junto al html). Cada nota puede llevar un punto marcado
#     en el mapa; las notas del aglomerado se ven como puntos. Cada nota es un caso: se puede responder y marcar resuelto
#     (o reabrir); arriba, el contador de casos abiertos de todos los aglomerados y "Siguiente abierto". Cada nota guarda el
#     aglomerado y el anio que se estaba mirando. Sin URL, o si falla el envio, queda en el navegador y se reenvia sola;
#   - una barra de transparencia para el Landsat; se ocultan las pestanias Methods y Results (pruebas viejas de densidad).
# Uso: python scripts/57h_visor_hv4.py [--version v4]   (despues de 57c, 67j y 67k; se vuelve a correr si cambia final_rules_h.html)
import json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
V7 = not ("--version" in sys.argv and sys.argv[sys.argv.index("--version") + 1] == "v4")
VN = "h_v7" if V7 else "h_v4"
SRC = os.path.join(RAIZ, "docs", "visor", "final_rules_h.html")
DST = os.path.join(RAIZ, "docs", "visor", "final_h_v7.html" if V7 else "final_h_v4.html")
s = open(SRC, encoding="utf-8").read()


def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit(f"esperaba {n} vez/veces: {a[:70]!r} (hay {s.count(a)})")
    s = s.replace(a, b)


# ---- puntaje en las etiquetas, de HV7.md (paso 67k) ----
md = open(os.path.join(RAIZ, "final_rules", "HV7.md"), encoding="utf-8").read().splitlines()
cab = next(l for l in md if l.startswith("| City"))
col = [c.strip() for c in cab.strip("|").split("|")]
P = dict(zip(col, [c.strip().strip("*") for c in next(l for l in md if l.startswith("| **All**")).strip("|").split("|")]))
POR_CASO = {}
for l in md:
    m = re.match(r"^\| (\S+) ((?:19|20)\d\d) \|", l)
    if m:
        v = dict(zip(col, [c.strip() for c in l.strip("|").split("|")])); POR_CASO[f"{m.group(1)}/{m.group(2)}"] = v
CIUDADES = len({k.split("/")[0] for k in POR_CASO})
miles = lambda x: f"{int(x):,}".replace(",", ".")
coma = lambda x: x.replace(".", ",")
PUNTOS = miles(P["Points"])

# ---- datos y clases ----
rep("<title>Final rules · run H (precomputed)</title>", f"<title>GISD30 corregido · {VN}</title>")
rep("const blob = await (await fetch(`${DATOS_H}${slug}/e_${anio}.png`)).blob();",
    "const blob = await (await fetch(`${DATOS_H}${slug}/" + ("e7_" if V7 else "e4_") + "${anio}.png`)).blob();")
rep('"nc", "cd", "ma"];', '"nc", "cd", "ma", "xw", "xa", "xc", "xr", "xg", "xm", "xh", "xo"];')
rep("const RC = {\n", """const RC = {
  xw: { c: "#111111", t: "removed: no WSF Evolution cell within 165 m" },
  xa: { c: "#2b8cbe", t: "removed: water or wetland" },
  xc: { c: "#e7298a", t: "removed: census fill with no Overture building or street" },
  xr: { c: "#a6761d", t: "removed: Angel's rural built-up (< 25 % built within 1 km²)" },
  xg: { c: "#66a61e", t: "removed: park or green, no building or street, ≥ 1 ha" },
  xm: { c: "#7570b3", t: "removed: carried back from a later year (no demolitions)" },
  xh: { c: "#999999", t: "removed: census fill in large patches" },
  xo: { c: "#ff7f00", t: "removed (h_v7): GISD30 open land ≥ 10 ha with no WSF within ~45 m" },
""")
rep("cd: 4, ma: 4 };", "cd: 4, ma: 4, xw: 4, xa: 4, xc: 4, xr: 4, xg: 4, xm: 4, xh: 4, xo: 4 };")
rep("const CAUSA = { ", 'const CAUSA = { xw: "no WSF nearby", xa: "water or wetland", xc: "empty census fill", '
    'xr: "rural built-up (Angel)", xg: "open green land", xm: "carried back", xh: "large census fill", xo: "big open land, no WSF (h_v7)", ')
rep('const ORD_R = ["ow", "oc", "on", "re", "rx", "x"]', 'const ORD_R = ["ow", "oc", "on", "re", "rx", "xw", "xa", "xc", "xr", "xg", "xo", "xm", "xh", "x"]')
rep("""        <option value="carto">Light map</option>
      </select></div>""", """        <option value="carto">Light map</option>
      </select></div>
      <div class="f-it f-mas"><span>Landsat transparency</span><input type="range" id="op-landsat" min="0" max="100" value="0" title="Transparency of the Landsat background"></div>""")
for a_, b_ in [("· Run H", f"· {VN}"), ("Run H: built-up never disappears", "Built-up never disappears")]:
    if a_ in s: s = s.replace(a_, b_)
# cabecera
s = re.sub(r"<h1>GISD30 corrected · final run H<small>.*?</small>",
           f"<h1>GISD30 corregido · {VN}<small>Resultados guardados, no se recalcula nada · línea blanca punteada: límite final (v21)</small>", s, count=1, flags=re.S)

CSS = """
#izq > :not(#v4-panel) { display: none !important; }
.f-it:has(#hv2-lab), .f-it:has(#hv4-lab), .f-it:has(#ml-lab), .f-it:has(#gisd-rojo), .f-it:has(#wsf-amar), .f-it:has(#h-on) { display: none !important; }
nav button[data-vista="metodos"], nav button[data-vista="resultados"] { display: none !important; }
#v4-panel h3 { font-size: 13px; margin: 12px 0 6px; color: var(--head); }
#v4-panel h3:first-child { margin-top: 0; }
#izq-ocultar { float: right; font: inherit; font-size: 11.5px; padding: 2px 8px; border: 1px solid #cfcdc6; border-radius: 5px; background: #fff; cursor: pointer; color: var(--ink3); }
#izq-ocultar:hover { color: var(--ink); border-color: #999; }
#izq-mostrar { display: none; position: absolute; left: 0; top: 50%; transform: translateY(-50%); z-index: 6000; writing-mode: vertical-rl;
  font: inherit; font-size: 12px; padding: 10px 4px; border: 1px solid #cfcdc6; border-left: 0; border-radius: 0 6px 6px 0; background: #fff; cursor: pointer; box-shadow: 0 1px 4px rgba(0,0,0,.15); }
body.sin-izq #izq-mostrar { display: block; }
#v4-panel ol { padding-left: 18px; margin: 0 0 6px; font-size: 12.5px; line-height: 1.42; color: var(--ink); }
#v4-panel li { margin-bottom: 6px; }
#v4-panel .fase { font-size: 11px; text-transform: uppercase; letter-spacing: .04em; color: var(--ink3); margin: 10px 0 4px; }
#v4-panel table { width: 100%; border-collapse: collapse; font-size: 12px; margin: 4px 0 6px; }
#v4-panel th { font-weight: 600; text-align: right; color: var(--ink3); padding: 2px 4px; }
#v4-panel th:first-child { text-align: left; }
#v4-panel td { padding: 3px 4px; border-top: 1px solid #e4e2dc; text-align: right; white-space: nowrap; }
#v4-panel td:first-child { text-align: left; white-space: normal; }
#v4-panel tr.tot td { font-weight: 600; }
#v4-panel i { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 5px; vertical-align: -1px; }
"""
rep("</style>", CSS + "</style>")

# ---- panel izquierdo: metodo paso a paso, en castellano ----
PASO_V7 = ("""        <li><b>h_v7 · terreno abierto grande.</b> Donde GISD30 tiene terreno abierto de 10 ha o más, lo que las reglas
          convirtieron en construido vuelve a abierto si WSF no tiene nada a menos de unos 45 m. Lo que GISD30 ya veía construido
          no se toca. Corrige sobre todo el borde que las reglas metieron dentro de campos y baldíos grandes.</li>
""" if V7 else "")
PANEL = f"""  <aside id="izq">
    <div id="v4-panel">
      <button type="button" id="izq-ocultar" title="Ocultar el panel de reglas">« Ocultar reglas</button>
      <h3>Del GISD30 al mapa final · {VN}</h3>
      <div class="fase">Insumo</div>
      <ol>
        <li><b>GISD30</b> (Zhang et al. 2022): superficie impermeable a 30 m derivada de Landsat, 1985–2020. Se corta en 1990,
          2000, 2010 y 2020, acumulado: lo construido en un año sigue en los siguientes. Es la capa roja «GISD30 original».</li>
        <li><b>Límite.</b> Cada aglomerado se recorta a su límite final v21 (línea blanca punteada).</li>
      </ol>
      <div class="fase">Reglas · corrida H</div>
      <ol start="3">
        <li><b>Núcleo censal.</b> Los 5 radios censales más densos y los que los tocan son construidos desde el inicio.</li>
        <li><b>Regla 0 · Overture</b> (el mapa de hoy). Saca lo construido sobre agua; fuera del tejido denso, también sobre
          cultivos o sin ningún edificio a menos de 30 m. Lo que no tiene edificio hoy tampoco lo tenía en 1990.</li>
        <li><b>Regla 1 · borde.</b> El terreno abierto pegado al borde de la ciudad queda como franja y no se rellena.</li>
        <li><b>Regla 2 · huecos interiores.</b> Los huecos chicos o angostos entre construidos (calles arboladas, patios) pasan a
          construidos; parques, baldíos grandes y agua quedan abiertos.</li>
        <li><b>Regla 3 · recorte.</b> En radios poco densos, lo construido no puede superar lo que dan sus viviendas; se conservan
          los píxeles con edificio hoy (fábricas, galpones).</li>
        <li><b>Censo.</b> En 1990, 2000 y 2010, un píxel construido en la década siguiente se adelanta si su radio tenía
          ≥ 2.000 hab/km² en ese censo.</li>
        <li><b>Sin demoliciones.</b> Lo construido en un año sigue construido en todos los siguientes. El resultado es <b>H</b>.</li>
      </ol>
      <div class="fase">Quitas sobre H</div>
      <ol start="10">
        <li><b>h_v4 · cinco quitas.</b> Sale de H lo que no tiene WSF a menos de 165 m (WSF Evolution del año; en 2020, WSF
          2015 o 2019); agua o humedal; relleno censal sin edificios ni calles de Overture a 90 m; construido rural de Angel (menos
          del 25 % construido en 1 km²); parques o verde de 1 ha o más sin edificios ni calles.</li>
{PASO_V7}        <li><b>Resguardo 2020.</b> En 2020 las quitas por WSF no sacan un píxel con edificio de Overture (en el píxel o a
          10 m o menos) cuando al menos la mitad de su ventana de 9 × 9 píxeles también tiene edificios: es tejido urbano que WSF
          no llega a ver.</li>
        <li><b>Hacia atrás.</b> Lo que sale en un año sale también en todos los anteriores, para no crear demoliciones.</li>
      </ol>
      <h3 id="v4-tit">Qué saca cada versión</h3>
      <table id="v4-tabla"></table>
      <h3>Control con SPOT 1990–2000</h3>
      <p class="ayuda">{PUNTOS} puntos etiquetados a mano sobre imágenes SPOT (10 m) en {CIUDADES} aglomerados. Porcentaje de puntos
      donde la capa coincide con la etiqueta (construido y no construido):
      GISD30 {coma(P['GISD30'])} · H {coma(P['H'])} · {'h_v4 ' + coma(P['h_v4']) + ' · <b>h_v7 ' + coma(P['h_v7']) + '</b>' if V7 else '<b>h_v4 ' + coma(P['h_v4']) + '</b>'}.</p>
      <p class="ayuda" id="v4-caso"></p>
    </div>
"""
rep('  <aside id="izq">\n', PANEL)

# ---- notas (panel derecho) ----
CSS_N = """
#der > :not(#notas) { display: none !important; }
#notas h3 { margin: 0 0 6px; }
#notas label { display: block; font-size: 12px; color: var(--ink3); margin: 6px 0 2px; }
#notas input[type=text], #notas textarea { width: 100%; box-sizing: border-box; font: inherit; font-size: 13px; padding: 5px 6px; border: 1px solid #ccc9c0; border-radius: 4px; background: #fff; }
#notas textarea { min-height: 110px; resize: vertical; }
#notas button { margin: 6px 6px 0 0; font: inherit; font-size: 13px; padding: 5px 12px; border-radius: 4px; border: 1px solid #1f4e79; background: #1f4e79; color: #fff; cursor: pointer; }
#notas button.sec { background: #fff; color: #1f4e79; }
#notas button.on { background: #fff4e0; color: #a65f00; border-color: #e08a00; }
#notas button:disabled { opacity: .5; cursor: default; }
#notas .estado { font-size: 12px; margin: 6px 0; min-height: 16px; }
#notas ul { list-style: none; padding: 0; margin: 6px 0 0; }
#notas li { border-top: 1px solid #e4e2dc; padding: 6px 0; font-size: 12.5px; }
#notas li .meta { color: var(--ink3); font-size: 11.5px; }
#notas li .txt { white-space: pre-wrap; margin: 2px 0; }
#notas li a { font-size: 11.5px; cursor: pointer; }
.leaflet-container.marcando { cursor: crosshair !important; }
/* la barra flotante es una caja grande sobre el mapa: su fondo vacio tapaba la cruz de los popups y el mapa (usuario,
   2026-12-22). El fondo deja pasar el raton; solo sus controles lo toman. */
#flota { pointer-events: none; }
#flota > * { pointer-events: auto; cursor: default; }
.leaflet-popup-close-button { cursor: pointer; }
#notas-casos { display: flex; align-items: center; justify-content: space-between; gap: 6px; background: #fff4e0; border: 1px solid #f0c27a; border-radius: 6px; padding: 6px 8px; margin-bottom: 10px; font-size: 13px; font-weight: 600; }
#notas-casos button { margin: 0; padding: 3px 8px; font-size: 12px; }
#notas li.hecho { opacity: .55; }
#notas li .acc a { margin-right: 10px; }
#notas li .resp { margin: 4px 0 0 10px; padding-left: 8px; border-left: 2px solid #e4e2dc; }
#notas li .resp .txt { margin: 0 0 3px; }
#notas li textarea { min-height: 50px; margin-top: 4px; }
#notas .chip { display: inline-block; font-size: 10.5px; padding: 0 5px; border-radius: 8px; margin-left: 4px; background: #fde2b5; color: #8a4f00; }
#notas .chip.ok { background: #d9ead3; color: #2f6b1f; }
"""
HTML_N = """  <aside id="der">
    <div id="notas">
      <div id="notas-casos"><span id="notas-cuenta">Casos abiertos: –</span><button id="notas-sig" class="sec">Siguiente abierto →</button></div>
      <h3 id="notas-tit">Notas</h3>
      <p class="sub">Dejale una nota a Jonathan: qué está mal y dónde. La nota guarda el aglomerado y el año que estás mirando.
        Podés dejar todas las que quieras, una por cosa. Para señalar un lugar, tocá «Marcar un punto» y hacé clic en el mapa.</p>
      <label for="notas-autor">Tu nombre</label><input type="text" id="notas-autor" maxlength="60" placeholder="p. ej. Pedro">
      <label for="notas-txt">Nota · <span id="notas-donde"></span></label><textarea id="notas-txt" maxlength="5000" placeholder="p. ej. El campo grande al norte del centro aparece construido."></textarea>
      <button id="notas-punto" class="sec">Marcar un punto</button><button id="notas-ok">Guardar nota</button>
      <div class="estado" id="notas-estado"></div>
      <h3 style="margin-top:12px">Casos de este aglomerado</h3>
      <ul id="notas-lista"></ul>
    </div>
"""
rep("</style>", CSS_N + "</style>")
rep('  <aside id="der">\n', HTML_N)

FILAS = [[2, 2, "xw", "sin WSF a 165 m"], [3, 3, "xa", "agua o humedal"], [5, 5, "xc", "relleno censal vacío"],
         [6, 6, "xr", "construido rural (Angel)"], [7, 7, "xg", "verde ≥ 1 ha"], [None, 8, "xo", "abierto ≥ 10 ha sin WSF"],
         [8, 9, "xm", "arrastre hacia atrás"]]
JS = r"""
// ---- visor final (paso 57h) ----
const V7 = __V7__, VN = V7 ? "h_v7" : "h_v4", POR_CASO = __CASOS__, FILAS = __FILAS__;
$("op-landsat").oninput = e => { map.getPane("landsat").style.opacity = 1 - e.target.value / 100; };
const fmtK = x => (Math.round(x * 10) / 10).toLocaleString("es-AR", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
function v4Panel() {
  const a = IH && IH.aglos[st.slug], t = $("v4-tabla"); if (!t) return;
  if (!a || !a.hv4) { t.innerHTML = ""; return; }
  const k4 = a.hv4.km2[st.anio], k7 = V7 && a.hv7 ? a.hv7.km2[st.anio] : null, c = ciudad();
  $("v4-tit").textContent = `Qué saca cada versión · ${c ? c.nombre : st.slug}, ${st.anio}`;
  const cel = (k, i) => k && i != null && k[i] > 0 ? "−" + fmtK(k[i]) : "–";
  t.innerHTML = `<tr><th>km² en el recorte del mapa</th><th>h_v4</th>${k7 ? "<th>h_v7</th>" : ""}</tr>`
    + `<tr><td>H, construido</td><td>${fmtK(k4[0])}</td>${k7 ? `<td>${fmtK(k7[0])}</td>` : ""}</tr>`
    + FILAS.filter(([i4, i7]) => (i4 != null && k4[i4] > 0) || (k7 && k7[i7] > 0))
        .map(([i4, i7, cl, n]) => `<tr><td><i style="background:${RC[cl].c}"></i>${n}</td><td>${cel(k4, i4)}</td>${k7 ? `<td>${cel(k7, i7)}</td>` : ""}</tr>`).join("")
    + `<tr class="tot"><td>Construido final</td><td>${fmtK(k4[1])}</td>${k7 ? `<td>${fmtK(k7[1])}</td>` : ""}</tr>`;
  const p = POR_CASO[st.slug + "/" + st.anio], e = $("v4-caso");
  e.innerHTML = p ? `En ${c ? c.nombre : st.slug} ${st.anio} (${Number(p.Points).toLocaleString("es-AR")} puntos): GISD30 ${p.GISD30.replace(".", ",")} · H ${p.H.replace(".", ",")} · `
      + (V7 ? `h_v4 ${p.h_v4.replace(".", ",")} · <b>h_v7 ${p.h_v7.replace(".", ",")}</b>.` : `<b>h_v4 ${p.h_v4.replace(".", ",")}</b>.`)
    : `Este aglomerado y año todavía no tienen puntos etiquetados.`;
}
// capas de la leyenda que salen de hv4.png / hv7.png (R = construido de la version, G = sacado de H)
st.ocultas.add("bE");                     // el mapa muestra solo lo construido
const MASC = {
  sale4: { on: false, op: 0.85, col: [0, 194, 199], pane: "v4sale", z: 4140, f: (A, B, j, bit) => A[j + 1] & bit, img: ["hv4.png"] },
  sale7: { on: false, op: 0.9, col: [255, 127, 0], pane: "v7sale", z: 4150, f: (A, B, j, bit) => (A[j] & bit) && !(B[j] & bit), img: ["hv4.png", "hv7.png"] },
  // mezcla (paso 68c, exploratorio): voto dentro de H o GISD30; logistica fuera solo en 1990 y 2000
  mix: { on: false, op: 0.75, col: [123, 50, 148], pane: "mezcla", z: 4160, f: (A, B, j, bit) => A[j] & bit, img: ["mix.png"] },
};
const IMGD = {};
const leerImg = url => IMGD[url] || (IMGD[url] = new Promise((ok, mal) => { const im = new Image(); im.onload = () => {
  const k = document.createElement("canvas"); k.width = im.width; k.height = im.height;
  const g = k.getContext("2d"); g.drawImage(im, 0, 0); ok(g.getImageData(0, 0, im.width, im.height)); }; im.onerror = mal; im.src = url; }));
for (const m of Object.values(MASC)) { map.createPane(m.pane).style.zIndex = m.z; map.getPane(m.pane).style.pointerEvents = "none"; }
async function pintarMasc(id) {
  const m = MASC[id], a = IH && IH.aglos[st.slug], c = ciudad(), bit = { 1990: 1, 2000: 2, 2010: 4, 2020: 8 }[st.anio];
  const clave = m.on && a && a.hv4 && (id !== "sale7" || a.hv7) && (id !== "mix" || a.mix) ? st.slug + st.anio : null;
  if (clave === m.clave) return;
  if (m.capa) { map.removeLayer(m.capa); m.capa = null; }
  m.clave = clave; if (!clave) return;
  const D = await Promise.all(m.img.map(f => leerImg(`${DATOS_H}${st.slug}/${f}`)));
  if (m.clave !== clave) return;
  const lz = document.createElement("canvas"); lz.width = D[0].width; lz.height = D[0].height; lz.className = "pixelado";
  const cx = lz.getContext("2d"), img = cx.createImageData(lz.width, lz.height), d = img.data, A = D[0].data, B = D[1] ? D[1].data : null;
  for (let j = 0; j < A.length; j += 4) if (m.f(A, B, j, bit)) { d[j] = m.col[0]; d[j + 1] = m.col[1]; d[j + 2] = m.col[2]; d[j + 3] = 255; }
  cx.putImageData(img, 0, 0);
  m.capa = L.svgOverlay(lz, c.limites, { pane: m.pane, interactive: false, opacity: m.op }).addTo(map);
}
const _pintarGisdV = pintarGisd;
pintarGisd = function () { _pintarGisdV.apply(this, arguments); v4Panel(); pintarMasc("sale4"); if (V7) pintarMasc("sale7"); pintarMasc("mix"); notasCargar(); };
// las cajas flotantes sobre el mapa (barra #flota, grafico #flota-graf) tapaban la cruz de los popups (usuario, 2026-12-22):
// al abrir un popup, si algo que no es el popup esta encima de su cruz, se corre el mapa hasta que la cruz quede libre
function popupLibre(pp, vuelta) {
  const el = pp.getElement(), cb = el && el.querySelector(".leaflet-popup-close-button");
  if (!cb || !map.hasLayer(pp) || vuelta > 3) return;
  const b = cb.getBoundingClientRect(), cx = b.left + b.width / 2, cy = b.top + b.height / 2;
  const tapa = document.elementsFromPoint(cx, cy).find(x => !el.contains(x));
  if (!tapa || document.elementsFromPoint(cx, cy).indexOf(tapa) > document.elementsFromPoint(cx, cy).indexOf(cb)) return;
  let caja = tapa; while (caja.parentElement && caja.parentElement !== map.getContainer()) caja = caja.parentElement;
  const q = caja.getBoundingClientRect(), m = map.getContainer().getBoundingClientRect();
  // abajo de la caja si entra; si no, a su izquierda
  const dy = q.bottom + 8 - el.getBoundingClientRect().top, dx = el.getBoundingClientRect().right - (q.left - 8);
  const off = (el.getBoundingClientRect().bottom + dy < m.bottom) ? [0, -dy] : [dx, 0];
  map.panBy(off, { animate: false });
  setTimeout(() => popupLibre(pp, vuelta + 1), 30);
}
map.on("popupopen", e => setTimeout(() => popupLibre(e.popup, 0), 60));
document.addEventListener("keydown", e => { if (e.key === "Escape") map.closePopup(); });
// ocultar / mostrar el panel de reglas (usuario, 2026-12-27): usa la misma casilla "Left panel" de la barra
(function () {
  const cb = $("ver-izq"), b = document.createElement("button");
  b.type = "button"; b.id = "izq-mostrar"; b.textContent = "Reglas »"; b.title = "Mostrar el panel de reglas";
  document.querySelector("main").appendChild(b);
  const poner = on => { cb.checked = on; cb.onchange(); };
  $("izq-ocultar").onclick = () => poner(false); b.onclick = () => poner(true);
})();
const opDe = k => document.querySelector(`.op-capa[data-capa="${k}"]`);
const _leyendaV = leyenda;
leyenda = function () {
  _leyendaV.apply(this, arguments);          // dibuja el grafico de flujos y deja el estado al dia
  const ul = $("leyenda"); if (!ul) return;
  const op = id => { const r = id === "h" ? $("opacidad") : MASC[id] ? null : opDe(id); return r ? r.value : Math.round(100 - MASC[id].op * 100); };
  const it = (id, on, col, txt) => `<li style="display:block"><label style="display:flex;align-items:center"><input type="checkbox" data-v4="${id}" ${on ? "checked" : ""}>`
    + `<i style="background:${col}"></i>${txt}</label><input type="range" min="0" max="100" value="${op(id)}" data-v4op="${id}" title="Transparencia" style="width:100%;margin:2px 0 4px"></li>`;
  ul.innerHTML = `<li class="sec">Capas · ${st.anio}</li>`
    + it("h", !st.ocultas.has("bC"), RC.bC.c, `${VN} · construido`)
    + it("gisd", !!st.gisdRojo, "#d7191c", "GISD30 original")
    + it("wsf", !!st.wsfOn, "#ffd600", "WSF (DLR)")
    + it("sale4", MASC.sale4.on, "rgb(0,194,199)", "Sacado por h_v4 (H lo tenía)")
    + (V7 ? it("sale7", MASC.sale7.on, "rgb(255,127,0)", "Sacado además por h_v7") : "")
    + it("mix", MASC.mix.on, "rgb(123,50,148)", st.anio <= 2000 ? "Mezcla (prueba): voto en la ciudad + logística afuera" : "Mezcla (prueba): voto en la ciudad (sin logística en " + st.anio + ")")
    + `<li><label><input type="checkbox" id="perim" ${st.perim ? "checked" : ""}><i style="background:#555;border:2px dashed #fff;box-sizing:border-box"></i>límite final (v21)</label></li>`;
  $("perim").onchange = e => { st.perim = e.target.checked; rapido(); };
  ul.querySelectorAll("[data-v4]").forEach(x => x.onchange = () => {
    const id = x.dataset.v4, on = x.checked;
    if (id === "h") { if (on) st.ocultas.delete("bC"); else st.ocultas.add("bC"); rapido(); }
    else if (id === "gisd") { $("gisd-rojo").checked = on; $("gisd-rojo").dispatchEvent(new Event("change")); }
    else if (id === "wsf") { $("wsf-amar").checked = on; $("wsf-amar").dispatchEvent(new Event("change")); }
    else { MASC[id].on = on; pintarMasc(id); }
  });
  ul.querySelectorAll("[data-v4op]").forEach(r => r.oninput = () => {
    const id = r.dataset.v4op;
    if (MASC[id]) { MASC[id].op = 1 - r.value / 100; if (MASC[id].capa) MASC[id].capa.setOpacity(MASC[id].op); return; }
    const t = id === "h" ? $("opacidad") : opDe(id); if (!t) return;
    t.value = r.value; t.dispatchEvent(new Event("input"));
  });
};

// ---- notas por aglomerado (paso 57h, 2026-12-21) ----
// Cada nota es un caso. Respuestas y "resuelto" son filas nuevas que apuntan al caso (ref): la planilla solo crece.
const NOTAS = { url: "", filas: [], slug: null, punto: null, marca: null, marcando: false, capa: L.layerGroup().addTo(map) };
map.createPane("notas").style.zIndex = 4300;
// las capas de arriba (hv4 4135, notas 4300) quedaban por encima de los popups (700) y tapaban su cruz (usuario, 2026-12-22)
map.getPane("popupPane").style.zIndex = 5000; map.getPane("tooltipPane").style.zIndex = 4900;
const notasPend = () => JSON.parse(localStorage.getItem("notas_pendientes") || "[]");
const notasPendSet = a => localStorage.setItem("notas_pendientes", JSON.stringify(a));
const nuevoId = () => (crypto.randomUUID ? crypto.randomUUID() : Date.now().toString(36) + Math.random().toString(36).slice(2));
const nomAglo = slug => { const c = INDICE.ciudades.find(x => x.slug === slug); return c ? c.nombre : slug; };
function notasEstado(t, malo) { const e = $("notas-estado"); e.textContent = t; e.style.color = malo ? "#b2182b" : "var(--ink3)"; }
async function notasEnviar(n) {
  const r = await fetch(NOTAS.url, { method: "POST", body: JSON.stringify(n) });   // text/plain: sin preflight
  const j = await r.json(); if (!j.ok) throw new Error(j.error || "no guardada");
}
async function notasVaciarPend() {
  if (!NOTAS.url) return 0;
  const p = notasPend(), quedan = [];
  for (const n of p) { try { await notasEnviar(n); } catch (e) { quedan.push(n); } }
  notasPendSet(quedan); return p.length - quedan.length;
}
async function notasPublicar(n, ok) {     // manda una fila (nota, respuesta o estado); si no puede, queda en el navegador
  try { if (!NOTAS.url) throw new Error("sin url"); await notasEnviar(n); notasEstado(ok); }
  catch (e) {
    notasPendSet(notasPend().concat([n]));
    notasEstado(NOTAS.url ? "No se pudo llegar a la planilla: queda en este navegador y se envía la próxima vez."
                          : "La planilla todavía no está conectada: queda en este navegador y se envía cuando lo esté.", !!NOTAS.url);
  }
  await notasLeer();
}
async function notasLeer() {
  let filas = notasPend().map(n => Object.assign({ pendiente: true }, n));
  if (NOTAS.url) {
    try { const j = await (await fetch(NOTAS.url, { cache: "no-store" })).json(); filas = filas.concat(j.notas || []); }
    catch (e) { notasEstado("No se pudieron leer las notas compartidas ahora.", true); }
  }
  NOTAS.filas = filas; notasPintar();
}
function notasCasos() {
  const F = NOTAS.filas.slice().sort((a, b) => String(a.cuando).localeCompare(String(b.cuando)));
  const casos = new Map();
  for (const f of F) if (!f.tipo || f.tipo === "nota") casos.set(f.id, Object.assign({}, f, { resp: [], hecho: false, hechoPor: "" }));
  for (const f of F) {
    const c = casos.get(f.ref); if (!c) continue;
    if (f.tipo === "respuesta") c.resp.push(f);
    else if (f.tipo === "resuelto") { c.hecho = true; c.hechoPor = f.autor; }
    else if (f.tipo === "reabierto") { c.hecho = false; c.hechoPor = ""; }
  }
  return [...casos.values()];
}
function notasPopup(n) {
  const d = document.createElement("div"), m = document.createElement("div"), t = document.createElement("div");
  m.style.cssText = "font-size:11px;color:#666"; t.style.cssText = "white-space:pre-wrap;max-width:240px";
  m.textContent = `${n.autor || "anónimo"} · ${nomAglo(n.aglomerado)} ${n.anio || ""}${n.hecho ? " · resuelto" : ""}`; t.textContent = n.nota; d.append(m, t); return d;
}
async function notasIr(n) {
  if (n.aglomerado && n.aglomerado !== st.slug) {
    $("ciudad").value = n.aglomerado; $("ciudad").dispatchEvent(new Event("change"));
    for (let i = 0; i < 60 && !(st.slug === n.aglomerado && ciudad()); i++) await new Promise(r => setTimeout(r, 200));
    await new Promise(r => setTimeout(r, 1500));         // deja terminar el encuadre del aglomerado
  }
  if (n.anio && +n.anio !== +st.anio && $("anio")) { $("anio").value = n.anio; $("anio").dispatchEvent(new Event("change")); }
  if (n.lat && n.lon) map.setView([n.lat, n.lon], Math.max(n.zoom || 15, 15));
  if (String(n.punto) !== "si") return;
  for (let i = 0; i < 30; i++) {                         // la lista del aglomerado se recarga un momento despues
    const m = NOTAS.marcas && NOTAS.marcas.get(n.id); if (m && map.hasLayer(m)) { m.openPopup(); return; }
    await new Promise(r => setTimeout(r, 200));
  }
}
function notasPintar() {
  const slug = st.slug; if (!slug) return;
  $("notas-tit").textContent = `Notas · ${nomAglo(slug)}`;
  $("notas-donde").textContent = `${nomAglo(slug)}, ${st.anio}`;
  const casos = notasCasos(), abiertos = casos.filter(c => !c.hecho);
  const aqui = casos.filter(c => c.aglomerado === slug);
  $("notas-cuenta").textContent = `Casos abiertos: ${abiertos.length}` + (abiertos.length ? ` · ${aqui.filter(c => !c.hecho).length} acá` : "");
  $("notas-sig").disabled = !abiertos.length;
  const ul = $("notas-lista"); ul.innerHTML = ""; NOTAS.capa.clearLayers(); NOTAS.marcas = new Map();
  aqui.sort((a, b) => (a.hecho - b.hecho) || String(b.cuando).localeCompare(String(a.cuando)));
  if (!aqui.length) { const li = document.createElement("li"); li.className = "meta"; li.textContent = "Todavía no hay notas."; ul.appendChild(li); }
  const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
  const fecha = x => { const f = x ? new Date(x) : null; return f && !isNaN(f) ? f.toLocaleDateString("es-AR") : ""; };
  for (const n of aqui) {
    const li = el("li", n.hecho ? "hecho" : ""), m = el("div", "meta");
    m.textContent = `${n.autor || "anónimo"} · ${nomAglo(n.aglomerado)} ${n.anio || ""} · ${fecha(n.cuando)}${n.pendiente ? " · sin enviar todavía" : ""}`;
    const chip = el("span", "chip" + (n.hecho ? " ok" : ""), n.hecho ? `resuelto${n.hechoPor ? " por " + n.hechoPor : ""}` : "abierto"); m.appendChild(chip);
    li.append(m, el("div", "txt", n.nota));
    for (const r of n.resp) {
      const d = el("div", "resp"); d.append(el("div", "meta", `${r.autor || "anónimo"} · ${fecha(r.cuando)}${r.pendiente ? " · sin enviar todavía" : ""}`), el("div", "txt", r.nota)); li.appendChild(d);
    }
    const acc = el("div", "acc");
    if (n.lat && n.lon) {
      if (String(n.punto) === "si") {
        const mk = L.circleMarker([n.lat, n.lon], { pane: "notas", radius: 7, weight: 2, color: "#fff", fillColor: n.hecho ? "#8c8c8c" : "#e08a00", fillOpacity: 1 })
          .bindPopup(notasPopup(n)).addTo(NOTAS.capa); NOTAS.marcas.set(n.id, mk);
      }
      const a = el("a", null, String(n.punto) === "si" ? "Ver el punto" : "Ver la zona"); a.onclick = () => notasIr(n); acc.appendChild(a);
    }
    const ar = el("a", null, "Responder"); acc.appendChild(ar);
    const ah = el("a", null, n.hecho ? "Reabrir" : "Marcar resuelto"); acc.appendChild(ah);
    li.appendChild(acc);
    ar.onclick = () => {
      if (li.querySelector("textarea")) return;
      const t = el("textarea"); t.maxLength = 5000; t.placeholder = "Tu respuesta";
      const b = el("button", null, "Enviar respuesta"), x = el("button", "sec", "Cancelar");
      x.onclick = () => { t.remove(); b.remove(); x.remove(); };
      b.onclick = async () => {
        const txt = t.value.trim(); if (!txt) return;
        b.disabled = true; const autor = $("notas-autor").value.trim(); localStorage.setItem("notas_autor", autor);
        await notasPublicar({ id: nuevoId(), tipo: "respuesta", ref: n.id, aglomerado: n.aglomerado, anio: st.anio, autor, nota: txt,
                              visor: location.pathname.split("/").pop(), cuando: new Date().toISOString() }, "Respuesta guardada.");
      };
      li.append(t, b, x); t.focus();
    };
    ah.onclick = async () => {
      const autor = $("notas-autor").value.trim(); localStorage.setItem("notas_autor", autor);
      await notasPublicar({ id: nuevoId(), tipo: n.hecho ? "reabierto" : "resuelto", ref: n.id, aglomerado: n.aglomerado, anio: st.anio, autor, nota: "",
                            visor: location.pathname.split("/").pop(), cuando: new Date().toISOString() }, n.hecho ? "Caso reabierto." : "Caso marcado como resuelto.");
    };
    ul.appendChild(li);
  }
}
$("notas-sig").onclick = () => {   // siguiente caso abierto: por aglomerado y fecha, despues del ultimo visitado
  const ab = notasCasos().filter(c => !c.hecho).sort((a, b) => String(a.aglomerado).localeCompare(String(b.aglomerado)) || String(a.cuando).localeCompare(String(b.cuando)));
  if (!ab.length) return;
  const i = ab.findIndex(c => c.id === NOTAS.ultimo), n = ab[(i + 1) % ab.length];
  NOTAS.ultimo = n.id; notasIr(n);
};
function notasMarcar(on) {
  NOTAS.marcando = on; $("notas-punto").classList.toggle("on", on);
  map.getContainer().classList.toggle("marcando", on);
  $("notas-punto").textContent = on ? "Hacé clic en el mapa…" : (NOTAS.punto ? "Cambiar el punto" : "Marcar un punto");
}
$("notas-punto").onclick = () => {
  if (NOTAS.marcando) { notasMarcar(false); return; }
  notasMarcar(true);
  map.once("click", e => {
    if (!NOTAS.marcando) return;
    NOTAS.punto = e.latlng; map.closePopup();
    if (NOTAS.marca) NOTAS.marca.setLatLng(e.latlng);
    else NOTAS.marca = L.circleMarker(e.latlng, { pane: "notas", radius: 8, weight: 3, color: "#e08a00", fillColor: "#fff", fillOpacity: 1 }).addTo(map);
    notasMarcar(false); notasEstado("Punto marcado. Escribí la nota y guardala.");
    setTimeout(() => map.closePopup(), 0);
  });
};
async function notasGuardar() {
  const txt = $("notas-txt").value.trim(), autor = $("notas-autor").value.trim();
  if (!txt) { notasEstado("Escribí algo primero.", true); return; }
  localStorage.setItem("notas_autor", autor);
  const ll = NOTAS.punto || map.getCenter();
  const n = { id: nuevoId(), tipo: "nota", ref: "", aglomerado: st.slug, anio: st.anio, autor, nota: txt, lat: +ll.lat.toFixed(6), lon: +ll.lng.toFixed(6),
              zoom: map.getZoom(), punto: NOTAS.punto ? "si" : "no", visor: location.pathname.split("/").pop(), cuando: new Date().toISOString() };
  $("notas-ok").disabled = true;
  $("notas-txt").value = ""; NOTAS.punto = null; if (NOTAS.marca) { map.removeLayer(NOTAS.marca); NOTAS.marca = null; } notasMarcar(false);
  await notasPublicar(n, "Guardada. Podés seguir agregando notas.");
  $("notas-ok").disabled = false;
}
$("notas-ok").onclick = notasGuardar;
function notasCargar() { if (NOTAS.slug !== st.slug || NOTAS.anio !== st.anio) { const cambia = NOTAS.slug !== st.slug; NOTAS.slug = st.slug; NOTAS.anio = st.anio; if (cambia) notasLeer(); else notasPintar(); } }
(async () => {
  $("notas-autor").value = localStorage.getItem("notas_autor") || "";
  try { NOTAS.url = ((await (await fetch("notas_config.json", { cache: "no-store" })).json()).url || "").trim(); } catch (e) {}
  const n = await notasVaciarPend(); if (n) notasEstado(`Se enviaron ${n} fila(s) que estaban guardadas en este navegador.`);
  NOTAS.slug = st.slug; NOTAS.anio = st.anio; notasLeer();
})();
"""
JS = (JS.replace("__V7__", "true" if V7 else "false").replace("__CASOS__", json.dumps(POR_CASO, ensure_ascii=False))
        .replace("__FILAS__", json.dumps(FILAS, ensure_ascii=False)))
i = s.rfind("</script>")
s = s[:i] + JS + s[i:]
open(DST, "w", encoding="utf-8").write(s)
print("escrito", DST, len(s), "caracteres; puntaje:", P["GISD30"], P["H"], P["h_v4"], P["h_v7"], "en", PUNTOS, "puntos,", CIUDADES, "aglomerados")
