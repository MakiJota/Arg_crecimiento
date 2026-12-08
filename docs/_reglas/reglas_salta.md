---
title: "Salta"
parent: "Agglomerations"
permalink: /reglas/salta/
---


# Salta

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
  const U = "{{ site.baseurl }}/assets/reglas/salta/", B = [[-25.2887614537942, -65.789450025988], [-24.4992987690704, -64.994743247776]];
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
| GISD30 | 49.6 | 65.5 | 110.0 | 196.5 |
| corrected | 60.4 | 76.7 | 102.1 | 154.6 |
| urban extent (corrected) | 71.7 | 93.1 | 112.8 | 182.8 |

## What each rule did

Built-up in km² inside the final boundary after each rule, with what that rule added and removed (from the rules engine, with its own km² per pixel; the table above uses the real area of each cell, so they can differ in the last decimal).

| layer | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| start (GISD30) | 49.6 | 65.6 | 110.2 | 196.7 |
| after rule 0 | 49.7 <small>(+4.6 / −4.5)</small> | 62.6 <small>(+4.5 / −7.5)</small> | 90.0 <small>(+4.5 / −24.6)</small> | 150.6 <small>(+9.9 / −56.0)</small> |
| after rule 1 | 49.7 <small>(+0.0 / −0.0)</small> | 62.6 <small>(+0.0 / −0.0)</small> | 90.0 <small>(+0.0 / −0.0)</small> | 150.6 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 60.9 <small>(+11.2 / −0.0)</small> | 77.3 <small>(+14.7 / −0.0)</small> | 103.9 <small>(+13.9 / −0.0)</small> | 161.2 <small>(+10.6 / −0.0)</small> |
| after rule 3 | 60.4 <small>(+0.0 / −0.5)</small> | 76.7 <small>(+0.0 / −0.5)</small> | 102.2 <small>(+0.0 / −1.7)</small> | 154.7 <small>(+0.0 / −6.5)</small> |

## New built-up by type

km² and share of the new built-up of the period.

| period | infill | extension | leapfrog | new, total | removed by a rule |
|---|---:|---:|---:|---:|---:|
| 1990–2000 | 7.0 (40 %) | 6.7 (38 %) | 4.0 (22 %) | 17.7 | 1.4 |
| 2000–2010 | 10.7 (40 %) | 3.7 (14 %) | 12.0 (45 %) | 26.5 | 1.0 |
| 2010–2020 | 15.0 (27 %) | 18.2 (33 %) | 21.7 (39 %) | 55.0 | 2.4 |
| 1990–2020 | 15.1 (16 %) | 45.9 (48 %) | 34.1 (36 %) | 95.1 | 0.9 |

