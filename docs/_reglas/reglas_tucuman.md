---
title: "Gran Tucumán - Tafí Viejo"
parent: "Agglomerations"
permalink: /reglas/tucuman/
---


# Gran Tucumán - Tafí Viejo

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
  const U = "{{ site.baseurl }}/assets/reglas/tucuman/", B = [[-27.4096867455282, -65.8234770522871], [-26.4771554154621, -64.7770781203595]];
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
| GISD30 | 102.1 | 123.1 | 166.8 | 229.2 |
| corrected | 118.4 | 140.0 | 179.2 | 240.6 |
| urban extent (corrected) | 136.8 | 160.2 | 205.9 | 270.7 |

## What each rule did

Built-up in km² inside the final boundary after each rule, with what that rule added and removed (from the rules engine, with its own km² per pixel; the table above uses the real area of each cell, so they can differ in the last decimal).

| layer | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| start (GISD30) | 102.2 | 123.2 | 166.9 | 229.3 |
| after rule 0 | 102.2 <small>(+2.0 / −2.0)</small> | 122.4 <small>(+2.0 / −2.8)</small> | 163.6 <small>(+1.9 / −5.3)</small> | 229.9 <small>(+9.9 / −9.3)</small> |
| after rule 1 | 102.2 <small>(+0.0 / −0.0)</small> | 122.4 <small>(+0.0 / −0.0)</small> | 163.6 <small>(+0.0 / −0.0)</small> | 229.9 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 118.9 <small>(+16.7 / −0.0)</small> | 140.5 <small>(+18.1 / −0.0)</small> | 181.1 <small>(+17.6 / −0.0)</small> | 244.1 <small>(+14.2 / −0.0)</small> |
| after rule 3 | 118.5 <small>(+0.0 / −0.4)</small> | 140.1 <small>(+0.0 / −0.4)</small> | 179.3 <small>(+0.0 / −1.8)</small> | 240.7 <small>(+0.0 / −3.4)</small> |

## New built-up by type

km² and share of the new built-up of the period.

| period | infill | extension | leapfrog | new, total | removed by a rule |
|---|---:|---:|---:|---:|---:|
| 1990–2000 | 11.4 (50 %) | 5.6 (24 %) | 6.0 (26 %) | 23.0 | 1.4 |
| 2000–2010 | 15.8 (39 %) | 8.0 (20 %) | 16.6 (41 %) | 40.5 | 1.3 |
| 2010–2020 | 27.4 (43 %) | 16.3 (26 %) | 20.1 (31 %) | 63.8 | 2.4 |
| 1990–2020 | 28.9 (24 %) | 52.4 (43 %) | 41.5 (34 %) | 122.8 | 0.6 |

