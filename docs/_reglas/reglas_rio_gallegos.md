---
title: "Río Gallegos"
parent: "Agglomerations"
permalink: /reglas/rio_gallegos/
---


# Río Gallegos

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
| GISD30 | 13.6 | 16.1 | 20.2 | 28.0 |
| corrected | 16.2 | 18.3 | 21.6 | 30.4 |
| difference | +2.7 | +2.2 | +1.4 | +2.4 |
| urban extent of the corrected layer | 19.7 | 21.5 | 24.6 | 36.2 |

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
| start (GISD30) | 13.7 | 16.2 | 20.3 | 28.1 |
| after rule 0 | 15.4 <small>(+3.2 / −1.4)</small> | 17.2 <small>(+3.2 / −2.1)</small> | 20.7 <small>(+3.1 / −2.7)</small> | 28.6 <small>(+3.9 / −3.4)</small> |
| after rule 1 | 15.4 <small>(+0.0 / −0.0)</small> | 17.2 <small>(+0.0 / −0.0)</small> | 20.7 <small>(+0.0 / −0.0)</small> | 28.6 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 16.6 <small>(+1.2 / −0.0)</small> | 18.4 <small>(+1.2 / −0.0)</small> | 22.0 <small>(+1.2 / −0.0)</small> | 31.0 <small>(+2.4 / −0.0)</small> |
| after rule 3 | 16.3 <small>(+0.0 / −0.3)</small> | 18.4 <small>(+0.0 / −0.0)</small> | 21.7 <small>(+0.0 / −0.3)</small> | 30.5 <small>(+0.0 / −0.5)</small> |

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
| 1990–2000 | 1.1 (52 %) | 0.4 (18 %) | 0.6 (30 %) | 2.2 | 0.2 | 0.1 |
| 2000–2010 | 1.8 (51 %) | 1.0 (29 %) | 0.7 (20 %) | 3.6 | 0.4 | 0.3 |
| 2010–2020 | 1.7 (19 %) | 1.5 (16 %) | 5.7 (64 %) | 8.9 | 0.9 | 0.1 |
| 1990–2020 | 2.6 (18 %) | 5.2 (36 %) | 6.5 (45 %) | 14.3 | 0.5 | 0.1 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/rio_gallegos/","bounds":[[-52.419726,-70.025885],[-51.559539,-68.30796]],"anios":[1990,2000,2010,2020],"gisd":{"1990":13.561424,"2000":16.061864,"2010":20.221341,"2020":27.989411},"corr":{"1990":16.24847,"2000":18.288791,"2010":21.615916,"2020":30.43362},"flujos":{"1990":{"bb":10.733919,"road":1.165708,"rem":{"oc":0.015526,"on":0.62351,"ow":0.769613,"re":0.001827,"rx":0.251321},"add":{"fa":3.186916,"rf":1.161928},"gisd":13.561424,"corr":16.24847},"2000":{"bb":12.471422,"road":1.476043,"rem":{"oc":0.015526,"on":1.012321,"ow":1.067367,"rx":0.019185},"add":{"fa":3.153093,"rf":1.188233},"gisd":16.061864,"corr":18.288791},"2010":{"bb":15.520196,"road":1.75796,"rem":{"oc":0.031052,"on":1.345508,"ow":1.265408,"re":0.001828,"rx":0.299389},"add":{"fa":3.126583,"rf":1.211177},"gisd":20.221341,"corr":21.615916},"2020":{"bb":21.186036,"road":2.98113,"rem":{"oc":0.039272,"on":1.648543,"ow":1.651673,"re":0.000913,"rx":0.481844},"add":{"fa":3.101948,"of":0.777171,"rf":2.387334},"gisd":27.989411,"corr":30.43362}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":1.117755,"ext":0.389518,"sal":0.64786,"amb":16.161663,"sac":0.111674},"2000_2010":{"inf":1.823139,"ext":1.045398,"sal":0.733028,"amb":18.047446,"sac":0.26935},"2010_2020":{"inf":1.717094,"ext":1.460949,"sal":5.748322,"amb":21.553873,"sac":0.095139},"1990_2020":{"inf":2.62246,"ext":5.194893,"sal":6.460005,"amb":16.20288,"sac":0.070457}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

