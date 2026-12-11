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
| corrected | 63.3 | 73.4 | 85.3 | 104.2 |
| difference | +8.4 | +10.4 | +7.0 | +3.4 |
| urban extent of the corrected layer | 72.4 | 80.7 | 94.9 | 118.4 |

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
| after rule 0 | 53.3 <small>(+0.4 / −1.9)</small> | 60.8 <small>(+0.4 / −2.4)</small> | 74.0 <small>(+0.1 / −4.0)</small> | 95.4 <small>(+1.7 / −6.8)</small> |
| after rule 1 | 53.2 <small>(+0.0 / −0.0)</small> | 60.8 <small>(+0.0 / −0.0)</small> | 74.0 <small>(+0.0 / −0.0)</small> | 95.4 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 59.7 <small>(+6.4 / −0.0)</small> | 66.8 <small>(+6.0 / −0.0)</small> | 80.4 <small>(+6.4 / −0.0)</small> | 101.1 <small>(+5.8 / −0.0)</small> |
| after rule 3 | 63.1 <small>(+0.0 / −0.6)</small> | 73.1 <small>(+0.0 / −0.7)</small> | 85.0 <small>(+0.0 / −1.3)</small> | 103.8 <small>(+0.0 / −2.4)</small> |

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
| 1990–2000 | 5.0 (50 %) | 3.0 (30 %) | 2.0 (20 %) | 10.0 | 1.0 | 0.0 |
| 2000–2010 | 4.5 (38 %) | 2.6 (22 %) | 4.7 (40 %) | 11.8 | 1.2 | 0.0 |
| 2010–2020 | 8.2 (44 %) | 5.2 (28 %) | 5.5 (29 %) | 18.9 | 1.9 | 0.0 |
| 1990–2020 | 12.4 (30 %) | 13.6 (33 %) | 14.7 (36 %) | 40.7 | 1.4 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/resistencia/","bounds":[[-27.856636,-59.269834],[-27.029888,-58.801143]],"anios":[1990,2000,2010,2020],"gisd":{"1990":54.916661,"2000":63.015427,"2010":78.229148,"2020":100.858325},"corr":{"1990":63.315905,"2000":73.37909,"2010":85.27321,"2020":104.223226},"flujos":{"1990":{"bb":45.765811,"road":6.684494,"rem":{"oc":0.000907,"on":1.765127,"ow":0.067938,"re":0.001812,"rx":0.630572},"add":{"cd":3.985331,"nc":0.419534,"rf":6.460735},"gisd":54.916661,"corr":63.315905},"2000":{"bb":52.777227,"road":7.49624,"rem":{"on":2.181102,"ow":0.05979,"re":0.000906,"rx":0.500161},"add":{"cd":6.282509,"ma":0.409378,"nc":0.411368,"rf":6.002369},"gisd":63.015427,"corr":73.37909},"2010":{"bb":64.000923,"road":9.454386,"rem":{"oc":0.000907,"on":3.696466,"ow":0.134991,"re":0.001813,"rx":0.939663},"add":{"cd":4.632013,"ma":0.647829,"nc":0.064325,"rf":6.473733},"gisd":78.229148,"corr":85.27321},"2020":{"bb":80.13814,"road":12.446871,"rem":{"oc":0.012693,"on":6.171166,"ow":0.232832,"re":0.00544,"rx":1.851183},"add":{"cd":3.486001,"ma":0.68646,"nc":0.010872,"of":1.653651,"rf":5.801232},"gisd":100.858325,"corr":104.223226}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":4.978903,"ext":3.021249,"sal":2.024148,"amb":63.071402,"sac":0},"2000_2010":{"inf":4.536138,"ext":2.576354,"sal":4.735628,"amb":73.095701,"sac":0},"2010_2020":{"inf":8.217816,"ext":5.20221,"sal":5.456724,"amb":84.943821,"sac":0},"1990_2020":{"inf":12.353909,"ext":13.649304,"sal":14.745955,"amb":63.071402,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

