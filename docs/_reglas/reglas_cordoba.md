---
title: "Gran Córdoba"
parent: "Agglomerations"
permalink: /reglas/cordoba/
---


# Gran Córdoba

GISD30 against the layer corrected by the rules, and the typology of new built-up, inside the final boundary (white dashed line). Method and rule values: [Method]({{ site.baseurl }}/reglas/metodo/).


<div id="mapa" style="height:620px;border:1px solid #ddd;border-radius:6px"></div>
<div style="margin:8px 0 4px;display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;font-size:14px">
  <span><b>Show</b> <select id="capa"><option value="cmp_1990">GISD30 vs corrected, 1990</option><option value="cmp_2000">GISD30 vs corrected, 2000</option><option value="cmp_2010">GISD30 vs corrected, 2010</option><option value="cmp_2020" selected>GISD30 vs corrected, 2020</option><option value="tip_1990_2000">New built-up 1990–2000: typology</option><option value="tip_2000_2010">New built-up 2000–2010: typology</option><option value="tip_2010_2020">New built-up 2010–2020: typology</option><option value="tip_1990_2020">New built-up 1990–2020: typology</option></select></span>
  <span><b>Transparency</b> <input type="range" id="opac" min="0" max="100" value="20" style="vertical-align:middle"></span>
  <span id="ley"></span>
</div>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script>
(function () {
  const U = "{{ site.baseurl }}/assets/reglas/cordoba/", B = [[-32.0327150367793, -64.8249727130776], [-30.7386695120984, -63.7667876073698]];
  const LEY = {
    cmp: [["#1f4e79", "built in both"], ["#e31a1c", "only in GISD30: removed by the rules"], ["#1a9850", "only corrected: added by the rules"]],
    tip: [["#1b9e77", "infill"], ["#d95f02", "extension"], ["#7570b3", "leapfrog"], ["#969696", "built in both years"], ["#000000", "removed by a rule"]] };
  const map = L.map("mapa", { preferCanvas: true });
  L.tileLayer("https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
    { maxZoom: 19, attribution: "Imagery: Esri, Maxar, Earthstar Geographics" }).addTo(map);
  map.fitBounds(B);
  let capa = null;
  const ver = () => {
    const v = document.getElementById("capa").value, op = 1 - document.getElementById("opac").value / 100;
    if (capa) map.removeLayer(capa);
    capa = L.imageOverlay(U + v + ".png", B, { opacity: op, className: "pix" }).addTo(map);
    const k = v.startsWith("cmp") ? "cmp" : "tip";
    document.getElementById("ley").innerHTML = LEY[k].map(([c, t]) => `<span style="white-space:nowrap"><i style="display:inline-block;width:12px;height:12px;background:${c};border-radius:2px;vertical-align:-1px;margin-right:4px"></i>${t}</span>`).join(" &nbsp; ");
  };
  document.getElementById("capa").onchange = ver;
  document.getElementById("opac").oninput = () => { if (capa) capa.setOpacity(1 - document.getElementById("opac").value / 100); };
  fetch(U + "limite.geojson").then(r => r.json()).then(g => { const l = L.geoJSON(g, { style: { color: "#fff", weight: 2, dashArray: "6 5", fill: false } }).addTo(map); map.fitBounds(l.getBounds()); });
  ver();
})();
</script>
<style>.pix { image-rendering: pixelated; }</style>


## GISD30 and the corrected layer

Built-up in km² inside the final boundary.

| | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| GISD30 | 197.7 | 223.8 | 314.5 | 436.4 |
| corrected | 230.9 | 258.9 | 344.3 | 465.3 |
| urban extent (corrected) | 278.4 | 304.6 | 409.0 | 561.1 |

## What each rule did

Built-up in km² inside the final boundary after each rule, with what that rule added and removed (from the rules engine, with its own km² per pixel; the table above uses the real area of each cell, so they can differ in the last decimal).

| layer | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| start (GISD30) | 197.6 | 223.6 | 314.3 | 436.2 |
| after rule 0 | 209.7 <small>(+17.4 / −5.2)</small> | 234.9 <small>(+17.8 / −6.5)</small> | 321.3 <small>(+18.1 / −11.1)</small> | 443.5 <small>(+30.8 / −23.5)</small> |
| after rule 1 | 209.7 <small>(+0.0 / −0.0)</small> | 234.9 <small>(+0.0 / −0.0)</small> | 321.3 <small>(+0.0 / −0.0)</small> | 443.5 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 232.1 <small>(+22.4 / −0.0)</small> | 260.4 <small>(+25.5 / −0.0)</small> | 349.7 <small>(+28.5 / −0.0)</small> | 475.1 <small>(+31.6 / −0.0)</small> |
| after rule 3 | 230.7 <small>(+0.0 / −1.4)</small> | 258.7 <small>(+0.0 / −1.7)</small> | 344.1 <small>(+0.0 / −5.7)</small> | 465.0 <small>(+0.0 / −10.1)</small> |

## New built-up by type

km² and share of the new built-up of the period.

| period | infill | extension | leapfrog | new, total | removed by a rule |
|---|---:|---:|---:|---:|---:|
| 1990–2000 | 18.0 (58 %) | 4.7 (15 %) | 8.6 (28 %) | 31.3 | 3.3 |
| 2000–2010 | 31.6 (36 %) | 19.0 (22 %) | 37.1 (42 %) | 87.7 | 2.3 |
| 2010–2020 | 47.8 (38 %) | 27.9 (22 %) | 48.8 (39 %) | 124.5 | 3.5 |
| 1990–2020 | 51.1 (22 %) | 91.5 (39 %) | 93.1 (40 %) | 235.8 | 1.4 |

