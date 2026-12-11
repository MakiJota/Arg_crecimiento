---
title: "Gran Córdoba"
parent: "Agglomerations"
permalink: /reglas/cordoba/
---


# Gran Córdoba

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
| GISD30 | 198.3 | 224.5 | 315.4 | 438.0 |
| corrected | 257.7 | 295.5 | 362.9 | 474.1 |
| difference | +59.4 | +71.0 | +47.4 | +36.1 |
| urban extent of the corrected layer | 278.3 | 304.9 | 409.5 | 562.9 |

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
| start (GISD30) | 197.5 | 223.6 | 314.2 | 436.3 |
| after rule 0 | 210.1 <small>(+17.5 / −4.9)</small> | 235.5 <small>(+17.9 / −6.0)</small> | 322.4 <small>(+18.2 / −10.0)</small> | 445.8 <small>(+31.1 / −21.7)</small> |
| after rule 1 | 210.1 <small>(+0.0 / −0.0)</small> | 235.5 <small>(+0.0 / −0.0)</small> | 322.4 <small>(+0.0 / −0.0)</small> | 445.7 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 232.4 <small>(+22.3 / −0.0)</small> | 260.9 <small>(+25.4 / −0.0)</small> | 350.8 <small>(+28.4 / −0.0)</small> | 477.6 <small>(+31.8 / −0.0)</small> |
| after rule 3 | 256.7 <small>(+0.0 / −1.4)</small> | 294.3 <small>(+0.0 / −1.8)</small> | 361.4 <small>(+0.0 / −5.7)</small> | 472.2 <small>(+0.0 / −10.4)</small> |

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
| 1990–2000 | 14.6 (39 %) | 9.3 (25 %) | 13.8 (37 %) | 37.7 | 3.8 | 0.0 |
| 2000–2010 | 15.2 (23 %) | 12.5 (19 %) | 39.5 (59 %) | 67.2 | 6.7 | 0.0 |
| 2010–2020 | 37.1 (33 %) | 25.2 (23 %) | 48.6 (44 %) | 110.9 | 11.1 | 0.0 |
| 1990–2020 | 35.2 (16 %) | 85.5 (40 %) | 95.0 (44 %) | 215.7 | 7.2 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/cordoba/","bounds":[[-32.033469,-64.824981],[-30.738277,-63.683724]],"anios":[1990,2000,2010,2020],"gisd":{"1990":198.288306,"2000":224.461553,"2010":315.445632,"2020":438.008176},"corr":{"1990":257.719,"2000":295.495073,"2010":362.859256,"2020":474.078507},"flujos":{"1990":{"bb":175.243082,"road":16.75633,"rem":{"oc":0.058695,"on":4.448999,"ow":0.329263,"re":0.017219,"rx":1.434718},"add":{"cd":25.813177,"fa":17.551238,"rf":22.355173},"gisd":198.288306,"corr":257.719},"2000":{"bb":196.726912,"road":20.248404,"rem":{"oc":0.080404,"on":5.346534,"ow":0.383542,"re":0.010867,"rx":1.66489},"add":{"cd":33.900154,"fa":18.02163,"ma":1.070083,"rf":25.52789},"gisd":224.461553,"corr":295.495073},"2010":{"bb":268.893792,"road":32.309955,"rem":{"oc":0.13115,"on":8.988722,"ow":0.5708,"re":0.02356,"rx":4.527655},"add":{"cd":13.436544,"fa":18.275571,"ma":1.403416,"rf":28.539978},"gisd":315.445632,"corr":362.859256},"2020":{"bb":358.404271,"road":49.720149,"rem":{"oc":0.547388,"on":19.92276,"ow":0.923081,"re":0.026239,"rx":8.464287},"add":{"fa":18.041485,"ma":2.702193,"of":13.211634,"rf":31.998775},"gisd":438.008176,"corr":474.078507}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":14.639486,"ext":9.252338,"sal":13.767856,"amb":256.926004,"sac":0},"2000_2010":{"inf":15.161377,"ext":12.510434,"sal":39.484731,"amb":294.585683,"sac":0},"2010_2020":{"inf":37.091064,"ext":25.207852,"sal":48.577719,"amb":361.742225,"sac":0},"1990_2020":{"inf":35.18976,"ext":85.509749,"sal":94.993347,"amb":256.926004,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

