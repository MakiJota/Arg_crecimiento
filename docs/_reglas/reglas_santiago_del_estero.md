---
title: "Santiago del Estero - La Banda"
parent: "Agglomerations"
permalink: /reglas/santiago_del_estero/
---


# Santiago del Estero - La Banda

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
| GISD30 | 73.7 | 87.1 | 105.5 | 139.8 |
| corrected | 75.8 | 90.0 | 106.6 | 134.2 |
| difference | +2.0 | +2.9 | +1.1 | −5.6 |
| urban extent of the corrected layer | 75.0 | 87.9 | 106.5 | 137.3 |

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
| start (GISD30) | 73.5 | 86.8 | 105.1 | 139.3 |
| after rule 0 | 67.4 <small>(+0.5 / −6.5)</small> | 79.0 <small>(+0.7 / −8.4)</small> | 94.7 <small>(+0.7 / −11.1)</small> | 124.0 <small>(+2.6 / −17.9)</small> |
| after rule 1 | 67.4 <small>(+0.0 / −0.0)</small> | 79.0 <small>(+0.0 / −0.0)</small> | 94.7 <small>(+0.0 / −0.0)</small> | 124.0 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 74.3 <small>(+6.9 / −0.0)</small> | 87.2 <small>(+8.2 / −0.0)</small> | 103.0 <small>(+8.4 / −0.0)</small> | 131.3 <small>(+7.3 / −0.0)</small> |
| after rule 3 | 75.5 <small>(+0.0 / −2.1)</small> | 89.7 <small>(+0.0 / −2.1)</small> | 106.2 <small>(+0.0 / −2.3)</small> | 133.7 <small>(+0.0 / −2.9)</small> |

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
| 1990–2000 | 5.0 (35 %) | 5.7 (40 %) | 3.5 (24 %) | 14.2 | 1.4 | 0.0 |
| 2000–2010 | 4.6 (28 %) | 8.1 (49 %) | 3.8 (23 %) | 16.5 | 1.7 | 0.0 |
| 2010–2020 | 8.1 (29 %) | 9.0 (33 %) | 10.5 (38 %) | 27.5 | 2.7 | 0.0 |
| 1990–2020 | 11.3 (19 %) | 29.3 (50 %) | 17.6 (30 %) | 58.2 | 1.9 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/santiago_del_estero/","bounds":[[-28.223682,-64.664767],[-27.479588,-63.947551]],"anios":[1990,2000,2010,2020],"gisd":{"1990":73.747616,"2000":87.137915,"2010":105.539624,"2020":139.828382},"corr":{"1990":75.790373,"2000":90.043649,"2010":106.643368,"2020":134.214355},"flujos":{"1990":{"bb":55.290276,"road":9.793211,"rem":{"oc":0.01542,"on":6.513613,"ow":0.011783,"re":0.006342,"rx":2.116971},"add":{"cd":3.290039,"nc":0.51418,"rf":6.902667},"gisd":73.747616,"corr":75.790373},"2000":{"bb":66.019297,"road":11.113424,"rem":{"oc":0.030842,"on":8.275832,"ow":0.066186,"re":0.000905,"rx":1.631429},"add":{"cd":3.198575,"ma":0.790995,"nc":0.659289,"rf":8.262069},"gisd":87.137915,"corr":90.043649},"2010":{"bb":80.339108,"road":12.761267,"rem":{"oc":0.054431,"on":10.577242,"ow":0.242946,"re":0.000908,"rx":1.563723},"add":{"cd":3.06944,"ma":1.367976,"nc":0.719004,"rf":8.386574},"gisd":105.539624,"corr":106.643368},"2020":{"bb":101.966167,"road":18.890445,"rem":{"oc":0.177755,"on":16.377656,"ow":0.60179,"re":0.003634,"rx":1.810934},"add":{"cd":2.378143,"ma":1.029602,"nc":0.512578,"of":2.122648,"rf":7.314772},"gisd":139.828382,"corr":134.214355}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":5.029813,"ext":5.718477,"sal":3.450837,"amb":75.50226,"sac":0},"2000_2010":{"inf":4.613116,"ext":8.114922,"sal":3.808653,"amb":89.701387,"sac":0},"2010_2020":{"inf":8.055556,"ext":8.95246,"sal":10.458245,"amb":106.238078,"sac":0},"1990_2020":{"inf":11.316532,"ext":29.316977,"sal":17.568569,"amb":75.50226,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

