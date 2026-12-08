---
title: "Concordia"
parent: "Agglomerations"
permalink: /reglas/concordia/
---


# Concordia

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
  const U = "{{ site.baseurl }}/assets/reglas/concordia/", B = [[-31.5822660986397, -58.2388160542153], [-31.147664899944, -57.9118402216744]];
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
| GISD30 | 20.7 | 24.7 | 32.6 | 43.9 |
| corrected | 23.3 | 27.3 | 34.4 | 43.3 |
| urban extent (corrected) | 24.3 | 29.1 | 37.3 | 46.4 |

## What each rule did

Built-up in km² inside the final boundary after each rule, with what that rule added and removed (from the rules engine, with its own km² per pixel; the table above uses the real area of each cell, so they can differ in the last decimal).

| layer | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| start (GISD30) | 20.7 | 24.7 | 32.6 | 43.9 |
| after rule 0 | 20.8 <small>(+1.1 / −1.1)</small> | 24.3 <small>(+1.1 / −1.5)</small> | 31.1 <small>(+1.1 / −2.6)</small> | 41.3 <small>(+2.4 / −5.0)</small> |
| after rule 1 | 20.8 <small>(+0.0 / −0.0)</small> | 24.3 <small>(+0.0 / −0.0)</small> | 31.1 <small>(+0.0 / −0.0)</small> | 41.3 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 23.4 <small>(+2.7 / −0.0)</small> | 27.7 <small>(+3.4 / −0.0)</small> | 35.1 <small>(+4.0 / −0.0)</small> | 44.7 <small>(+3.4 / −0.0)</small> |
| after rule 3 | 23.2 <small>(+0.0 / −0.2)</small> | 27.3 <small>(+0.0 / −0.4)</small> | 34.3 <small>(+0.0 / −0.7)</small> | 43.3 <small>(+0.0 / −1.4)</small> |

## New built-up by type

km² and share of the new built-up of the period.

| period | infill | extension | leapfrog | new, total | removed by a rule |
|---|---:|---:|---:|---:|---:|
| 1990–2000 | 2.3 (53 %) | 0.5 (11 %) | 1.5 (36 %) | 4.3 | 0.2 |
| 2000–2010 | 3.4 (47 %) | 1.3 (18 %) | 2.6 (36 %) | 7.3 | 0.2 |
| 2010–2020 | 4.0 (42 %) | 2.3 (24 %) | 3.2 (34 %) | 9.5 | 0.5 |
| 1990–2020 | 4.5 (22 %) | 8.2 (40 %) | 7.7 (38 %) | 20.4 | 0.3 |

