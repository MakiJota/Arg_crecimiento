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
| corrected | 30.3 | 40.0 | 47.0 | 63.7 |
| difference | +3.6 | +5.0 | +3.0 | +4.1 |
| urban extent of the corrected layer | 34.5 | 44.7 | 55.1 | 75.9 |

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
| after rule 0 | 26.8 <small>(+0.8 / −0.5)</small> | 34.8 <small>(+0.8 / −0.9)</small> | 42.6 <small>(+0.7 / −2.0)</small> | 57.5 <small>(+1.6 / −3.4)</small> |
| after rule 1 | 26.8 <small>(+0.0 / −0.0)</small> | 34.8 <small>(+0.0 / −0.0)</small> | 42.6 <small>(+0.0 / −0.0)</small> | 57.5 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 29.2 <small>(+2.4 / −0.0)</small> | 38.0 <small>(+3.2 / −0.0)</small> | 45.9 <small>(+3.3 / −0.0)</small> | 63.8 <small>(+6.2 / −0.0)</small> |
| after rule 3 | 30.2 <small>(+0.0 / −0.2)</small> | 39.8 <small>(+0.0 / −0.2)</small> | 46.8 <small>(+0.0 / −0.5)</small> | 63.4 <small>(+0.0 / −0.8)</small> |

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
| 1990–2000 | 3.7 (38 %) | 4.3 (45 %) | 1.6 (17 %) | 9.6 | 1.0 | 0.0 |
| 2000–2010 | 2.7 (38 %) | 1.2 (17 %) | 3.2 (45 %) | 7.0 | 0.7 | 0.0 |
| 2010–2020 | 5.9 (36 %) | 8.0 (48 %) | 2.7 (16 %) | 16.6 | 1.7 | 0.0 |
| 1990–2020 | 6.4 (19 %) | 19.5 (59 %) | 7.3 (22 %) | 33.2 | 1.1 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/formosa/","bounds":[[-26.405015,-58.674341],[-25.726456,-57.811032]],"anios":[1990,2000,2010,2020],"gisd":{"1990":26.679593,"2000":35.029148,"2010":44.041768,"2020":59.610163},"corr":{"1990":30.320158,"2000":39.99034,"2010":47.018586,"2020":63.662407},"flujos":{"1990":{"bb":22.005633,"road":3.915561,"rem":{"on":0.534778,"ow":0.002707,"rx":0.220913},"add":{"cd":1.189912,"fa":0.771324,"rf":2.437728},"gisd":26.679593,"corr":30.320158},"2000":{"bb":29.559738,"road":4.46385,"rem":{"on":0.858598,"ow":0.01353,"re":0.002705,"rx":0.130727},"add":{"cd":1.952993,"fa":0.772226,"ma":0.036079,"rf":3.205454},"gisd":35.029148,"corr":39.99034},"2010":{"bb":35.896694,"road":5.879366,"rem":{"oc":0.004521,"on":1.840044,"ow":0.094728,"re":0.002707,"rx":0.323709},"add":{"cd":1.053813,"fa":0.744286,"ma":0.142449,"rf":3.301978},"gisd":44.041768,"corr":47.018586},"2020":{"bb":48.241538,"road":7.413597,"rem":{"oc":0.012668,"on":3.209925,"ow":0.12178,"re":0.00541,"rx":0.605245},"add":{"fa":0.742484,"ma":0.146987,"of":0.845037,"rf":6.272765},"gisd":59.610163,"corr":63.662407}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":3.701326,"ext":4.286438,"sal":1.642738,"amb":30.195813,"sac":0},"2000_2010":{"inf":2.663076,"ext":1.166914,"sal":3.169427,"amb":39.826316,"sac":0},"2010_2020":{"inf":5.901112,"ext":8.020688,"sal":2.653779,"amb":46.825732,"sac":0},"1990_2020":{"inf":6.393396,"ext":19.536344,"sal":7.275758,"amb":30.195813,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

