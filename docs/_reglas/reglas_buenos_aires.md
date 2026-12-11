---
title: "Gran Buenos Aires"
parent: "Agglomerations"
permalink: /reglas/buenos_aires/
---


# Gran Buenos Aires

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
| GISD30 | 1,414.2 | 1,571.8 | 1,854.7 | 2,176.4 |
| corrected | 1,611.3 | 1,761.5 | 1,964.2 | 2,233.6 |
| difference | +197.1 | +189.6 | +109.5 | +57.2 |
| urban extent of the corrected layer | 1,775.6 | 1,951.4 | 2,228.5 | 2,618.7 |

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
| start (GISD30) | 1,410.3 | 1,567.5 | 1,849.7 | 2,170.5 |
| after rule 0 | 1,409.7 <small>(+19.1 / −19.8)</small> | 1,562.2 <small>(+21.6 / −26.9)</small> | 1,827.4 <small>(+20.9 / −43.2)</small> | 2,178.8 <small>(+83.8 / −75.5)</small> |
| after rule 1 | 1,409.6 <small>(+0.0 / −0.0)</small> | 1,562.1 <small>(+0.0 / −0.1)</small> | 1,827.3 <small>(+0.0 / −0.1)</small> | 2,178.7 <small>(+0.0 / −0.1)</small> |
| after rule 2 | 1,500.1 <small>(+90.5 / −0.0)</small> | 1,661.2 <small>(+99.1 / −0.0)</small> | 1,910.0 <small>(+82.7 / −0.0)</small> | 2,247.3 <small>(+68.6 / −0.0)</small> |
| after rule 3 | 1,607.0 <small>(+0.0 / −8.1)</small> | 1,756.8 <small>(+0.0 / −12.3)</small> | 1,959.1 <small>(+0.0 / −23.6)</small> | 2,227.6 <small>(+0.0 / −36.4)</small> |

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
| 1990–2000 | 69.7 (46 %) | 35.4 (24 %) | 44.8 (30 %) | 149.8 | 15.0 | 0.0 |
| 2000–2010 | 78.2 (39 %) | 45.2 (22 %) | 78.9 (39 %) | 202.3 | 20.2 | 0.0 |
| 2010–2020 | 114.7 (43 %) | 66.7 (25 %) | 87.3 (32 %) | 268.7 | 26.9 | 0.0 |
| 1990–2020 | 159.5 (26 %) | 265.8 (43 %) | 195.6 (32 %) | 620.9 | 20.7 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/buenos_aires/","bounds":[[-35.253937,-59.42713],[-33.856362,-57.968738]],"anios":[1990,2000,2010,2020],"gisd":{"1990":1414.189158,"2000":1571.826983,"2010":1854.70497,"2020":2176.381771},"corr":{"1990":1611.270325,"2000":1761.475544,"2010":1964.232181,"2020":2233.608802},"flujos":{"1990":{"bb":1269.37624,"road":117.706339,"rem":{"oc":1.031791,"on":16.852934,"ow":1.253217,"re":0.028866,"rx":7.939771},"add":{"cd":114.357455,"fa":19.089261,"rf":90.741029},"gisd":1414.189158,"corr":1611.270325},"2000":{"bb":1401.938962,"road":133.417036,"rem":{"oc":1.401259,"on":22.905908,"ow":1.610892,"re":0.035103,"rx":10.517823},"add":{"cd":102.053255,"fa":21.629075,"ma":3.07553,"rf":99.361686},"gisd":1571.826983,"corr":1761.475544},"2010":{"bb":1616.616803,"road":177.306991,"rem":{"oc":2.562909,"on":36.92123,"ow":2.285463,"re":0.044169,"rx":18.967405},"add":{"cd":61.648283,"fa":20.923823,"ma":4.808255,"rf":82.928026},"gisd":1854.70497,"corr":1964.232181},"2020":{"bb":1846.052504,"road":226.365531,"rem":{"oc":3.974272,"on":66.138515,"ow":3.611014,"re":0.041333,"rx":30.198602},"add":{"fa":20.488139,"ma":8.414634,"of":63.562796,"rf":68.725197},"gisd":2176.381771,"corr":2233.608802}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":69.669619,"ext":35.379176,"sal":44.798054,"amb":1607.431126,"sac":0},"2000_2010":{"inf":78.169028,"ext":45.166769,"sal":78.937025,"amb":1757.277975,"sac":0},"2010_2020":{"inf":114.699784,"ext":66.70243,"sal":87.331052,"amb":1959.550796,"sac":0},"1990_2020":{"inf":159.507736,"ext":265.75812,"sal":195.58708,"amb":1607.431126,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

