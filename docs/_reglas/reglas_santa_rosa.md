---
title: "Santa Rosa - Toay"
parent: "Agglomerations"
permalink: /reglas/santa_rosa/
---


# Santa Rosa - Toay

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
| GISD30 | 16.6 | 22.8 | 31.4 | 41.0 |
| corrected | 21.3 | 28.4 | 36.0 | 44.5 |
| difference | +4.7 | +5.6 | +4.6 | +3.5 |
| urban extent of the corrected layer | 24.9 | 30.9 | 41.6 | 52.5 |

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
| start (GISD30) | 16.6 | 22.8 | 31.3 | 40.9 |
| after rule 0 | 18.4 <small>(+2.2 / −0.3)</small> | 24.5 <small>(+2.5 / −0.7)</small> | 32.3 <small>(+2.5 / −1.4)</small> | 42.0 <small>(+3.6 / −2.5)</small> |
| after rule 1 | 18.4 <small>(+0.0 / −0.0)</small> | 24.5 <small>(+0.0 / −0.0)</small> | 32.3 <small>(+0.0 / −0.0)</small> | 42.0 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 21.3 <small>(+2.9 / −0.0)</small> | 27.4 <small>(+2.9 / −0.0)</small> | 35.7 <small>(+3.4 / −0.0)</small> | 45.0 <small>(+3.0 / −0.0)</small> |
| after rule 3 | 21.2 <small>(+0.0 / −0.2)</small> | 28.3 <small>(+0.0 / −0.4)</small> | 35.9 <small>(+0.0 / −0.7)</small> | 44.4 <small>(+0.0 / −1.1)</small> |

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
| 1990–2000 | 2.6 (37 %) | 2.6 (37 %) | 1.9 (27 %) | 7.1 | 0.7 | 0.0 |
| 2000–2010 | 3.0 (39 %) | 2.6 (34 %) | 2.1 (27 %) | 7.6 | 0.8 | 0.0 |
| 2010–2020 | 3.4 (40 %) | 4.0 (47 %) | 1.0 (12 %) | 8.4 | 0.8 | 0.0 |
| 1990–2020 | 4.3 (19 %) | 16.6 (72 %) | 2.2 (9 %) | 23.2 | 0.8 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/santa_rosa/","bounds":[[-36.832124,-64.541256],[-36.37303,-64.023846]],"anios":[1990,2000,2010,2020],"gisd":{"1990":16.604171,"2000":22.809495,"2010":31.392378,"2020":40.996887},"corr":{"1990":21.269627,"2000":28.379227,"2010":36.028557,"2020":44.466978},"flujos":{"1990":{"bb":14.823946,"road":1.219241,"rem":{"oc":0.061312,"on":0.273256,"ow":0.01173,"re":0.005416,"rx":0.209271},"add":{"cd":0.101015,"fa":2.2124,"rf":2.913025},"gisd":16.604171,"corr":21.269627},"2000":{"bb":19.822742,"road":1.930646,"rem":{"oc":0.117216,"on":0.556466,"ow":0.022557,"rx":0.359867},"add":{"cd":0.99936,"fa":2.493207,"ma":0.239108,"rf":2.894164},"gisd":22.809495,"corr":28.379227},"2010":{"bb":26.467358,"road":2.912708,"rem":{"oc":0.291249,"on":1.060724,"ow":0.053231,"re":0.001806,"rx":0.605303},"add":{"cd":0.695867,"fa":2.462509,"ma":0.081108,"rf":3.409006},"gisd":31.392378,"corr":36.028557},"2020":{"bb":33.946618,"road":3.817183,"rem":{"oc":0.528362,"on":1.763178,"ow":0.084809,"re":0.004507,"rx":0.85223},"add":{"fa":2.446257,"ma":0.150635,"of":1.128351,"rf":2.977934},"gisd":40.996887,"corr":44.466978}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":2.611889,"ext":2.595272,"sal":1.888627,"amb":21.228265,"sac":0},"2000_2010":{"inf":2.987211,"ext":2.583862,"sal":2.063394,"amb":28.324054,"sac":0},"2010_2020":{"inf":3.403423,"ext":3.987609,"sal":1.031027,"amb":35.958521,"sac":0},"1990_2020":{"inf":4.31685,"ext":16.647722,"sal":2.187742,"amb":21.228265,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

