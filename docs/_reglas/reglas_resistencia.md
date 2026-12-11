---
title: "Gran Resistencia"
parent: "Agglomerations"
permalink: /reglas/resistencia/
---


# Gran Resistencia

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
| GISD30 | 54.9 | 63.0 | 78.2 | 100.9 |
| corrected | 63.8 | 73.2 | 84.7 | 102.6 |
| difference | +8.9 | +10.2 | +6.5 | +1.8 |
| urban extent of the corrected layer | 75.8 | 84.0 | 98.5 | 122.2 |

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
| start (GISD30) | 54.7 | 62.8 | 77.9 | 100.5 |
| after rule 0 | 55.1 <small>(+2.3 / −1.9)</small> | 62.7 <small>(+2.3 / −2.4)</small> | 76.2 <small>(+2.3 / −4.0)</small> | 97.6 <small>(+3.9 / −6.8)</small> |
| after rule 1 | 55.1 <small>(+0.0 / −0.0)</small> | 62.7 <small>(+0.0 / −0.0)</small> | 76.2 <small>(+0.0 / −0.0)</small> | 97.6 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 62.0 <small>(+6.9 / −0.0)</small> | 68.7 <small>(+6.0 / −0.0)</small> | 82.7 <small>(+6.5 / −0.0)</small> | 103.4 <small>(+5.8 / −0.0)</small> |
| after rule 3 | 63.6 <small>(+0.0 / −0.7)</small> | 72.9 <small>(+0.0 / −0.7)</small> | 84.4 <small>(+0.0 / −1.4)</small> | 102.2 <small>(+0.0 / −2.4)</small> |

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
| 1990–2000 | 4.6 (50 %) | 2.7 (29 %) | 2.0 (22 %) | 9.3 | 0.9 | 0.0 |
| 2000–2010 | 4.3 (37 %) | 2.5 (22 %) | 4.7 (41 %) | 11.5 | 1.1 | 0.0 |
| 2010–2020 | 7.9 (44 %) | 4.4 (25 %) | 5.5 (31 %) | 17.9 | 1.8 | 0.0 |
| 1990–2020 | 11.7 (30 %) | 12.2 (32 %) | 14.7 (38 %) | 38.7 | 1.3 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/resistencia/","bounds":[[-27.856636,-59.269834],[-27.029888,-58.801143]],"anios":[1990,2000,2010,2020],"gisd":{"1990":54.916661,"2000":63.015427,"2010":78.229148,"2020":100.858325},"corr":{"1990":63.814642,"2000":73.179058,"2010":84.691011,"2020":102.626058},"flujos":{"1990":{"bb":45.632615,"road":6.684494,"rem":{"oc":0.000907,"on":1.765127,"ow":0.099648,"re":0.001812,"rx":0.732058},"add":{"cd":2.244571,"fa":2.303862,"rf":6.949099},"gisd":54.916661,"corr":63.814642},"2000":{"bb":52.605077,"road":7.49624,"rem":{"on":2.182008,"ow":0.13408,"rx":0.598021},"add":{"cd":4.234352,"fa":2.301143,"ma":0.500015,"rf":6.04223},"gisd":63.015427,"corr":73.179058},"2010":{"bb":63.739059,"road":9.454386,"rem":{"oc":0.000907,"on":3.688309,"ow":0.286313,"re":0.001813,"rx":1.058361},"add":{"cd":2.033197,"fa":2.284831,"ma":0.638778,"rf":6.540761},"gisd":78.229148,"corr":84.691011},"2020":{"bb":79.801054,"road":12.446871,"rem":{"oc":0.012693,"on":6.156672,"ow":0.476586,"re":0.00544,"rx":1.959009},"add":{"fa":2.259454,"ma":0.652923,"of":1.653651,"rf":5.812104},"gisd":100.858325,"corr":102.626058}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":4.624143,"ext":2.663686,"sal":2.040399,"amb":63.568209,"sac":0},"2000_2010":{"inf":4.27894,"ext":2.487068,"sal":4.701429,"amb":72.896438,"sac":0},"2010_2020":{"inf":7.918774,"ext":4.439513,"sal":5.507422,"amb":84.363875,"sac":0},"1990_2020":{"inf":11.719378,"ext":12.247562,"sal":14.694435,"amb":63.568209,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

