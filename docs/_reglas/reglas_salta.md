---
title: "Salta"
parent: "Agglomerations"
permalink: /reglas/salta/
---


# Salta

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
| GISD30 | 49.8 | 65.9 | 110.7 | 197.9 |
| corrected | 68.1 | 88.3 | 111.8 | 159.0 |
| difference | +18.3 | +22.4 | +1.0 | −38.9 |
| urban extent of the corrected layer | 65.8 | 86.8 | 106.0 | 175.7 |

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
| start (GISD30) | 49.7 | 65.6 | 110.4 | 197.2 |
| after rule 0 | 46.4 <small>(+1.3 / −4.5)</small> | 59.1 <small>(+0.9 / −7.5)</small> | 86.3 <small>(+0.6 / −24.7)</small> | 147.0 <small>(+5.9 / −56.2)</small> |
| after rule 1 | 46.4 <small>(+0.0 / −0.0)</small> | 59.1 <small>(+0.0 / −0.0)</small> | 86.3 <small>(+0.0 / −0.0)</small> | 146.9 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 57.3 <small>(+10.9 / −0.0)</small> | 73.1 <small>(+14.0 / −0.0)</small> | 99.8 <small>(+13.5 / −0.0)</small> | 156.7 <small>(+9.8 / −0.0)</small> |
| after rule 3 | 67.9 <small>(+0.0 / −0.5)</small> | 88.0 <small>(+0.0 / −0.4)</small> | 111.4 <small>(+0.0 / −1.6)</small> | 158.4 <small>(+0.0 / −6.6)</small> |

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
| 1990–2000 | 5.4 (27 %) | 10.9 (54 %) | 3.8 (19 %) | 20.1 | 2.0 | 0.0 |
| 2000–2010 | 5.9 (25 %) | 4.2 (18 %) | 13.2 (57 %) | 23.4 | 2.3 | 0.0 |
| 2010–2020 | 7.7 (16 %) | 14.8 (31 %) | 24.6 (52 %) | 47.0 | 4.7 | 0.0 |
| 1990–2020 | 9.5 (10 %) | 39.1 (43 %) | 41.9 (46 %) | 90.5 | 3.0 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/salta/","bounds":[[-25.288761,-65.78945],[-24.499299,-64.994743]],"anios":[1990,2000,2010,2020],"gisd":{"1990":49.832241,"2000":65.863486,"2010":110.748084,"2020":197.911938},"corr":{"1990":68.133019,"2000":88.310255,"2010":111.769645,"2020":159.001645},"flujos":{"1990":{"bb":40.14081,"road":4.740788,"rem":{"oc":0.39246,"on":3.932616,"ow":0.120205,"re":0.003616,"rx":0.501747},"add":{"cd":11.028103,"nc":1.271227,"rf":10.952092},"gisd":49.832241,"corr":68.133019},"2000":{"bb":52.254855,"road":5.896553,"rem":{"oc":0.5878,"on":6.556482,"ow":0.18352,"re":0.000906,"rx":0.383369},"add":{"cd":14.682884,"ma":0.444083,"nc":0.938758,"rf":14.093123},"gisd":65.863486,"corr":88.310255},"2010":{"bb":73.896996,"road":11.501214,"rem":{"oc":2.55659,"on":21.316941,"ow":0.32552,"re":0.002716,"rx":1.148107},"add":{"cd":11.79708,"ma":0.403409,"nc":0.600115,"rf":13.570832},"gisd":110.748084,"corr":111.769645},"2020":{"bb":116.165214,"road":21.430597,"rem":{"oc":6.344104,"on":48.854398,"ow":0.783709,"re":0.00452,"rx":4.329396},"add":{"cd":5.175134,"ma":0.55084,"nc":0.330372,"of":5.550504,"rf":9.798985},"gisd":197.911938,"corr":159.001645}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":5.366882,"ext":10.940719,"sal":3.782068,"amb":67.837003,"sac":0},"2000_2010":{"inf":5.908263,"ext":4.230508,"sal":13.218801,"amb":87.926672,"sac":0},"2010_2020":{"inf":7.696926,"ext":14.760139,"sal":24.569807,"amb":111.284244,"sac":0},"1990_2020":{"inf":9.451527,"ext":39.072869,"sal":41.949717,"amb":67.837003,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

