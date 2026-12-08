---
title: "Gran Rosario"
parent: "Agglomerations"
permalink: /reglas/rosario/
---


# Gran Rosario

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
| GISD30 | 152.9 | 176.4 | 232.6 | 299.2 |
| corrected | 165.6 | 186.7 | 234.8 | 298.0 |
| difference | +12.8 | +10.3 | +2.2 | −1.2 |
| urban extent of the corrected layer | 195.5 | 221.2 | 286.3 | 375.1 |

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
| start (GISD30) | 152.5 | 176.0 | 232.1 | 298.5 |
| after rule 0 | 154.5 <small>(+5.2 / −3.2)</small> | 176.5 <small>(+5.3 / −4.7)</small> | 229.7 <small>(+7.5 / −9.8)</small> | 295.0 <small>(+15.9 / −19.3)</small> |
| after rule 1 | 154.5 <small>(+0.0 / −0.0)</small> | 176.5 <small>(+0.0 / −0.0)</small> | 229.7 <small>(+0.0 / −0.0)</small> | 295.0 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 166.7 <small>(+12.2 / −0.0)</small> | 188.3 <small>(+11.8 / −0.0)</small> | 239.3 <small>(+9.5 / −0.0)</small> | 305.7 <small>(+10.7 / −0.0)</small> |
| after rule 3 | 165.2 <small>(+0.0 / −1.4)</small> | 186.2 <small>(+0.0 / −2.1)</small> | 234.2 <small>(+0.0 / −5.1)</small> | 297.3 <small>(+0.0 / −8.4)</small> |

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
| 1990–2000 | 10.7 (47 %) | 2.8 (12 %) | 9.0 (40 %) | 22.5 | 2.2 | 1.5 |
| 2000–2010 | 19.7 (39 %) | 12.2 (24 %) | 18.0 (36 %) | 50.0 | 5.0 | 2.0 |
| 2010–2020 | 27.4 (42 %) | 16.3 (25 %) | 21.5 (33 %) | 65.2 | 6.5 | 2.2 |
| 1990–2020 | 30.0 (23 %) | 61.9 (47 %) | 41.1 (31 %) | 133.0 | 4.4 | 1.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/rosario/","bounds":[[-33.330115,-61.145871],[-32.405654,-60.426883]],"anios":[1990,2000,2010,2020],"gisd":{"1990":152.882364,"2000":176.357167,"2010":232.59952,"2020":299.178011},"corr":{"1990":165.649872,"2000":186.65811,"2010":234.769681,"2020":297.98555},"flujos":{"1990":{"bb":133.74476,"road":14.50487,"rem":{"oc":0.439849,"on":1.911828,"ow":0.830475,"re":0.009942,"rx":1.44064},"add":{"fa":5.202173,"rf":12.198069},"gisd":152.882364,"corr":165.649872},"2000":{"bb":150.394406,"road":19.142829,"rem":{"oc":0.475984,"on":3.137231,"ow":1.125139,"re":0.014446,"rx":2.067131},"add":{"fa":5.293597,"rf":11.827279},"gisd":176.357167,"corr":186.65811},"2010":{"bb":186.928778,"road":30.755169,"rem":{"oc":2.069523,"on":5.709979,"ow":2.058187,"re":0.01084,"rx":5.067043},"add":{"fa":7.516746,"rf":9.568988},"gisd":232.59952,"corr":234.769681},"2020":{"bb":229.042987,"road":42.328754,"rem":{"oc":5.039297,"on":10.894699,"ow":3.419595,"re":0.018077,"rx":8.434602},"add":{"fa":7.292899,"of":8.613829,"rf":10.707081},"gisd":299.178011,"corr":297.98555}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":10.651287,"ext":2.763379,"sal":9.047886,"amb":163.681817,"sac":1.512128},"2000_2010":{"inf":19.711545,"ext":12.230705,"sal":18.014941,"amb":184.166184,"sac":1.978185},"2010_2020":{"inf":27.385263,"ext":16.349438,"sal":21.490785,"amb":231.939546,"sac":2.18383},"1990_2020":{"inf":30.041584,"ext":61.863058,"sal":41.069994,"amb":164.190394,"sac":1.003551}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

