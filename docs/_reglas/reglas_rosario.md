---
title: "Gran Rosario"
parent: "Agglomerations"
permalink: /reglas/rosario/
---


# Gran Rosario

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
  const U = "{{ site.baseurl }}/assets/reglas/rosario/", B = [[-33.330114523083, -61.1458712710884], [-32.4056543223003, -60.426883220936]];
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
| GISD30 | 152.5 | 175.9 | 232.0 | 298.4 |
| corrected | 165.2 | 186.1 | 234.1 | 297.2 |
| urban extent (corrected) | 195.5 | 221.2 | 286.3 | 375.1 |

## What each rule did

Built-up in km² inside the final boundary after each rule, with what that rule added and removed (from the rules engine, with its own km² per pixel; the table above uses the real area of each cell, so they can differ in the last decimal).

| layer | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| start (GISD30) | 152.5 | 176.0 | 232.1 | 298.5 |
| after rule 0 | 154.5 <small>(+5.2 / −3.2)</small> | 176.5 <small>(+5.3 / −4.7)</small> | 229.7 <small>(+7.5 / −9.8)</small> | 295.0 <small>(+15.9 / −19.3)</small> |
| after rule 1 | 154.5 <small>(+0.0 / −0.0)</small> | 176.5 <small>(+0.0 / −0.0)</small> | 229.7 <small>(+0.0 / −0.0)</small> | 295.0 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 166.7 <small>(+12.2 / −0.0)</small> | 188.3 <small>(+11.8 / −0.0)</small> | 239.3 <small>(+9.5 / −0.0)</small> | 305.7 <small>(+10.7 / −0.0)</small> |
| after rule 3 | 165.2 <small>(+0.0 / −1.4)</small> | 186.2 <small>(+0.0 / −2.1)</small> | 234.2 <small>(+0.0 / −5.1)</small> | 297.3 <small>(+0.0 / −8.4)</small> |

## New built-up by type

km² and share of the new built-up of the period.

| period | infill | extension | leapfrog | new, total | removed by a rule |
|---|---:|---:|---:|---:|---:|
| 1990–2000 | 10.7 (47 %) | 2.8 (12 %) | 9.0 (40 %) | 22.5 | 1.5 |
| 2000–2010 | 19.7 (39 %) | 12.2 (24 %) | 18.0 (36 %) | 50.0 | 2.0 |
| 2010–2020 | 27.4 (42 %) | 16.3 (25 %) | 21.5 (33 %) | 65.2 | 2.2 |
| 1990–2020 | 30.0 (23 %) | 61.9 (47 %) | 41.1 (31 %) | 133.0 | 1.0 |

