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
| GISD30 | 198.3 | 224.4 | 315.4 | 437.7 |
| corrected | 231.6 | 259.7 | 345.4 | 466.7 |
| difference | +33.3 | +35.3 | +29.9 | +29.0 |
| urban extent of the corrected layer | 278.4 | 304.6 | 409.0 | 561.1 |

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
| start (GISD30) | 197.6 | 223.6 | 314.3 | 436.2 |
| after rule 0 | 209.7 <small>(+17.4 / −5.2)</small> | 234.9 <small>(+17.8 / −6.5)</small> | 321.3 <small>(+18.1 / −11.1)</small> | 443.5 <small>(+30.8 / −23.5)</small> |
| after rule 1 | 209.7 <small>(+0.0 / −0.0)</small> | 234.9 <small>(+0.0 / −0.0)</small> | 321.3 <small>(+0.0 / −0.0)</small> | 443.5 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 232.1 <small>(+22.4 / −0.0)</small> | 260.4 <small>(+25.5 / −0.0)</small> | 349.7 <small>(+28.5 / −0.0)</small> | 475.1 <small>(+31.6 / −0.0)</small> |
| after rule 3 | 230.7 <small>(+0.0 / −1.4)</small> | 258.7 <small>(+0.0 / −1.7)</small> | 344.1 <small>(+0.0 / −5.7)</small> | 465.0 <small>(+0.0 / −10.1)</small> |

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
| 1990–2000 | 18.0 (58 %) | 4.7 (15 %) | 8.6 (28 %) | 31.3 | 3.1 | 3.3 |
| 2000–2010 | 31.6 (36 %) | 19.0 (22 %) | 37.1 (42 %) | 87.7 | 8.8 | 2.3 |
| 2010–2020 | 47.8 (38 %) | 27.9 (22 %) | 48.8 (39 %) | 124.5 | 12.4 | 3.5 |
| 1990–2020 | 51.1 (22 %) | 91.5 (39 %) | 93.1 (40 %) | 235.8 | 7.9 | 1.4 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/cordoba/","bounds":[[-32.032715,-64.824973],[-30.73867,-63.766788]],"anios":[1990,2000,2010,2020],"gisd":{"1990":198.285987,"2000":224.449181,"2010":315.426133,"2020":437.745315},"corr":{"1990":231.599401,"2000":259.715989,"2010":345.358623,"2020":466.721037},"flujos":{"1990":{"bb":174.898349,"road":16.734688,"rem":{"oc":0.061415,"on":4.449497,"ow":0.736706,"re":0.019938,"rx":1.385395},"add":{"fa":17.448957,"rf":22.517408},"gisd":198.285987,"corr":231.599401},"2000":{"bb":196.186932,"road":20.01985,"rem":{"oc":0.087642,"on":5.49541,"ow":0.953386,"re":0.015398,"rx":1.690562},"add":{"fa":17.919502,"rf":25.589705},"gisd":224.449181,"corr":259.715989},"2010":{"bb":266.661767,"road":31.908234,"rem":{"oc":0.186412,"on":9.230792,"ow":1.743931,"re":0.022655,"rx":5.672342},"add":{"fa":18.186137,"rf":28.602485},"gisd":315.426133,"corr":345.358623},"2020":{"bb":355.032772,"road":48.953403,"rem":{"oc":0.610773,"on":20.215832,"ow":2.774042,"re":0.040665,"rx":10.117828},"add":{"fa":17.952892,"of":12.982576,"rf":31.799394},"gisd":437.745315,"corr":466.721037}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":18.037796,"ext":4.650717,"sal":8.626925,"amb":227.601489,"sac":3.285392},"2000_2010":{"inf":31.612366,"ext":18.958817,"sal":37.102101,"amb":256.622234,"sac":2.294692},"2010_2020":{"inf":47.77981,"ext":27.894892,"sal":48.790977,"amb":340.818375,"sac":3.477142},"1990_2020":{"inf":51.125969,"ext":91.514103,"sal":93.143437,"amb":229.500546,"sac":1.386335}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

