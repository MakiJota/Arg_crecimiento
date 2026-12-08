---
title: "Santa Rosa - Toay"
parent: "Agglomerations"
permalink: /reglas/santa_rosa/
---


# Santa Rosa - Toay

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
  const U = "{{ site.baseurl }}/assets/reglas/santa_rosa/", B = [[-36.8321236657195, -64.5412564869449], [-36.3730303531992, -64.0238457858749]];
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
| GISD30 | 16.6 | 22.8 | 31.3 | 40.9 |
| corrected | 21.1 | 27.0 | 35.0 | 43.8 |
| urban extent (corrected) | 24.9 | 30.9 | 41.6 | 52.5 |

## What each rule did

Built-up in km² inside the final boundary after each rule, with what that rule added and removed (from the rules engine, with its own km² per pixel; the table above uses the real area of each cell, so they can differ in the last decimal).

| layer | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| start (GISD30) | 16.6 | 22.8 | 31.3 | 40.9 |
| after rule 0 | 18.4 <small>(+2.2 / −0.3)</small> | 24.5 <small>(+2.5 / −0.7)</small> | 32.3 <small>(+2.5 / −1.5)</small> | 42.0 <small>(+3.6 / −2.5)</small> |
| after rule 1 | 18.4 <small>(+0.0 / −0.0)</small> | 24.5 <small>(+0.0 / −0.0)</small> | 32.3 <small>(+0.0 / −0.0)</small> | 42.0 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 21.3 <small>(+2.9 / −0.0)</small> | 27.4 <small>(+2.9 / −0.0)</small> | 35.7 <small>(+3.4 / −0.0)</small> | 44.9 <small>(+2.9 / −0.0)</small> |
| after rule 3 | 21.1 <small>(+0.0 / −0.2)</small> | 27.0 <small>(+0.0 / −0.4)</small> | 35.0 <small>(+0.0 / −0.7)</small> | 43.8 <small>(+0.0 / −1.1)</small> |

## New built-up by type

km² and share of the new built-up of the period.

| period | infill | extension | leapfrog | new, total | removed by a rule |
|---|---:|---:|---:|---:|---:|
| 1990–2000 | 2.4 (39 %) | 2.0 (32 %) | 1.8 (29 %) | 6.2 | 0.3 |
| 2000–2010 | 3.7 (45 %) | 2.4 (29 %) | 2.1 (26 %) | 8.2 | 0.2 |
| 2010–2020 | 4.0 (43 %) | 4.2 (45 %) | 1.0 (11 %) | 9.2 | 0.4 |
| 1990–2020 | 4.3 (19 %) | 16.2 (71 %) | 2.3 (10 %) | 22.8 | 0.1 |

