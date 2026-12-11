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
| corrected | 92.9 | 113.8 | 139.1 | 179.7 |
| difference | −6.5 | −17.9 | −35.3 | −46.1 |
| urban extent of the corrected layer | 103.2 | 122.9 | 156.3 | 216.5 |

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
| after rule 0 | 87.8 <small>(+0.3 / −11.5)</small> | 111.7 <small>(+0.3 / −19.8)</small> | 141.5 <small>(+0.1 / −32.5)</small> | 184.1 <small>(+4.9 / −45.8)</small> |
| after rule 1 | 87.8 <small>(+0.0 / −0.0)</small> | 111.7 <small>(+0.0 / −0.0)</small> | 141.5 <small>(+0.0 / −0.0)</small> | 184.0 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 95.6 <small>(+7.8 / −0.0)</small> | 118.2 <small>(+6.5 / −0.0)</small> | 149.4 <small>(+7.9 / −0.0)</small> | 192.9 <small>(+8.9 / −0.0)</small> |
| after rule 3 | 92.6 <small>(+0.0 / −5.6)</small> | 113.4 <small>(+0.0 / −9.8)</small> | 138.7 <small>(+0.0 / −15.1)</small> | 179.1 <small>(+0.0 / −20.0)</small> |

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
| 1990–2000 | 7.4 (35 %) | 3.8 (18 %) | 9.7 (46 %) | 20.9 | 2.1 | 0.0 |
| 2000–2010 | 10.0 (39 %) | 3.4 (14 %) | 11.9 (47 %) | 25.3 | 2.5 | 0.0 |
| 2010–2020 | 15.1 (37 %) | 10.3 (25 %) | 15.0 (37 %) | 40.5 | 4.0 | 0.0 |
| 1990–2020 | 18.1 (21 %) | 35.2 (41 %) | 33.3 (38 %) | 86.7 | 2.9 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/neuquen/","bounds":[[-40.351565,-69.452109],[-38.325977,-67.285369]],"anios":[1990,2000,2010,2020],"gisd":{"1990":99.381811,"2000":131.623525,"2010":174.4839,"2020":225.776949},"corr":{"1990":92.865693,"2000":113.757798,"2010":139.138034,"2020":179.659012},"flujos":{"1990":{"bb":69.507783,"road":12.738185,"rem":{"oc":2.575976,"on":8.870679,"ow":0.080398,"re":0.020087,"rx":5.588703},"add":{"cd":2.512332,"nc":0.254868,"rf":7.852525},"gisd":99.381811,"corr":92.865693},"2000":{"bb":86.155507,"road":17.341594,"rem":{"oc":4.175082,"on":15.424549,"ow":0.136214,"re":0.010061,"rx":8.380518},"add":{"cd":2.140984,"ma":1.276551,"nc":0.344399,"rf":6.498762},"gisd":131.623525,"corr":113.757798},"2010":{"bb":107.019752,"road":21.982802,"rem":{"oc":6.546929,"on":25.660025,"ow":0.213798,"re":0.012785,"rx":13.04781},"add":{"cd":1.228604,"ma":0.882377,"nc":0.051154,"rf":7.973345},"gisd":174.4839,"corr":139.138034},"2020":{"bb":136.277515,"road":27.334178,"rem":{"oc":9.400451,"on":35.911893,"ow":0.299719,"re":0.024712,"rx":16.52848},"add":{"cd":1.59308,"ma":0.654672,"nc":0.007305,"of":4.889431,"rf":8.90283},"gisd":225.776949,"corr":179.659012}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":7.383906,"ext":3.818058,"sal":9.660311,"amb":92.733469,"sac":0},"2000_2010":{"inf":9.962194,"ext":3.434566,"sal":11.947302,"amb":113.595744,"sac":0},"2010_2020":{"inf":15.119458,"ext":10.303084,"sal":15.040634,"amb":138.939806,"sac":0},"1990_2020":{"inf":18.139551,"ext":35.199901,"sal":33.330059,"amb":92.733469,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

