---
title: "Gran San Juan"
parent: "Agglomerations"
permalink: /reglas/san_juan/
---


# Gran San Juan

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
| GISD30 | 98.4 | 117.0 | 144.2 | 190.5 |
| corrected | 108.7 | 127.9 | 153.6 | 190.3 |
| difference | +10.3 | +10.8 | +9.4 | −0.2 |
| urban extent of the corrected layer | 113.6 | 130.9 | 160.0 | 212.2 |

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
| start (GISD30) | 98.0 | 116.7 | 143.7 | 189.8 |
| after rule 0 | 89.3 <small>(+0.5 / −9.3)</small> | 103.4 <small>(+0.5 / −13.7)</small> | 128.4 <small>(+3.0 / −18.3)</small> | 168.0 <small>(+8.1 / −29.9)</small> |
| after rule 1 | 89.3 <small>(+0.0 / −0.0)</small> | 103.4 <small>(+0.0 / −0.0)</small> | 128.4 <small>(+0.0 / −0.0)</small> | 167.9 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 109.1 <small>(+19.9 / −0.0)</small> | 125.1 <small>(+21.6 / −0.0)</small> | 150.3 <small>(+21.9 / −0.0)</small> | 189.5 <small>(+21.6 / −0.0)</small> |
| after rule 3 | 108.3 <small>(+0.0 / −2.8)</small> | 127.4 <small>(+0.0 / −2.9)</small> | 153.1 <small>(+0.0 / −4.0)</small> | 189.6 <small>(+0.0 / −5.1)</small> |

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
| 1990–2000 | 10.3 (54 %) | 2.4 (13 %) | 6.4 (33 %) | 19.1 | 1.9 | 0.0 |
| 2000–2010 | 10.8 (42 %) | 4.0 (16 %) | 10.9 (42 %) | 25.7 | 2.6 | 0.0 |
| 2010–2020 | 14.3 (39 %) | 7.3 (20 %) | 15.0 (41 %) | 36.5 | 3.7 | 0.0 |
| 1990–2020 | 22.1 (27 %) | 27.2 (33 %) | 32.1 (39 %) | 81.3 | 2.7 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/san_juan/","bounds":[[-32.157,-69.279085],[-30.551534,-68.153673]],"anios":[1990,2000,2010,2020],"gisd":{"1990":98.357625,"2000":117.03027,"2010":144.219704,"2020":190.460928},"corr":{"1990":108.680042,"2000":127.851873,"2010":153.633578,"2020":190.264188},"flujos":{"1990":{"bb":77.680027,"road":8.64267,"rem":{"oc":3.915957,"on":5.30689,"ow":0.054195,"re":0.009919,"rx":2.747967},"add":{"cd":1.93953,"fa":0.498178,"rf":19.919637},"gisd":98.357625,"corr":108.680042},"2000":{"bb":91.161822,"road":10.025833,"rem":{"oc":6.131309,"on":7.372237,"ow":0.069562,"re":0.006314,"rx":2.263192},"add":{"cd":2.115579,"fa":0.490071,"ma":2.342556,"rf":21.716013},"gisd":117.03027,"corr":127.851873},"2010":{"bb":112.471341,"road":11.244095,"rem":{"oc":7.883325,"on":10.061442,"ow":0.125691,"re":0.019837,"rx":2.413973},"add":{"cd":2.292086,"fa":2.985399,"ma":2.642567,"rf":21.99809},"gisd":144.219704,"corr":153.633578},"2020":{"bb":143.868237,"road":14.2262,"rem":{"oc":12.89905,"on":15.966039,"ow":0.314401,"re":0.027058,"rx":3.159943},"add":{"fa":2.95746,"ma":2.383328,"of":5.130324,"rf":21.698639},"gisd":190.460928,"corr":190.264188}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":10.310751,"ext":2.412046,"sal":6.390649,"amb":108.349254,"sac":0},"2000_2010":{"inf":10.779432,"ext":4.038753,"sal":10.885125,"amb":127.462701,"sac":0},"2010_2020":{"inf":14.264591,"ext":7.29859,"sal":14.955973,"amb":153.16601,"sac":0},"1990_2020":{"inf":22.0676,"ext":27.214708,"sal":32.053602,"amb":108.349254,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

