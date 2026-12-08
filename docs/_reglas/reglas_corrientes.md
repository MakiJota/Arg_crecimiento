---
title: "Corrientes"
parent: "Agglomerations"
permalink: /reglas/corrientes/
---


# Corrientes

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
  const U = "{{ site.baseurl }}/assets/reglas/corrientes/", B = [[-27.7017534233348, -58.9114256018963], [-27.3387521016898, -58.5267767563917]];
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
| GISD30 | 36.2 | 43.2 | 51.9 | 67.4 |
| corrected | 39.6 | 47.4 | 54.3 | 66.0 |
| urban extent (corrected) | 46.1 | 54.0 | 60.2 | 76.3 |

## What each rule did

Built-up in km² inside the final boundary after each rule, with what that rule added and removed (from the rules engine, with its own km² per pixel; the table above uses the real area of each cell, so they can differ in the last decimal).

| layer | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| start (GISD30) | 36.2 | 43.2 | 51.9 | 67.4 |
| after rule 0 | 36.5 <small>(+1.5 / −1.2)</small> | 43.2 <small>(+1.5 / −1.5)</small> | 50.9 <small>(+1.6 / −2.6)</small> | 64.6 <small>(+2.3 / −5.1)</small> |
| after rule 1 | 36.5 <small>(+0.0 / −0.0)</small> | 43.2 <small>(+0.0 / −0.0)</small> | 50.8 <small>(+0.0 / −0.0)</small> | 64.6 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 39.9 <small>(+3.4 / −0.0)</small> | 47.5 <small>(+4.3 / −0.0)</small> | 54.6 <small>(+3.7 / −0.0)</small> | 66.7 <small>(+2.0 / −0.0)</small> |
| after rule 3 | 39.6 <small>(+0.0 / −0.3)</small> | 47.4 <small>(+0.0 / −0.1)</small> | 54.3 <small>(+0.0 / −0.3)</small> | 66.0 <small>(+0.0 / −0.7)</small> |

## New built-up by type

km² and share of the new built-up of the period.

| period | infill | extension | leapfrog | new, total | removed by a rule |
|---|---:|---:|---:|---:|---:|
| 1990–2000 | 4.1 (50 %) | 1.8 (22 %) | 2.3 (28 %) | 8.1 | 0.4 |
| 2000–2010 | 3.4 (47 %) | 1.4 (19 %) | 2.5 (34 %) | 7.3 | 0.3 |
| 2010–2020 | 3.8 (32 %) | 2.1 (17 %) | 6.1 (51 %) | 12.0 | 0.3 |
| 1990–2020 | 7.3 (27 %) | 8.9 (34 %) | 10.3 (39 %) | 26.5 | 0.1 |

