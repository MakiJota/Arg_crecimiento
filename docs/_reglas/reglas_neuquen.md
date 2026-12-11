---
title: "Neuquén - Plottier"
parent: "Agglomerations"
permalink: /reglas/neuquen/
---


# Neuquén - Plottier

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
| GISD30 | 99.4 | 131.6 | 174.5 | 225.8 |
| corrected | 93.9 | 114.9 | 140.2 | 179.5 |
| difference | −5.5 | −16.7 | −34.3 | −46.3 |
| urban extent of the corrected layer | 105.5 | 125.1 | 158.2 | 219.5 |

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
| start (GISD30) | 99.1 | 131.2 | 173.9 | 225.0 |
| after rule 0 | 89.3 <small>(+1.8 / −11.5)</small> | 113.1 <small>(+1.8 / −19.8)</small> | 143.2 <small>(+1.7 / −32.5)</small> | 185.7 <small>(+6.6 / −45.8)</small> |
| after rule 1 | 89.3 <small>(+0.0 / −0.0)</small> | 113.1 <small>(+0.0 / −0.0)</small> | 143.1 <small>(+0.0 / −0.0)</small> | 185.7 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 97.2 <small>(+7.9 / −0.0)</small> | 119.7 <small>(+6.6 / −0.0)</small> | 151.1 <small>(+8.0 / −0.0)</small> | 194.6 <small>(+8.9 / −0.0)</small> |
| after rule 3 | 93.6 <small>(+0.0 / −5.9)</small> | 114.5 <small>(+0.0 / −9.8)</small> | 139.7 <small>(+0.0 / −15.1)</small> | 178.9 <small>(+0.0 / −20.0)</small> |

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
| 1990–2000 | 7.5 (36 %) | 3.8 (18 %) | 9.6 (46 %) | 20.9 | 2.1 | 0.0 |
| 2000–2010 | 9.9 (39 %) | 3.4 (13 %) | 11.9 (47 %) | 25.2 | 2.5 | 0.0 |
| 2010–2020 | 15.0 (38 %) | 9.5 (24 %) | 14.8 (38 %) | 39.3 | 3.9 | 0.0 |
| 1990–2020 | 18.3 (21 %) | 34.3 (40 %) | 32.9 (38 %) | 85.5 | 2.8 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/neuquen/","bounds":[[-40.351565,-69.452109],[-38.325977,-67.285369]],"anios":[1990,2000,2010,2020],"gisd":{"1990":99.381811,"2000":131.623525,"2010":174.4839,"2020":225.776949},"corr":{"1990":93.911595,"2000":114.890538,"2010":140.16481,"2020":179.510074},"flujos":{"1990":{"bb":69.138805,"road":12.738185,"rem":{"oc":2.575976,"on":8.873415,"ow":0.084048,"re":0.019175,"rx":5.952208},"add":{"cd":2.294054,"fa":1.781142,"rf":7.959409},"gisd":99.381811,"corr":93.911595},"2000":{"bb":85.835841,"road":17.341594,"rem":{"oc":4.176907,"on":15.418153,"ow":0.139864,"re":0.010061,"rx":8.701105},"add":{"cd":2.110927,"fa":1.755587,"ma":1.261023,"rf":6.585566},"gisd":131.623525,"corr":114.890538},"2010":{"bb":106.753033,"road":21.982802,"rem":{"oc":6.548753,"on":25.619855,"ow":0.222009,"re":0.012785,"rx":13.344663},"add":{"cd":0.815812,"fa":1.719989,"ma":0.868675,"rf":8.024499},"gisd":174.4839,"corr":140.16481},"2020":{"bb":136.008976,"road":27.334178,"rem":{"oc":9.403189,"on":35.868964,"ow":0.318881,"re":0.024712,"rx":16.818049},"add":{"fa":1.697171,"ma":0.67566,"of":4.883954,"rf":8.910135},"gisd":225.776949,"corr":179.510074}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":7.531655,"ext":3.803479,"sal":9.613856,"amb":93.777889,"sac":0},"2000_2010":{"inf":9.942138,"ext":3.377114,"sal":11.918996,"amb":114.726878,"sac":0},"2010_2020":{"inf":15.037232,"ext":9.45575,"sal":14.796156,"amb":139.965126,"sac":0},"1990_2020":{"inf":18.25993,"ext":34.341461,"sal":32.874984,"amb":93.777889,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

