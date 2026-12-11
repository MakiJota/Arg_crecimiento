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
| GISD30 | 152.9 | 176.5 | 232.9 | 300.3 |
| corrected | 176.7 | 200.4 | 243.4 | 304.0 |
| difference | +23.9 | +23.9 | +10.5 | +3.8 |
| urban extent of the corrected layer | 195.7 | 221.6 | 287.1 | 376.0 |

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
| start (GISD30) | 152.5 | 176.1 | 232.4 | 299.6 |
| after rule 0 | 154.9 <small>(+5.2 / −2.8)</small> | 177.1 <small>(+5.3 / −4.2)</small> | 231.0 <small>(+7.5 / −8.9)</small> | 297.4 <small>(+15.8 / −17.9)</small> |
| after rule 1 | 154.9 <small>(+0.0 / −0.0)</small> | 177.1 <small>(+0.0 / −0.0)</small> | 231.0 <small>(+0.0 / −0.0)</small> | 297.4 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 167.3 <small>(+12.4 / −0.0)</small> | 188.9 <small>(+11.8 / −0.0)</small> | 240.5 <small>(+9.5 / −0.0)</small> | 308.4 <small>(+11.1 / −0.0)</small> |
| after rule 3 | 176.4 <small>(+0.0 / −1.4)</small> | 199.9 <small>(+0.0 / −2.0)</small> | 242.8 <small>(+0.0 / −5.3)</small> | 303.3 <small>(+0.0 / −8.6)</small> |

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
| 1990–2000 | 8.9 (38 %) | 5.7 (24 %) | 8.9 (38 %) | 23.5 | 2.4 | 0.0 |
| 2000–2010 | 12.7 (30 %) | 11.2 (26 %) | 19.1 (44 %) | 42.9 | 4.3 | 0.0 |
| 2010–2020 | 23.2 (38 %) | 15.2 (25 %) | 22.1 (37 %) | 60.5 | 6.0 | 0.0 |
| 1990–2020 | 23.0 (18 %) | 54.0 (43 %) | 49.9 (39 %) | 126.9 | 4.2 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/rosario/","bounds":[[-33.331302,-61.145892],[-32.40349,-60.370126]],"anios":[1990,2000,2010,2020],"gisd":{"1990":152.857974,"2000":176.465026,"2010":232.916529,"2020":300.255425},"corr":{"1990":176.742402,"2000":200.355902,"2010":243.377777,"2020":304.024492},"flujos":{"1990":{"bb":133.997328,"road":14.658099,"rem":{"oc":0.454933,"on":2.145842,"ow":0.17068,"re":0.001805,"rx":1.429287},"add":{"cd":10.462302,"fa":5.19312,"rf":12.431553},"gisd":152.857974,"corr":176.742402},"2000":{"bb":151.160464,"road":19.450213,"rem":{"oc":0.521705,"on":3.288397,"ow":0.197714,"re":0.005419,"rx":1.841114},"add":{"cd":12.095175,"fa":5.281798,"ma":0.544897,"rf":11.823355},"gisd":176.465026,"corr":200.355902},"2010":{"bb":188.749762,"road":31.541014,"rem":{"oc":1.913878,"on":6.06085,"ow":0.33768,"re":0.009933,"rx":4.30341},"add":{"cd":5.283454,"fa":7.501481,"ma":0.776062,"rf":9.526003},"gisd":232.916529,"corr":243.377777},"2020":{"bb":232.368008,"road":43.665358,"rem":{"oc":5.041358,"on":11.609908,"ow":0.476873,"re":0.01352,"rx":7.080401},"add":{"fa":7.279513,"ma":1.128359,"of":8.501543,"rf":11.081712},"gisd":300.255425,"corr":304.024492}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":8.947268,"ext":5.673464,"sal":8.927761,"amb":176.255915,"sac":0},"2000_2010":{"inf":12.66568,"ext":11.166586,"sal":19.071105,"amb":199.804408,"sac":0},"2010_2020":{"inf":23.178919,"ext":15.214716,"sal":22.085918,"amb":242.707779,"sac":0},"1990_2020":{"inf":23.032406,"ext":54.0069,"sal":49.892111,"amb":176.255915,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

