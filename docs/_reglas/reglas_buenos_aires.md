---
title: "Gran Buenos Aires"
parent: "Agglomerations"
permalink: /reglas/buenos_aires/
---


# Gran Buenos Aires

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
| GISD30 | 1,414.2 | 1,571.8 | 1,854.7 | 2,176.4 |
| corrected | 1,602.3 | 1,757.9 | 1,974.7 | 2,291.2 |
| difference | +188.1 | +186.0 | +120.0 | +114.9 |
| urban extent of the corrected layer | 1,747.6 | 1,918.8 | 2,199.7 | 2,591.1 |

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
| start (GISD30) | 1,410.3 | 1,567.5 | 1,849.7 | 2,170.5 |
| after rule 0 | 1,390.6 <small>(+0.0 / −19.8)</small> | 1,540.6 <small>(+0.0 / −26.9)</small> | 1,806.7 <small>(+0.2 / −43.2)</small> | 2,158.6 <small>(+63.6 / −75.5)</small> |
| after rule 1 | 1,390.6 <small>(+0.0 / −0.0)</small> | 1,540.5 <small>(+0.0 / −0.1)</small> | 1,806.6 <small>(+0.0 / −0.1)</small> | 2,158.5 <small>(+0.0 / −0.1)</small> |
| after rule 2 | 1,480.6 <small>(+90.0 / −0.0)</small> | 1,639.6 <small>(+99.0 / −0.0)</small> | 1,889.1 <small>(+82.5 / −0.0)</small> | 2,226.4 <small>(+67.9 / −0.0)</small> |
| after rule 3 | 1,598.0 <small>(+0.0 / −8.5)</small> | 1,753.1 <small>(+0.0 / −12.7)</small> | 1,969.5 <small>(+0.0 / −24.0)</small> | 2,285.2 <small>(+0.0 / −36.9)</small> |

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
| 1990–2000 | 72.0 (46 %) | 40.3 (26 %) | 42.8 (28 %) | 155.2 | 15.5 | 0.0 |
| 2000–2010 | 83.6 (39 %) | 53.4 (25 %) | 79.3 (37 %) | 216.3 | 21.6 | 0.0 |
| 2010–2020 | 138.2 (44 %) | 90.4 (29 %) | 87.3 (28 %) | 315.8 | 31.6 | 0.0 |
| 1990–2020 | 172.4 (25 %) | 331.3 (48 %) | 183.6 (27 %) | 687.3 | 22.9 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/buenos_aires/","bounds":[[-35.253937,-59.42713],[-33.856362,-57.968738]],"anios":[1990,2000,2010,2020],"gisd":{"1990":1414.189158,"2000":1571.826983,"2010":1854.70497,"2020":2176.381771},"corr":{"1990":1602.30046,"2000":1757.855571,"2010":1974.671723,"2020":2291.246957},"flujos":{"1990":{"bb":1269.75876,"road":117.706339,"rem":{"oc":1.028191,"on":16.461038,"ow":0.94736,"re":0.030673,"rx":8.256798},"add":{"cd":124.546934,"nc":0.041471,"rf":90.246956},"gisd":1414.189158,"corr":1602.30046},"2000":{"bb":1402.36278,"road":133.417036,"rem":{"oc":1.386919,"on":22.515227,"ow":1.212148,"re":0.037805,"rx":10.895068},"add":{"cd":119.90422,"ma":2.891125,"nc":0.008115,"rf":99.272295},"gisd":1571.826983,"corr":1757.855571},"2010":{"bb":1617.469364,"road":177.306991,"rem":{"oc":2.431871,"on":36.297251,"ow":1.692855,"re":0.046871,"rx":19.459768},"add":{"cd":92.834295,"ma":4.158223,"nc":0.169224,"rf":82.733626},"gisd":1854.70497,"corr":1974.671723},"2020":{"bb":1849.132758,"road":226.365531,"rem":{"oc":3.723535,"on":63.685482,"ow":2.67879,"re":0.041328,"rx":30.754348},"add":{"cd":79.403478,"ma":4.497102,"of":63.844733,"rf":68.003356},"gisd":2176.381771,"corr":2291.246957}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":72.024039,"ext":40.331789,"sal":42.828339,"amb":1598.482376,"sac":0},"2000_2010":{"inf":83.570566,"ext":53.415908,"sal":79.312511,"amb":1753.666542,"sac":0},"2010_2020":{"inf":138.189823,"ext":90.377404,"sal":87.252313,"amb":1969.965527,"sac":0},"1990_2020":{"inf":172.370857,"ext":331.296256,"sal":183.635578,"amb":1598.482376,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

