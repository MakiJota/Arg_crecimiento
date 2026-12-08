---
title: "Gran La Plata"
parent: "Agglomerations"
permalink: /reglas/la_plata/
---


# Gran La Plata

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
  const U = "{{ site.baseurl }}/assets/reglas/la_plata/", B = [[-35.316496576332, -58.2545356240015], [-34.7548319643269, -57.5712022601325]];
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
| GISD30 | 136.6 | 157.0 | 209.2 | 276.9 |
| corrected | 148.3 | 169.1 | 219.0 | 286.4 |
| urban extent (corrected) | 179.0 | 200.5 | 274.7 | 371.5 |

## What each rule did

Built-up in km² inside the final boundary after each rule, with what that rule added and removed (from the rules engine, with its own km² per pixel; the table above uses the real area of each cell, so they can differ in the last decimal).

| layer | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| start (GISD30) | 136.5 | 157.0 | 209.1 | 276.8 |
| after rule 0 | 137.0 <small>(+5.7 / −5.2)</small> | 156.0 <small>(+5.7 / −6.7)</small> | 205.2 <small>(+5.9 / −9.8)</small> | 272.9 <small>(+11.1 / −15.0)</small> |
| after rule 1 | 137.0 <small>(+0.0 / −0.0)</small> | 156.0 <small>(+0.0 / −0.0)</small> | 205.2 <small>(+0.0 / −0.0)</small> | 272.9 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 149.9 <small>(+12.8 / −0.0)</small> | 172.4 <small>(+16.4 / −0.0)</small> | 225.5 <small>(+20.3 / −0.0)</small> | 296.8 <small>(+23.9 / −0.0)</small> |
| after rule 3 | 148.2 <small>(+0.0 / −1.6)</small> | 169.0 <small>(+0.0 / −3.3)</small> | 218.9 <small>(+0.0 / −6.6)</small> | 286.3 <small>(+0.0 / −10.5)</small> |

## New built-up by type

km² and share of the new built-up of the period.

| period | infill | extension | leapfrog | new, total | removed by a rule |
|---|---:|---:|---:|---:|---:|
| 1990–2000 | 10.4 (46 %) | 2.5 (11 %) | 9.9 (43 %) | 22.8 | 2.0 |
| 2000–2010 | 20.9 (40 %) | 8.5 (16 %) | 22.4 (43 %) | 51.8 | 1.9 |
| 2010–2020 | 30.1 (43 %) | 17.7 (26 %) | 21.5 (31 %) | 69.3 | 1.9 |
| 1990–2020 | 33.2 (24 %) | 54.5 (39 %) | 52.0 (37 %) | 139.7 | 1.6 |

