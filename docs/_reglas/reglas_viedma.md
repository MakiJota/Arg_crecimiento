---
title: "Viedma - Carmen de Patagones"
parent: "Agglomerations"
permalink: /reglas/viedma/
---


# Viedma - Carmen de Patagones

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
  const U = "{{ site.baseurl }}/assets/reglas/viedma/", B = [[-41.0710825735572, -63.3657235243054], [-40.5773848773684, -62.7664202452403]];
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
| GISD30 | 10.0 | 14.7 | 16.8 | 21.8 |
| corrected | 12.1 | 17.2 | 18.8 | 23.4 |
| urban extent (corrected) | 15.4 | 21.2 | 22.6 | 28.2 |

## What each rule did

Built-up in km² inside the final boundary after each rule, with what that rule added and removed (from the rules engine, with its own km² per pixel; the table above uses the real area of each cell, so they can differ in the last decimal).

| layer | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| start (GISD30) | 10.0 | 14.8 | 16.9 | 21.9 |
| after rule 0 | 9.9 <small>(+0.0 / −0.1)</small> | 15.7 <small>(+1.3 / −0.5)</small> | 17.5 <small>(+1.3 / −0.7)</small> | 22.9 <small>(+2.2 / −1.2)</small> |
| after rule 1 | 9.9 <small>(+0.0 / −0.0)</small> | 15.7 <small>(+0.0 / −0.0)</small> | 17.5 <small>(+0.0 / −0.0)</small> | 22.9 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 12.2 <small>(+2.3 / −0.0)</small> | 17.3 <small>(+1.7 / −0.0)</small> | 19.0 <small>(+1.5 / −0.0)</small> | 23.8 <small>(+1.0 / −0.0)</small> |
| after rule 3 | 12.2 <small>(+0.0 / −0.0)</small> | 17.2 <small>(+0.0 / −0.1)</small> | 18.9 <small>(+0.0 / −0.1)</small> | 23.4 <small>(+0.0 / −0.4)</small> |

## New built-up by type

km² and share of the new built-up of the period.

| period | infill | extension | leapfrog | new, total | removed by a rule |
|---|---:|---:|---:|---:|---:|
| 1990–2000 | 2.0 (40 %) | 2.5 (48 %) | 0.6 (12 %) | 5.1 | 0.1 |
| 2000–2010 | 1.3 (72 %) | 0.2 (9 %) | 0.3 (19 %) | 1.9 | 0.2 |
| 2010–2020 | 2.2 (47 %) | 1.6 (34 %) | 0.9 (19 %) | 4.8 | 0.2 |
| 1990–2020 | 3.2 (28 %) | 6.5 (58 %) | 1.6 (14 %) | 11.3 | 0.1 |

