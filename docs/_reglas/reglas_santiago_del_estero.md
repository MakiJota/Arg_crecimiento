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
| corrected | 73.9 | 86.7 | 102.3 | 130.3 |
| difference | +0.2 | −0.4 | −3.2 | −9.5 |
| urban extent of the corrected layer | 77.1 | 89.6 | 108.3 | 139.5 |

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
| after rule 0 | 68.5 <small>(+1.6 / −6.5)</small> | 79.9 <small>(+1.5 / −8.4)</small> | 95.5 <small>(+1.5 / −11.1)</small> | 125.0 <small>(+3.6 / −17.9)</small> |
| after rule 1 | 68.5 <small>(+0.0 / −0.0)</small> | 79.9 <small>(+0.0 / −0.0)</small> | 95.5 <small>(+0.0 / −0.0)</small> | 125.0 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 75.8 <small>(+7.3 / −0.0)</small> | 88.4 <small>(+8.5 / −0.0)</small> | 104.2 <small>(+8.7 / −0.0)</small> | 132.6 <small>(+7.6 / −0.0)</small> |
| after rule 3 | 73.6 <small>(+0.0 / −2.1)</small> | 86.4 <small>(+0.0 / −2.0)</small> | 101.9 <small>(+0.0 / −2.3)</small> | 129.8 <small>(+0.0 / −2.8)</small> |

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
| 1990–2000 | 5.7 (40 %) | 4.9 (35 %) | 3.4 (24 %) | 14.0 | 1.4 | 1.2 |
| 2000–2010 | 5.6 (33 %) | 7.3 (43 %) | 4.0 (24 %) | 17.0 | 1.7 | 1.5 |
| 2010–2020 | 10.6 (36 %) | 8.5 (29 %) | 10.6 (36 %) | 29.8 | 3.0 | 1.9 |
| 1990–2020 | 11.8 (21 %) | 28.4 (49 %) | 17.3 (30 %) | 57.5 | 1.9 | 1.4 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/santiago_del_estero/","bounds":[[-28.223682,-64.664767],[-27.479588,-63.947551]],"anios":[1990,2000,2010,2020],"gisd":{"1990":73.747616,"2000":87.137915,"2010":105.539624,"2020":139.828382},"corr":{"1990":73.901436,"2000":86.740767,"2010":102.296128,"2020":130.296793},"flujos":{"1990":{"bb":55.243993,"road":9.793211,"rem":{"oc":0.01542,"on":6.529923,"ow":0.011783,"re":0.010869,"rx":2.142417},"add":{"fa":1.582102,"rf":7.28213},"gisd":73.747616,"corr":73.901436},"2000":{"bb":65.512513,"road":11.113424,"rem":{"oc":0.030842,"on":8.361011,"ow":0.073431,"re":0.002716,"rx":2.043978},"add":{"fa":1.555821,"rf":8.559009},"gisd":87.137915,"corr":86.740767},"2010":{"bb":79.277306,"road":12.761267,"rem":{"oc":0.054431,"on":10.839113,"ow":0.269213,"re":0.005438,"rx":2.332855},"add":{"fa":1.545835,"rf":8.71172},"gisd":105.539624,"corr":102.296128},"2020":{"bb":100.180021,"road":18.890445,"rem":{"oc":0.184119,"on":16.98851,"ow":0.761228,"re":0.009069,"rx":2.814989},"add":{"fa":1.503239,"of":2.122648,"rf":7.600441},"gisd":139.828382,"corr":130.296793}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":5.682553,"ext":4.940944,"sal":3.409365,"amb":72.378221,"sac":1.24229},"2000_2010":{"inf":5.621974,"ext":7.323376,"sal":4.033413,"amb":84.92861,"sac":1.482473},"2010_2020":{"inf":10.631471,"ext":8.535175,"sal":10.596294,"amb":100.038747,"sac":1.868626},"1990_2020":{"inf":11.813936,"ext":28.419739,"sal":17.300124,"amb":72.267888,"sac":1.352623}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

