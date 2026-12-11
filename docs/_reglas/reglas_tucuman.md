---
title: "Gran Tucumán - Tafí Viejo"
parent: "Agglomerations"
permalink: /reglas/tucuman/
---


# Gran Tucumán - Tafí Viejo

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
| GISD30 | 102.6 | 123.7 | 167.5 | 230.2 |
| corrected | 143.1 | 171.7 | 200.4 | 258.1 |
| difference | +40.6 | +48.1 | +32.9 | +27.9 |
| urban extent of the corrected layer | 133.8 | 157.1 | 202.8 | 267.2 |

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
| start (GISD30) | 102.2 | 123.3 | 167.0 | 229.4 |
| after rule 0 | 100.6 <small>(+0.4 / −2.0)</small> | 121.3 <small>(+0.8 / −2.8)</small> | 162.0 <small>(+0.3 / −5.2)</small> | 228.3 <small>(+8.2 / −9.3)</small> |
| after rule 1 | 100.6 <small>(+0.0 / −0.0)</small> | 121.3 <small>(+0.0 / −0.0)</small> | 162.0 <small>(+0.0 / −0.0)</small> | 228.3 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 117.1 <small>(+16.5 / −0.0)</small> | 139.2 <small>(+17.9 / −0.0)</small> | 178.9 <small>(+17.0 / −0.0)</small> | 242.4 <small>(+14.1 / −0.0)</small> |
| after rule 3 | 142.7 <small>(+0.0 / −0.4)</small> | 171.2 <small>(+0.0 / −0.4)</small> | 199.7 <small>(+0.0 / −1.8)</small> | 257.2 <small>(+0.0 / −3.5)</small> |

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
| 1990–2000 | 8.2 (29 %) | 11.2 (39 %) | 9.1 (32 %) | 28.5 | 2.8 | 0.0 |
| 2000–2010 | 6.4 (22 %) | 8.0 (28 %) | 14.2 (50 %) | 28.5 | 2.9 | 0.0 |
| 2010–2020 | 17.7 (31 %) | 19.2 (33 %) | 20.7 (36 %) | 57.5 | 5.8 | 0.0 |
| 1990–2020 | 17.2 (15 %) | 54.4 (47 %) | 43.0 (38 %) | 114.5 | 3.8 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/tucuman/","bounds":[[-27.409687,-65.823477],[-26.477155,-64.777078]],"anios":[1990,2000,2010,2020],"gisd":{"1990":102.553551,"2000":123.6592,"2010":167.494499,"2020":230.236002},"corr":{"1990":143.136343,"2000":171.741314,"2010":200.367385,"2020":258.105455},"flujos":{"1990":{"bb":89.047887,"road":11.146336,"rem":{"oc":0.063239,"on":1.765392,"ow":0.088551,"re":0.006331,"rx":0.435814},"add":{"cd":25.97998,"nc":0.401184,"rf":16.560956},"gisd":102.553551,"corr":143.136343},"2000":{"bb":109.126071,"road":11.619765,"rem":{"oc":0.100375,"on":2.408036,"ow":0.110209,"re":0.001811,"rx":0.292934},"add":{"cd":31.943089,"ma":0.26901,"nc":0.791484,"rf":17.991897},"gisd":123.6592,"corr":171.741314},"2010":{"bb":144.804329,"road":16.475299,"rem":{"oc":0.274902,"on":4.533066,"ow":0.194202,"re":0.004509,"rx":1.20819},"add":{"cd":21.333382,"ma":0.463806,"nc":0.260717,"rf":17.029851},"gisd":167.494499,"corr":200.367385},"2020":{"bb":195.400759,"road":23.884189,"rem":{"oc":0.580639,"on":7.700963,"ow":0.267373,"re":0.011741,"rx":2.390337},"add":{"cd":15.505722,"ma":0.94023,"nc":0.06156,"of":8.171261,"rf":14.141734},"gisd":230.236002,"corr":258.105455}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":8.211499,"ext":11.203716,"sal":9.076186,"amb":142.567659,"sac":0},"2000_2010":{"inf":6.351755,"ext":8.009883,"sal":14.15086,"amb":171.05906,"sac":0},"2010_2020":{"inf":17.702274,"ext":19.156216,"sal":20.650407,"amb":199.571558,"sac":0},"1990_2020":{"inf":17.164878,"ext":54.351824,"sal":42.996094,"amb":142.567659,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

