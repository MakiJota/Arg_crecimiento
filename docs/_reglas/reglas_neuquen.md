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
| GISD30 | 98.7 | 130.6 | 173.0 | 224.0 |
| corrected | 91.0 | 109.6 | 135.4 | 173.8 |
| difference | −7.7 | −21.0 | −37.6 | −50.2 |
| urban extent of the corrected layer | 105.1 | 124.8 | 157.2 | 218.0 |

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
| start (GISD30) | 98.3 | 130.1 | 172.5 | 223.3 |
| after rule 0 | 88.7 <small>(+1.8 / −11.4)</small> | 112.3 <small>(+1.8 / −19.5)</small> | 142.2 <small>(+1.7 / −32.0)</small> | 184.4 <small>(+6.6 / −45.4)</small> |
| after rule 1 | 88.7 <small>(+0.0 / −0.0)</small> | 112.3 <small>(+0.0 / −0.0)</small> | 142.2 <small>(+0.0 / −0.0)</small> | 184.4 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 96.6 <small>(+7.9 / −0.0)</small> | 118.9 <small>(+6.6 / −0.0)</small> | 150.0 <small>(+7.9 / −0.0)</small> | 193.1 <small>(+8.7 / −0.0)</small> |
| after rule 3 | 90.7 <small>(+0.0 / −5.9)</small> | 109.2 <small>(+0.0 / −9.7)</small> | 135.0 <small>(+0.0 / −15.0)</small> | 173.2 <small>(+0.0 / −19.9)</small> |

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
| 1990–2000 | 7.9 (38 %) | 3.6 (17 %) | 9.5 (45 %) | 21.0 | 2.1 | 2.4 |
| 2000–2010 | 11.7 (43 %) | 3.6 (13 %) | 12.0 (44 %) | 27.3 | 2.7 | 1.5 |
| 2010–2020 | 16.2 (40 %) | 9.6 (24 %) | 15.1 (37 %) | 40.9 | 4.1 | 2.6 |
| 1990–2020 | 19.1 (23 %) | 34.3 (41 %) | 31.1 (37 %) | 84.4 | 2.8 | 1.7 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/neuquen/","bounds":[[-40.351565,-69.452109],[-38.325977,-67.285369]],"anios":[1990,2000,2010,2020],"gisd":{"1990":98.652621,"2000":130.555265,"2010":173.029987,"2020":224.003099},"corr":{"1990":90.981095,"2000":109.570877,"2010":135.423716,"2020":173.789507},"flujos":{"1990":{"bb":68.790655,"road":12.523799,"rem":{"oc":2.288852,"on":8.216361,"ow":0.910805,"re":0.017348,"rx":5.904802},"add":{"fa":1.781142,"rf":7.8855},"gisd":98.652621,"corr":90.981095},"2000":{"bb":84.240183,"road":16.989471,"rem":{"oc":3.761275,"on":14.490176,"ow":1.349087,"re":0.017359,"rx":9.707715},"add":{"fa":1.755587,"rf":6.585637},"gisd":130.555265,"corr":109.570877},"2010":{"bb":104.235611,"road":21.585999,"rem":{"oc":6.042919,"on":24.372865,"ow":1.719334,"re":0.021912,"rx":15.051346},"add":{"fa":1.719989,"rf":7.882116},"gisd":173.029987,"corr":135.423716},"2020":{"bb":131.649158,"road":26.822459,"rem":{"oc":8.832698,"on":34.351457,"ow":2.336774,"re":0.033866,"rx":19.976688},"add":{"fa":1.697171,"of":4.883954,"rf":8.736766},"gisd":224.003099,"corr":173.789507}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":7.879563,"ext":3.589877,"sal":9.489463,"amb":88.455897,"sac":2.39569},"2000_2010":{"inf":11.683379,"ext":3.567746,"sal":12.018423,"amb":107.961232,"sac":1.453568},"2010_2020":{"inf":16.201313,"ext":9.611926,"sal":15.071925,"amb":132.656664,"sac":2.574117},"1990_2020":{"inf":19.077083,"ext":34.285202,"sal":31.052238,"amb":89.127304,"sac":1.724283}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

