# 57h · visor final de h_v4: docs/visor/final_h_v4.html (usuario, 2026-12-18)
#
# Copia final_rules_h.html (paso 57c) con la barra de arriba (anio, aglomerado, fondos, GISD30 original, WSF, MapBiomas,
# edificios), el grafico de flujos, el panel derecho y la leyenda, y cambia:
#   - los datos: lee e4_<anio>.png (paso 67j) en vez de e_<anio>.png, asi el mapa, el grafico de flujos y el panel derecho
#     describen h_v4; las celdas que h_v4 saca de H son clases nuevas (xw, xa, xc, xr, xg, xm, xh) con su color y su causa;
#   - el panel izquierdo: el metodo en pasos y lo que h_v4 saca en el aglomerado y anio elegidos (indice_h.json, hv4.km2),
#     y el puntaje en las etiquetas SPOT (leido de final_rules/ALTERNATIVAS.md, paso 67h; ninguna cifra escrita a mano);
#   - una barra de transparencia para el Landsat;
#   - saca de la barra las capas de comparacion (h_v2, h_v4 suelta, modelo por region).
# Uso: python scripts/57h_visor_hv4.py   (despues de 57c y 67j; se vuelve a correr si cambia final_rules_h.html)
import os, re

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
SRC = os.path.join(RAIZ, "docs", "visor", "final_rules_h.html"); DST = os.path.join(RAIZ, "docs", "visor", "final_h_v4.html")
s = open(SRC, encoding="utf-8").read()


def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit(f"esperaba {n} vez/veces: {a[:70]!r} (hay {s.count(a)})")
    s = s.replace(a, b)


# puntaje en las etiquetas, de ALTERNATIVAS.md (fila All)
alt = open(os.path.join(RAIZ, "final_rules", "ALTERNATIVAS.md"), encoding="utf-8").read().splitlines()
cab = next(l for l in alt if l.startswith("| City"))
tot = next(l for l in alt if l.startswith("| **All**"))
col = [c.strip() for c in cab.strip("|").split("|")]; val = [c.strip().strip("*") for c in tot.strip("|").split("|")]
P = dict(zip(col, val))
PUNTOS = f"{int(P['Points']):,}"
CIUDADES = len({l.split("|")[1].strip().rsplit(" ", 1)[0] for l in alt if l.startswith("| ") and not l.startswith(("| City", "| **All", "|---"))})

rep("<title>Final rules · run H (precomputed)</title>", "<title>GISD30 corrected · h_v4</title>")
rep("const blob = await (await fetch(`${DATOS_H}${slug}/e_${anio}.png`)).blob();",
    "const blob = await (await fetch(`${DATOS_H}${slug}/e4_${anio}.png`)).blob();")
rep('"nc", "cd", "ma"];', '"nc", "cd", "ma", "xw", "xa", "xc", "xr", "xg", "xm", "xh"];')
rep("const RC = {\n", """const RC = {
  xw: { c: "#111111", t: "h_v4 removed: no WSF Evolution cell within 165 m" },
  xa: { c: "#2b8cbe", t: "h_v4 removed: water or wetland" },
  xc: { c: "#e7298a", t: "h_v4 removed: census fill with no Overture building or street" },
  xr: { c: "#a6761d", t: "h_v4 removed: Angel's rural built-up (< 25 % built within 1 km²)" },
  xg: { c: "#66a61e", t: "h_v4 removed: park or green, no building or street, ≥ 1 ha" },
  xm: { c: "#7570b3", t: "h_v4 removed: carried back from a later year (no demolitions)" },
  xh: { c: "#999999", t: "h_v4 removed: census fill in large patches" },
""")
rep("cd: 4, ma: 4 };", "cd: 4, ma: 4, xw: 4, xa: 4, xc: 4, xr: 4, xg: 4, xm: 4, xh: 4 };")
rep("const CAUSA = { ", 'const CAUSA = { xw: "h_v4: no WSF nearby", xa: "h_v4: water or wetland", xc: "h_v4: empty census fill", '
    'xr: "h_v4: rural built-up (Angel)", xg: "h_v4: open green land", xm: "h_v4: carried back", xh: "h_v4: large census fill", ')
rep("""        <option value="carto">Light map</option>
      </select></div>""", """        <option value="carto">Light map</option>
      </select></div>
      <div class="f-it f-mas"><span>Landsat transparency</span><input type="range" id="op-landsat" min="0" max="100" value="0" title="Transparency of the Landsat background"></div>""")
rep("> H (result) · its transparency is the Result transparency slider", "> h_v4 (result) · its transparency is the Result transparency slider")

CSS = """
#izq > :not(#v4-panel) { display: none !important; }
.f-it:has(#hv2-lab), .f-it:has(#hv4-lab), .f-it:has(#ml-lab) { display: none !important; }
#v4-panel h3 { font-size: 13px; margin: 0 0 6px; color: var(--head); }
#v4-panel ol { padding-left: 18px; margin: 0 0 10px; font-size: 12.5px; line-height: 1.4; color: var(--ink); }
#v4-panel li { margin-bottom: 5px; }
#v4-panel table { width: 100%; border-collapse: collapse; font-size: 12px; margin: 4px 0 10px; }
#v4-panel td { padding: 3px 4px; border-top: 1px solid #e4e2dc; }
#v4-panel td:last-child { text-align: right; font-weight: 600; white-space: nowrap; }
#v4-panel i { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 5px; vertical-align: -1px; }
"""
rep('const ORD_R = ["ow", "oc", "on", "re", "rx", "x"]', 'const ORD_R = ["ow", "oc", "on", "re", "rx", "xw", "xa", "xc", "xr", "xg", "xm", "xh", "x"]')
for a_, b_ in [("· Run H", "· h_v4"), ("Run H: built-up never disappears", "Built-up never disappears")]:
    if a_ in s: s = s.replace(a_, b_)
rep("</style>", CSS + "</style>")

PANEL = f"""  <aside id="izq">
    <div id="v4-panel">
      <h3>GISD30 corrected · h_v4</h3>
      <ol>
        <li><b>GISD30</b> (Zhang et al. 2022): impervious surface at 30 m from Landsat, cut into 1990, 2000, 2010 and 2020. Tick “GISD30 original” above to see it in red.</li>
        <li><b>Rules (run H)</b>: the densest census tracts as core; Overture removes built-up on water, farmland or with no building within 30 m; open land enclosed by the city is filled; sparse tracts keep at most one pixel per dwelling; dense census tracts (≥ 2,000 people/km²) date old centres; nothing built disappears in a later decade.</li>
        <li><b>h_v4 removals</b> on top of H: no WSF Evolution cell within 165 m; water or wetland; census fill with no Overture building or street within 90 m; Angel's rural built-up (under 25 % built within 1 km²); parks or green land with no building or street, ≥ 1 ha. What goes in a year goes in every earlier year.</li>
      </ol>
      <h3 id="v4-tit">What h_v4 removes</h3>
      <table id="v4-tabla"></table>
      <h3>Checked against SPOT 1990-2000</h3>
      <p class="ayuda">{PUNTOS} hand-labelled points on SPOT images (10 m) in {CIUDADES} agglomerations; share where the layer agrees with the label (built and not built):
      GISD30 {P['GISD30']} · H {P['H']} · <b>h_v4 {P['h_v4']}</b>.</p>
    </div>
"""
rep('  <aside id="izq">\n', PANEL)

JS = r"""
// ---- visor final h_v4 (paso 57h) ----
$("op-landsat").oninput = e => { map.getPane("landsat").style.opacity = 1 - e.target.value / 100; };
const V4_FILAS = [[2, "xw", "no WSF within 165 m"], [3, "xa", "water or wetland"], [5, "xc", "census fill, nothing on it today"],
  [6, "xr", "rural built-up (Angel)"], [7, "xg", "open green ≥ 1 ha"], [8, "xm", "carried back (no demolitions)"]];
function v4Panel() {
  const a = IH && IH.aglos[st.slug], t = $("v4-tabla"); if (!t) return;
  if (!a || !a.hv4) { t.innerHTML = ""; return; }
  const k = a.hv4.km2[st.anio], c = ciudad();
  $("v4-tit").textContent = `What h_v4 removes · ${c ? c.nombre : st.slug}, ${st.anio}`;
  t.innerHTML = `<tr><td>H, built-up</td><td>${fmt1(k[0])} km²</td></tr>`
    + V4_FILAS.filter(([i]) => k[i] > 0).map(([i, c, n]) => `<tr><td><i style="background:${RC[c].c}"></i>${n}</td><td>−${fmt1(k[i])} km²</td></tr>`).join("")
    + `<tr><td><b>h_v4, built-up</b></td><td>${fmt1(k[1])} km²</td></tr>`
    + `<tr><td colspan="2" style="color:var(--ink3);font-weight:400;text-align:left">Whole map frame. The chart and right panel count inside the boundary.</td></tr>`;
}
const _pintarGisdV4 = pintarGisd;
pintarGisd = function () { _pintarGisdV4.apply(this, arguments); v4Panel(); };
const _leyendaV4 = leyenda;
leyenda = function () {
  _leyendaV4.apply(this, arguments);
  const ul = $("leyenda"); if (!ul || st.m !== "reg") return;
  if (ul.querySelector("[data-clase=xw]")) return;
  ul.insertAdjacentHTML("beforeend", `<li class="sec">Removed by h_v4</li>` + ["xw", "xa", "xc", "xr", "xg", "xm"].map(c =>
    `<li><label style="display:flex;align-items:center"><input type="checkbox" data-clase="${c}" ${st.ocultas.has(c) ? "" : "checked"}><i style="background:${RC[c].c}"></i>${RC[c].t.replace("h_v4 removed: ", "")}</label></li>`).join(""));
  ul.querySelectorAll("input[data-clase^=x]").forEach(x => x.onchange = () => {
    if (x.checked) st.ocultas.delete(x.dataset.clase); else st.ocultas.add(x.dataset.clase);
    rapido();
  });
};
"""
i = s.rfind("</script>")
s = s[:i] + JS + s[i:]
open(DST, "w", encoding="utf-8").write(s)
print("escrito", DST, len(s), "caracteres; puntaje:", P["GISD30"], P["H"], P["h_v4"], "en", PUNTOS, "puntos")
