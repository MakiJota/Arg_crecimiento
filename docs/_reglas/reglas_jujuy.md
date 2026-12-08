---
title: "Jujuy - Palpalá"
parent: "Agglomerations"
permalink: /reglas/jujuy/
---


# Jujuy - Palpalá

Everything inside the final boundary (white dashed line). Method and rule values: [Method]({{ site.baseurl }}/reglas/metodo/).

<style>
.rg-bar{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;margin:6px 0;font-size:14px}
.rg-btns{display:inline-flex;border:1px solid #ccc;border-radius:6px;overflow:hidden}
.rg-btns button{border:0;border-left:1px solid #ddd;background:#fff;padding:4px 11px;cursor:pointer;font:inherit}
.rg-btns button:first-child{border-left:0}.rg-btns button.on{background:#1f4e79;color:#fff}
.rg-swipe{position:relative;height:620px;border:1px solid #ddd;border-radius:6px;overflow:hidden}
.rg-swipe .leaflet-container,div#rg-m1{height:100%}
div#rg-m2{height:600px;border:1px solid #ddd;border-radius:6px}
.rg-swipe input[type=range]{position:absolute;inset:0;width:100%;height:100%;margin:0;z-index:1000;background:transparent;-webkit-appearance:none;appearance:none;pointer-events:none}
.rg-swipe input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;pointer-events:auto;width:34px;height:34px;border-radius:50%;background:#fff;border:2px solid #333;cursor:ew-resize;box-shadow:0 1px 4px rgba(0,0,0,.4)}
.rg-swipe input[type=range]::-moz-range-thumb{pointer-events:auto;width:30px;height:30px;border-radius:50%;background:#fff;border:2px solid #333;cursor:ew-resize}
.rg-swipe input[type=range]::-webkit-slider-runnable-track{background:transparent}.rg-swipe input[type=range]::-moz-range-track{background:transparent}
.rg-linea{position:absolute;top:0;bottom:0;width:3px;margin-left:-1px;background:#fff;z-index:999;pointer-events:none;box-shadow:0 0 3px rgba(0,0,0,.5)}
.rg-et{position:absolute;top:10px;z-index:999;background:rgba(255,255,255,.92);padding:3px 8px;border-radius:5px;font-size:13px;font-weight:600;pointer-events:none}
.rg-et.izq{left:52px;color:#b2182b}.rg-et.der{right:10px;color:#2166ac}
.rg-pix{image-rendering:pixelated}
.rg-ley{font-size:12.5px;color:#555;margin:2px 0 14px}.rg-li{white-space:nowrap;margin-right:10px}
.rg-li i,.rg-tab i{display:inline-block;width:11px;height:11px;border-radius:2px;margin-right:4px;vertical-align:-1px}
.rg-tit{font-weight:600;margin:10px 0 2px}.rg-tab{font-size:13px}.rg-tab td,.rg-tab th{padding:2px 8px}
</style>

<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>

## 1 · Built-up: GISD30 and the corrected layer

Drag the white handle: to its left, GISD30 as it comes (red); to its right, the layer corrected by the rules (blue).

<div class="rg-bar"><span><b>Year</b> <span class="rg-btns" id="rg-anios"></span></span><span><b>Transparency</b> <input type="range" id="rg-op1" min="0" max="100" value="15" style="vertical-align:middle"></span></div>
<div class="rg-swipe"><div id="rg-m1"></div><div class="rg-linea" id="rg-linea"></div><input type="range" id="rg-sw" min="0" max="1" step="0.001" value="0.5" aria-label="Swipe between GISD30 and the corrected layer"><span class="rg-et izq" id="rg-et-izq"></span><span class="rg-et der" id="rg-et-der"></span></div>

### How much built-up

<div id="rg-g1"></div>

| km² | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| GISD30 | 22.2 | 30.0 | 45.7 | 96.3 |
| corrected | 26.5 | 38.8 | 50.8 | 85.9 |
| difference | +4.2 | +8.7 | +5.1 | −10.5 |
| urban extent of the corrected layer | 31.6 | 47.2 | 60.9 | 101.7 |

### What the rules removed and added

By cause and year: what GISD30 marks as built that the rules took out (below the line), and what they added (above).

<div id="rg-g2"></div>

### From GISD30 to the corrected layer

The year chosen on the map. Hover a band for its numbers.

<div id="rg-sankey"></div>

### Rule by rule

Built-up in km² after each rule, with what that rule added and removed (from the rules engine, with its own km² per pixel, so the last decimal can differ from the tables above).

| layer | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| start (GISD30) | 22.2 | 29.9 | 45.5 | 96.0 |
| after rule 0 | 20.1 <small>(+0.0 / −2.0)</small> | 31.5 <small>(+5.3 / −3.8)</small> | 43.3 <small>(+5.3 / −7.5)</small> | 82.0 <small>(+9.0 / −23.0)</small> |
| after rule 1 | 20.1 <small>(+0.0 / −0.0)</small> | 31.5 <small>(+0.0 / −0.0)</small> | 43.3 <small>(+0.0 / −0.0)</small> | 82.0 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 26.4 <small>(+6.3 / −0.0)</small> | 38.6 <small>(+7.2 / −0.0)</small> | 50.7 <small>(+7.4 / −0.0)</small> | 87.7 <small>(+5.7 / −0.0)</small> |
| after rule 3 | 26.4 <small>(+0.0 / −0.0)</small> | 38.6 <small>(+0.0 / −0.0)</small> | 50.6 <small>(+0.0 / −0.2)</small> | 85.5 <small>(+0.0 / −2.2)</small> |

## 2 · Growth: what is new, and where

New built-up of each period in the corrected layer, by type: **infill** inside the urban extent of the first year, **extension** in patches that touch it, **leapfrog** in patches that do not.

<div class="rg-bar"><span><b>Period</b> <span class="rg-btns" id="rg-periodos"></span></span><span><b>Transparency</b> <input type="range" id="rg-op2" min="0" max="100" value="10" style="vertical-align:middle"></span></div>
<div id="rg-m2"></div>
<div class="rg-ley" id="rg-ley2"></div>

### How much is new, by type

<div id="rg-g3"></div>

### Pace

<div id="rg-g4"></div>

| period | infill | extension | leapfrog | new, total | km² a year | removed by a rule |
|---|---:|---:|---:|---:|---:|---:|
| 1990–2000 | 2.7 (21 %) | 5.8 (45 %) | 4.3 (34 %) | 12.9 | 1.3 | 0.7 |
| 2000–2010 | 5.3 (43 %) | 2.8 (23 %) | 4.2 (34 %) | 12.4 | 1.2 | 0.4 |
| 2010–2020 | 11.1 (31 %) | 14.3 (40 %) | 10.4 (29 %) | 35.8 | 3.6 | 0.9 |
| 1990–2020 | 7.9 (13 %) | 39.7 (67 %) | 11.9 (20 %) | 59.5 | 2.0 | 0.4 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/jujuy/","bounds":[[-24.518521,-65.794765],[-23.88112,-64.911334]],"anios":[1990,2000,2010,2020],"gisd":{"1990":22.237447,"2000":30.042404,"2010":45.697173,"2020":96.326933},"corr":{"1990":26.477544,"2000":38.758974,"2010":50.784767,"2020":85.853989},"flujos":{"1990":{"bb":18.3771,"road":1.770631,"rem":{"oc":0.140438,"on":1.182949,"ow":0.731127,"re":0.000902,"rx":0.034299},"add":{"rf":6.329813},"gisd":22.237447,"corr":26.477544},"2000":{"bb":24.000111,"road":2.246816,"rem":{"oc":0.164745,"on":2.284121,"ow":1.322292,"re":0.001801,"rx":0.022519},"add":{"fa":5.306379,"rf":7.205668},"gisd":30.042404,"corr":38.758974},"2010":{"bb":34.639801,"road":3.382866,"rem":{"oc":0.262888,"on":4.908215,"ow":2.333226,"re":0.007211,"rx":0.162965},"add":{"fa":5.295582,"rf":7.466518},"gisd":45.697173,"corr":50.784767},"2020":{"bb":61.961594,"road":9.079112,"rem":{"oc":0.943828,"on":16.425916,"ow":5.746477,"re":0.000902,"rx":2.169104},"add":{"fa":5.387582,"of":3.653515,"rf":5.772186},"gisd":96.326933,"corr":85.853989}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":2.747863,"ext":5.792596,"sal":4.345826,"amb":25.700488,"sac":0.659332},"2000_2010":{"inf":5.327659,"ext":2.827372,"sal":4.238283,"amb":38.165825,"sac":0.420948},"2010_2020":{"inf":11.079125,"ext":14.30794,"sal":10.409882,"amb":49.675601,"sac":0.883539},"1990_2020":{"inf":7.930998,"ext":39.698954,"sal":11.872531,"amb":25.970064,"sac":0.389756}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

