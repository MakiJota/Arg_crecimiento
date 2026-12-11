---
title: "Formosa"
parent: "Agglomerations"
permalink: /reglas/formosa/
---


# Formosa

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
| GISD30 | 26.7 | 35.0 | 44.0 | 59.6 |
| corrected | 29.7 | 39.8 | 47.2 | 64.5 |
| difference | +3.0 | +4.7 | +3.1 | +4.9 |
| urban extent of the corrected layer | 32.5 | 42.8 | 53.4 | 74.6 |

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
| start (GISD30) | 26.5 | 34.9 | 43.9 | 59.3 |
| after rule 0 | 26.3 <small>(+0.3 / −0.5)</small> | 34.1 <small>(+0.1 / −0.9)</small> | 41.9 <small>(+0.0 / −2.0)</small> | 56.8 <small>(+0.8 / −3.4)</small> |
| after rule 1 | 26.3 <small>(+0.0 / −0.0)</small> | 34.0 <small>(+0.0 / −0.0)</small> | 41.9 <small>(+0.0 / −0.0)</small> | 56.8 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 28.4 <small>(+2.1 / −0.0)</small> | 37.0 <small>(+3.0 / −0.0)</small> | 45.1 <small>(+3.2 / −0.0)</small> | 63.0 <small>(+6.2 / −0.0)</small> |
| after rule 3 | 29.5 <small>(+0.0 / −0.3)</small> | 39.6 <small>(+0.0 / −0.2)</small> | 47.0 <small>(+0.0 / −0.5)</small> | 64.2 <small>(+0.0 / −0.9)</small> |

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
| 1990–2000 | 3.7 (37 %) | 4.5 (45 %) | 1.8 (18 %) | 10.0 | 1.0 | 0.0 |
| 2000–2010 | 2.8 (37 %) | 1.4 (18 %) | 3.3 (44 %) | 7.4 | 0.7 | 0.0 |
| 2010–2020 | 5.9 (34 %) | 8.6 (50 %) | 2.7 (16 %) | 17.2 | 1.7 | 0.0 |
| 1990–2020 | 6.0 (17 %) | 21.2 (61 %) | 7.4 (21 %) | 34.6 | 1.2 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/formosa/","bounds":[[-26.405015,-58.674341],[-25.726456,-57.811032]],"anios":[1990,2000,2010,2020],"gisd":{"1990":26.679593,"2000":35.029148,"2010":44.041768,"2020":59.610163},"corr":{"1990":29.683411,"2000":39.761196,"2010":47.172223,"2020":64.464815},"flujos":{"1990":{"bb":21.933541,"road":3.915561,"rem":{"on":0.534778,"ow":0.002707,"rx":0.293005},"add":{"cd":1.449752,"nc":0.270528,"rf":2.114027},"gisd":26.679593,"corr":29.683411},"2000":{"bb":29.508365,"road":4.46385,"rem":{"on":0.854991,"ow":0.011727,"re":0.002705,"rx":0.187509},"add":{"cd":2.708008,"ma":0.037882,"nc":0.057708,"rf":2.985383},"gisd":35.029148,"corr":39.761196},"2010":{"bb":35.830906,"road":5.879366,"rem":{"oc":0.004521,"on":1.858068,"ow":0.089318,"re":0.000902,"rx":0.378688},"add":{"cd":2.051737,"ma":0.163182,"nc":0.019837,"rf":3.227195},"gisd":44.041768,"corr":47.172223},"2020":{"bb":48.221723,"road":7.413597,"rem":{"oc":0.012668,"on":3.220734,"ow":0.111862,"re":0.003605,"rx":0.625974},"add":{"cd":1.65204,"ma":0.147881,"nc":0.000902,"of":0.845037,"rf":6.183635},"gisd":59.610163,"corr":64.464815}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":3.66809,"ext":4.535284,"sal":1.83306,"amb":29.561669,"sac":0},"2000_2010":{"inf":2.757469,"ext":1.353769,"sal":3.269385,"amb":39.598102,"sac":0},"2010_2020":{"inf":5.90948,"ext":8.613568,"sal":2.698637,"amb":46.978726,"sac":0},"1990_2020":{"inf":6.047878,"ext":21.184581,"sal":7.406283,"amb":29.561669,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

