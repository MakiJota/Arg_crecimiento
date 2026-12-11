---
title: "Gran Santa Fe"
parent: "Agglomerations"
permalink: /reglas/santa_fe/
---


# Gran Santa Fe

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
| GISD30 | 79.6 | 95.2 | 134.5 | 184.5 |
| corrected | 96.0 | 113.3 | 145.2 | 186.6 |
| difference | +16.4 | +18.0 | +10.6 | +2.1 |
| urban extent of the corrected layer | 96.5 | 113.1 | 157.2 | 217.4 |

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
| start (GISD30) | 79.4 | 95.0 | 134.2 | 183.9 |
| after rule 0 | 79.6 <small>(+2.5 / −2.3)</small> | 93.9 <small>(+2.5 / −3.5)</small> | 130.5 <small>(+3.4 / −7.1)</small> | 176.2 <small>(+7.6 / −15.4)</small> |
| after rule 1 | 79.6 <small>(+0.0 / −0.0)</small> | 93.9 <small>(+0.0 / −0.0)</small> | 130.4 <small>(+0.0 / −0.0)</small> | 176.2 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 88.5 <small>(+9.0 / −0.0)</small> | 103.9 <small>(+9.9 / −0.0)</small> | 141.9 <small>(+11.4 / −0.0)</small> | 188.9 <small>(+12.7 / −0.0)</small> |
| after rule 3 | 95.8 <small>(+0.0 / −0.2)</small> | 113.0 <small>(+0.0 / −0.3)</small> | 144.8 <small>(+0.0 / −2.9)</small> | 186.1 <small>(+0.0 / −6.8)</small> |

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
| 1990–2000 | 6.6 (38 %) | 5.0 (29 %) | 5.6 (33 %) | 17.2 | 1.7 | 0.0 |
| 2000–2010 | 6.5 (20 %) | 6.8 (21 %) | 18.5 (58 %) | 31.8 | 3.2 | 0.0 |
| 2010–2020 | 15.1 (37 %) | 6.5 (16 %) | 19.7 (48 %) | 41.3 | 4.1 | 0.0 |
| 1990–2020 | 13.5 (15 %) | 37.8 (42 %) | 39.1 (43 %) | 90.3 | 3.0 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/santa_fe/","bounds":[[-32.209088,-61.299074],[-31.098792,-60.003892]],"anios":[1990,2000,2010,2020],"gisd":{"1990":79.601611,"2000":95.233903,"2010":134.539578,"2020":184.46628},"corr":{"1990":96.025924,"2000":113.259537,"2010":145.186563,"2020":186.60497},"flujos":{"1990":{"bb":68.55452,"road":8.588846,"rem":{"oc":0.050612,"on":2.174085,"ow":0.029717,"re":0.006323,"rx":0.197508},"add":{"cd":7.419808,"fa":2.483595,"rf":8.979154},"gisd":79.601611,"corr":96.025924},"2000":{"bb":81.194671,"road":10.369638,"rem":{"oc":0.092152,"on":3.308723,"ow":0.045928,"re":0.003616,"rx":0.219174},"add":{"cd":9.086808,"fa":2.474585,"ma":0.184195,"rf":9.949639},"gisd":95.233903,"corr":113.259537},"2010":{"bb":108.335795,"road":17.536701,"rem":{"oc":0.16442,"on":6.664208,"ow":0.091952,"re":0.009005,"rx":1.737498},"add":{"cd":3.531367,"fa":3.440154,"ma":0.893437,"rf":11.449109},"gisd":134.539578,"corr":145.186563},"2020":{"bb":139.396212,"road":25.094681,"rem":{"oc":0.517743,"on":14.328085,"ow":0.251419,"re":0.003621,"rx":4.87452},"add":{"fa":3.391464,"ma":1.687824,"of":4.281748,"rf":12.753041},"gisd":184.46628,"corr":186.60497}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":6.584022,"ext":4.964114,"sal":5.633195,"amb":95.734923,"sac":0},"2000_2010":{"inf":6.470597,"ext":6.841863,"sal":18.517803,"amb":112.916254,"sac":0},"2010_2020":{"inf":15.087273,"ext":6.529404,"sal":19.676293,"amb":144.746517,"sac":0},"1990_2020":{"inf":13.480221,"ext":37.773567,"sal":39.050777,"amb":95.734923,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

