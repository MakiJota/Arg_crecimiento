---
title: "Gran Mendoza"
parent: "Agglomerations"
permalink: /reglas/mendoza/
---


# Gran Mendoza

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
| GISD30 | 126.2 | 158.0 | 210.1 | 300.9 |
| corrected | 159.0 | 190.4 | 238.5 | 329.2 |
| difference | +32.7 | +32.5 | +28.4 | +28.3 |
| urban extent of the corrected layer | 179.6 | 214.4 | 273.1 | 397.9 |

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
| start (GISD30) | 125.9 | 157.5 | 209.3 | 299.8 |
| after rule 0 | 128.3 <small>(+5.1 / −2.7)</small> | 157.9 <small>(+5.0 / −4.6)</small> | 207.0 <small>(+4.9 / −7.3)</small> | 298.2 <small>(+15.2 / −16.8)</small> |
| after rule 1 | 128.2 <small>(+0.0 / −0.0)</small> | 157.8 <small>(+0.0 / −0.0)</small> | 206.9 <small>(+0.0 / −0.0)</small> | 298.2 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 159.4 <small>(+31.1 / −0.0)</small> | 190.9 <small>(+33.1 / −0.0)</small> | 241.2 <small>(+34.2 / −0.0)</small> | 335.9 <small>(+37.7 / −0.0)</small> |
| after rule 3 | 158.5 <small>(+0.0 / −0.8)</small> | 189.8 <small>(+0.0 / −1.1)</small> | 237.6 <small>(+0.0 / −3.6)</small> | 328.0 <small>(+0.0 / −8.0)</small> |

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
| 1990–2000 | 17.7 (51 %) | 3.6 (10 %) | 13.3 (38 %) | 34.6 | 3.5 | 3.2 |
| 2000–2010 | 22.5 (44 %) | 6.2 (12 %) | 22.5 (44 %) | 51.2 | 5.1 | 3.2 |
| 2010–2020 | 38.2 (40 %) | 22.9 (24 %) | 33.8 (36 %) | 95.0 | 9.5 | 4.5 |
| 1990–2020 | 39.9 (23 %) | 62.8 (37 %) | 69.2 (40 %) | 171.9 | 5.7 | 2.1 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/mendoza/","bounds":[[-33.334654,-69.370518],[-32.240328,-68.252535]],"anios":[1990,2000,2010,2020],"gisd":{"1990":126.245859,"2000":157.972513,"2010":210.077944,"2020":300.883682},"corr":{"1990":158.98094,"2000":190.422852,"2010":238.511336,"2020":329.175393},"flujos":{"1990":{"bb":114.17285,"road":8.447257,"rem":{"oc":0.23635,"on":2.223392,"ow":0.295891,"re":0.022493,"rx":0.847626},"add":{"fa":5.121966,"rf":31.238867},"gisd":126.245859,"corr":158.98094},"2000":{"bb":141.453176,"road":10.7119,"rem":{"oc":0.53652,"on":3.677612,"ow":0.431939,"re":0.02249,"rx":1.138876},"add":{"fa":5.053392,"rf":33.204384},"gisd":157.972513,"corr":190.422852},"2010":{"bb":184.546762,"road":14.632995,"rem":{"oc":0.816797,"on":5.917101,"ow":0.550796,"re":0.036941,"rx":3.576552},"add":{"fa":4.956021,"rf":34.375558},"gisd":210.077944,"corr":238.511336},"2020":{"bb":254.370533,"road":21.640003,"rem":{"oc":3.563139,"on":12.501707,"ow":0.795645,"re":0.017086,"rx":7.995568},"add":{"fa":4.78479,"of":10.495487,"rf":37.88458},"gisd":300.883682,"corr":329.175393}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":17.740034,"ext":3.57583,"sal":13.25506,"amb":155.328673,"sac":3.215362},"2000_2010":{"inf":22.472298,"ext":6.17071,"sal":22.534581,"amb":186.678459,"sac":3.221138},"2010_2020":{"inf":38.170107,"ext":22.937046,"sal":33.848801,"amb":233.315418,"sac":4.540631},"1990_2020":{"inf":39.88395,"ext":62.769722,"sal":69.200461,"amb":156.41724,"sac":2.126796}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

