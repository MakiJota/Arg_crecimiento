# 57g · visor de alternativas de H (usuario, 2026-12-18): docs/visor/final_rules_alt.html
#
# Copia final_rules_h.html (paso 57c) con la misma barra de arriba (anios, aglomerados, fondos, capas), el panel
# derecho, el grafico de flujos y la leyenda, y cambia el panel izquierdo: en vez de los ajustes de H, una lista de
# capas para comparar, cada una con su casilla, sus km2 del anio (todo el marco) y su transparencia:
#   GISD30 original, H (por regla, la capa de clases de siempre), h_v4, h_v5, h_r3, h_on60, h_ondens, h_v6, modelo por region.
# La leyenda suma arriba las capas prendidas; si H esta apagada muestra solo esas.
# Lee docs/visor/datos_h/<slug>/: e_<anio>.png (R bit 1 = GISD30, G bit 1 = H), hv4.png, hv5.png, hr3.png, hon60.png,
# honden.png, hv6.png, hml.png (R: bits 1/2/4/8 = construido 1990/2000/2010/2020). Pasos 67e, 67g, 67h, 67q.
# Uso: python scripts/57g_visor_alternativas.py   (despues de 57c; se vuelve a correr si cambia final_rules_h.html)
import os

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
SRC = os.path.join(RAIZ, "docs", "visor", "final_rules_h.html"); DST = os.path.join(RAIZ, "docs", "visor", "final_rules_alt.html")
s = open(SRC, encoding="utf-8").read()


def rep(a, b, n=1):
    global s
    if s.count(a) != n: raise SystemExit(f"esperaba {n} vez/veces: {a[:70]!r} (hay {s.count(a)})")
    s = s.replace(a, b)


rep("<title>Final rules · run H (precomputed)</title>", "<title>Final rules · alternatives of H</title>")

CSS = """
#izq > :not(#alt-panel) { display: none !important; }
#alt-panel h3 { font-size: 13px; margin: 0 0 4px; color: var(--head); }
#alt-panel .ayuda { margin: 0 0 10px; }
.alt-it { display: grid; grid-template-columns: 18px 14px 1fr auto; gap: 6px; align-items: start; padding: 7px 0; border-top: 1px solid var(--line, #e4e2dc); }
.alt-it:first-of-type { border-top: 0; }
.alt-it i { width: 14px; height: 14px; border-radius: 3px; margin-top: 2px; display: inline-block; }
.alt-it .nom { font-size: 12.5px; line-height: 1.3; color: var(--ink); }
.alt-it .nom small { display: block; color: var(--ink3); font-size: 11px; }
.alt-it .km { font-size: 12px; font-weight: 600; white-space: nowrap; color: var(--ink); text-align: right; }
.alt-it input[type=range] { grid-column: 3 / 5; width: 100%; margin: 2px 0 0; }
.alt-it.off .nom, .alt-it.off .km { opacity: .55; }
"""
rep("</style>", CSS + "</style>")

PANEL = """  <aside id="izq">
    <div id="alt-panel">
      <h3>Layers to compare</h3>
      <p class="ayuda">Each layer is built-up in the year chosen above. km² = the whole map frame. The slider sets transparency.
      Scores on the SPOT labels: <code>final_rules/ALTERNATIVAS.md</code>.</p>
      <div id="alt-lista"></div>
    </div>
"""
rep('  <aside id="izq">\n', PANEL)

JS = r"""
// ---- alternativas de H (paso 57g) ----
const ALT = [
  { id: "gisd", nom: "GISD30 original", sub: "as it comes, before any rule", col: [214, 39, 30], f: y => `e_${y}.png`, uno: true },
  { id: "h", nom: "H · final run", sub: "coloured by the rule that decided each pixel (legend)", col: [31, 78, 121], f: y => `e_${y}.png`, uno: true, canal: 1 },
  { id: "hv4", nom: "h_v4", sub: "H minus: no WSF within 165 m, water, census fill with no Overture building or street, Angel's rural built-up, open green ≥ 1 ha", col: [40, 100, 210], f: () => "hv4.png" },
  { id: "hv5", nom: "h_v5", sub: "h_v4 + census fill only in tracts ≥ 10,000 people/km²", col: [0, 150, 160], f: () => "hv5.png" },
  { id: "hr3", nom: "h_r3", sub: "h_v5 + rule 3 (trim) off", col: [230, 140, 20], f: () => "hr3.png" },
  { id: "hon60", nom: "h_on60", sub: "h_v5 + rule 0 'no building' relaxed from 30 m to 60 m", col: [150, 80, 200], f: () => "hon60.png" },
  { id: "honden", nom: "h_ondens", sub: "h_v5 + rule 0 'no building' off in tracts ≥ 2,000 people/km²", col: [200, 60, 120], f: () => "honden.png" },
  { id: "hv6", nom: "h_v6", sub: "h_v5 + rule 3 off + both rule 0 reliefs", col: [20, 120, 60], f: () => "hv6.png" },
  { id: "hml", nom: "Region model", sub: "logistic by region (dry / humid), only removes from H, + h_v4's WSF and water cuts; 1990 and 2000", col: [120, 110, 0], f: () => "hml.png" },
];
const ALT_ON = { gisd: false, h: true, hv6: true }, ALT_OP = {}, ALT_CAPA = {}, ALT_CLAVE = {}, ALT_IMG = {};
ALT.forEach((a, i) => { ALT_OP[a.id] = a.id === "h" ? 1 : 0.8; map.createPane("alt_" + a.id).style.zIndex = 4200 + i; map.getPane("alt_" + a.id).style.pointerEvents = "none"; });
const rgb = c => `rgb(${c[0]},${c[1]},${c[2]})`;
async function altImagen(slug, file) {
  const k = slug + "/" + file;
  if (!(k in ALT_IMG)) ALT_IMG[k] = await new Promise(ok => { const im = new Image(); im.onload = () => {
    const c = document.createElement("canvas"); c.width = im.width; c.height = im.height;
    const g = c.getContext("2d"); g.drawImage(im, 0, 0); ok(g.getImageData(0, 0, im.width, im.height)); };
    im.onerror = () => ok(null); im.src = `${DATOS_H}${slug}/${file}`; });
  return ALT_IMG[k];
}
function altBit(a, D, j) {
  const bit = { 1990: 1, 2000: 2, 2010: 4, 2020: 8 }[st.anio];
  return a.uno ? (D.data[j + (a.canal || 0)] & 1) : (D.data[j] & bit);
}
async function altKm() {
  const ag = IH && IH.aglos[st.slug]; if (!ag) return;
  const f = ag.km_pix[String(st.anio)].f, slug = st.slug, anio = st.anio;
  for (const a of ALT) {
    const D = await altImagen(slug, a.f(anio)), el = $("altkm-" + a.id);
    if (!el || slug !== st.slug || anio !== st.anio) continue;
    if (!D) { el.textContent = "—"; el.title = "not built for this city or year"; continue; }
    let n = 0; for (let j = 0; j < D.data.length; j += 4) if (altBit(a, D, j)) n++;
    el.textContent = fmt1(n * f) + " km²"; el.title = fmt0(n) + " pixels";
  }
}
function altLista() {
  $("alt-lista").innerHTML = ALT.map(a => `<div class="alt-it${ALT_ON[a.id] ? "" : " off"}" id="altit-${a.id}">
    <input type="checkbox" data-alt="${a.id}" ${ALT_ON[a.id] ? "checked" : ""}><i style="background:${rgb(a.col)}"></i>
    <span class="nom">${a.nom}<small>${a.sub}</small></span><span class="km" id="altkm-${a.id}">…</span>
    <input type="range" min="0" max="100" value="${Math.round(100 - ALT_OP[a.id] * 100)}" data-altop="${a.id}" title="Transparency"></div>`).join("");
  document.querySelectorAll("[data-alt]").forEach(x => x.onchange = e => {
    const id = e.target.dataset.alt; ALT_ON[id] = e.target.checked; $("altit-" + id).classList.toggle("off", !ALT_ON[id]);
    pintarAlt(); leyenda(); });
  document.querySelectorAll("[data-altop]").forEach(x => x.oninput = e => {
    const id = e.target.dataset.altop; ALT_OP[id] = 1 - e.target.value / 100;
    if (id === "h") map.getPane("clases").style.opacity = ALT_OP.h; else if (ALT_CAPA[id]) ALT_CAPA[id].setOpacity(ALT_OP[id]); });
}
async function pintarAlt() {
  const c = ciudad(); if (!c) return;
  map.getPane("clases").style.display = ALT_ON.h ? "" : "none"; map.getPane("clases").style.opacity = ALT_OP.h;
  altKm();
  for (const a of ALT) {
    if (a.id === "h") continue;
    const clave = ALT_ON[a.id] ? st.slug + st.anio : null;
    if (clave === ALT_CLAVE[a.id]) continue;
    if (ALT_CAPA[a.id]) { map.removeLayer(ALT_CAPA[a.id]); ALT_CAPA[a.id] = null; }
    ALT_CLAVE[a.id] = clave; if (!clave) continue;
    const D = await altImagen(st.slug, a.f(st.anio));
    if (ALT_CLAVE[a.id] !== clave || !D) continue;
    const lz = document.createElement("canvas"); lz.width = D.width; lz.height = D.height; lz.className = "pixelado";
    const cx = lz.getContext("2d"), img = cx.createImageData(D.width, D.height), d = img.data;
    for (let j = 0; j < D.data.length; j += 4)
      if (altBit(a, D, j)) { d[j] = a.col[0]; d[j + 1] = a.col[1]; d[j + 2] = a.col[2]; d[j + 3] = 255; }
    cx.putImageData(img, 0, 0);
    ALT_CAPA[a.id] = L.svgOverlay(lz, c.limites, { pane: "alt_" + a.id, interactive: false, opacity: ALT_OP[a.id] }).addTo(map);
  }
}
const _pintarGisdH = pintarGisd;
pintarGisd = function () { _pintarGisdH.apply(this, arguments); pintarAlt(); };
const _leyendaH = leyenda;
leyenda = function () {
  _leyendaH.apply(this, arguments);
  const ul = $("leyenda"); if (!ul) return;
  const on = ALT.filter(a => a.id !== "h" && ALT_ON[a.id]);
  const h = (on.length ? `<li class="sec">Layers shown</li>` : "") + on.map(a => `<li><i style="background:${rgb(a.col)}"></i>${a.nom}: built-up</li>`).join("");
  if (!ALT_ON.h) ul.innerHTML = h || `<li style="color:var(--ink3)">No layer on</li>`;
  else ul.insertAdjacentHTML("afterbegin", h + (h ? `<li class="sec">H, by rule</li>` : ""));
};
altLista();
"""
i = s.rfind("</script>")
s = s[:i] + JS + s[i:]
open(DST, "w", encoding="utf-8").write(s)
print("escrito", DST, len(s), "caracteres")
