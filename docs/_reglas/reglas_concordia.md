---
title: "Concordia"
parent: "Agglomerations"
permalink: /reglas/concordia/
---


# Concordia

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
| GISD30 | 20.8 | 24.8 | 32.7 | 44.1 |
| corrected | 25.1 | 31.0 | 36.6 | 44.2 |
| difference | +4.2 | +6.3 | +3.9 | +0.1 |
| urban extent of the corrected layer | 24.3 | 29.1 | 37.4 | 46.4 |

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
| start (GISD30) | 20.7 | 24.7 | 32.6 | 43.9 |
| after rule 0 | 20.8 <small>(+1.1 / −1.0)</small> | 24.3 <small>(+1.1 / −1.5)</small> | 31.1 <small>(+1.1 / −2.6)</small> | 41.4 <small>(+2.4 / −4.9)</small> |
| after rule 1 | 20.8 <small>(+0.0 / −0.0)</small> | 24.3 <small>(+0.0 / −0.0)</small> | 31.1 <small>(+0.0 / −0.0)</small> | 41.4 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 23.4 <small>(+2.7 / −0.0)</small> | 27.7 <small>(+3.4 / −0.0)</small> | 35.1 <small>(+4.0 / −0.0)</small> | 44.7 <small>(+3.4 / −0.0)</small> |
| after rule 3 | 24.9 <small>(+0.0 / −0.2)</small> | 30.9 <small>(+0.0 / −0.4)</small> | 36.5 <small>(+0.0 / −0.7)</small> | 44.0 <small>(+0.0 / −1.4)</small> |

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
| 1990–2000 | 2.4 (40 %) | 2.0 (34 %) | 1.6 (27 %) | 6.0 | 0.6 | 0.0 |
| 2000–2010 | 1.6 (30 %) | 1.4 (25 %) | 2.5 (45 %) | 5.6 | 0.6 | 0.0 |
| 2010–2020 | 2.4 (32 %) | 2.0 (26 %) | 3.2 (42 %) | 7.5 | 0.8 | 0.0 |
| 1990–2020 | 3.5 (18 %) | 7.9 (41 %) | 7.7 (40 %) | 19.1 | 0.6 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/concordia/","bounds":[[-31.582266,-58.238816],[-31.147665,-57.91184]],"anios":[1990,2000,2010,2020],"gisd":{"1990":20.806564,"2000":24.751423,"2010":32.729474,"2020":44.062169},"corr":{"1990":25.053193,"2000":31.039607,"2010":36.634958,"2020":44.202212},"flujos":{"1990":{"bb":17.230107,"road":2.337013,"rem":{"oc":0.102325,"on":0.905158,"ow":0.028984,"re":0.002716,"rx":0.200261},"add":{"cd":1.707804,"fa":1.116813,"rf":2.661456},"gisd":20.806564,"corr":25.053193},"2000":{"bb":20.255092,"road":2.735357,"rem":{"oc":0.115003,"on":1.323515,"ow":0.031699,"rx":0.290758},"add":{"cd":3.428081,"fa":1.115906,"ma":0.066997,"rf":3.438174},"gisd":24.751423,"corr":31.039607},"2010":{"bb":26.126252,"road":3.529225,"rem":{"oc":0.255441,"on":2.266234,"ow":0.04438,"rx":0.507942},"add":{"cd":1.803276,"fa":1.115,"ma":0.085099,"rf":3.976106},"gisd":32.729474,"corr":36.634958},"2020":{"bb":33.107227,"road":5.064547,"rem":{"oc":0.857975,"on":3.986844,"ow":0.064307,"re":0.005428,"rx":0.975842},"add":{"fa":1.103216,"ma":0.220807,"of":1.331139,"rf":3.375276},"gisd":44.062169,"corr":44.202212}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":2.365099,"ext":2.010377,"sal":1.592488,"amb":24.976028,"sac":0},"2000_2010":{"inf":1.64926,"ext":1.409456,"sal":2.519391,"amb":30.943992,"sac":0},"2010_2020":{"inf":2.4227,"ext":1.950901,"sal":3.170328,"amb":36.522098,"sac":0},"1990_2020":{"inf":3.497154,"ext":7.900423,"sal":7.692422,"amb":24.976028,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

