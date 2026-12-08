---
title: "San Nicolás - Villa Constitución"
parent: "Agglomerations"
permalink: /reglas/san_nicolas/
---


# San Nicolás - Villa Constitución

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
| GISD30 | 42.8 | 48.4 | 59.8 | 75.4 |
| corrected | 46.6 | 51.5 | 60.3 | 75.5 |
| difference | +3.8 | +3.1 | +0.5 | +0.1 |
| urban extent of the corrected layer | 53.7 | 61.4 | 71.3 | 90.3 |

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
| start (GISD30) | 42.7 | 48.3 | 59.6 | 75.3 |
| after rule 0 | 42.6 <small>(+1.2 / −1.4)</small> | 47.7 <small>(+1.3 / −1.9)</small> | 57.7 <small>(+1.3 / −3.3)</small> | 73.3 <small>(+4.1 / −6.1)</small> |
| after rule 1 | 42.5 <small>(+0.0 / −0.0)</small> | 47.7 <small>(+0.0 / −0.0)</small> | 57.7 <small>(+0.0 / −0.0)</small> | 73.3 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 47.1 <small>(+4.5 / −0.0)</small> | 52.2 <small>(+4.5 / −0.0)</small> | 61.8 <small>(+4.1 / −0.0)</small> | 78.1 <small>(+4.9 / −0.0)</small> |
| after rule 3 | 46.5 <small>(+0.0 / −0.6)</small> | 51.4 <small>(+0.0 / −0.8)</small> | 60.2 <small>(+0.0 / −1.6)</small> | 75.4 <small>(+0.0 / −2.8)</small> |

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
| 1990–2000 | 2.7 (50 %) | 0.5 (10 %) | 2.1 (40 %) | 5.3 | 0.5 | 0.4 |
| 2000–2010 | 4.2 (45 %) | 0.8 (9 %) | 4.3 (46 %) | 9.3 | 0.9 | 0.5 |
| 2010–2020 | 7.0 (45 %) | 4.1 (26 %) | 4.5 (29 %) | 15.6 | 1.6 | 0.4 |
| 1990–2020 | 8.3 (29 %) | 10.0 (34 %) | 10.9 (37 %) | 29.2 | 1.0 | 0.4 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/san_nicolas/","bounds":[[-33.722895,-60.561337],[-33.102722,-59.759571]],"anios":[1990,2000,2010,2020],"gisd":{"1990":42.785217,"2000":48.369677,"2010":59.75706,"2020":75.432155},"corr":{"1990":46.559174,"2000":51.500299,"2010":60.299578,"2020":75.521927},"flujos":{"1990":{"bb":35.287976,"road":5.518478,"rem":{"oc":0.129909,"on":1.135116,"ow":0.0993,"re":0.005409,"rx":0.609029},"add":{"fa":1.21242,"rf":4.5403},"gisd":42.785217,"corr":46.559174},"2000":{"bb":39.545071,"road":6.11756,"rem":{"oc":0.203059,"on":1.529366,"ow":0.151671,"re":0.003608,"rx":0.819343},"add":{"fa":1.330846,"rf":4.506822},"gisd":48.369677,"corr":51.500299},"2010":{"bb":46.55359,"road":8.270262,"rem":{"oc":0.483974,"on":2.600825,"ow":0.211273,"re":0.002704,"rx":1.634432},"add":{"fa":1.322728,"rf":4.152997},"gisd":59.75706,"corr":60.299578},"2020":{"bb":55.232812,"road":11.3329,"rem":{"oc":1.256558,"on":4.426749,"ow":0.403706,"re":0.000904,"rx":2.778526},"add":{"fa":1.297484,"of":2.769318,"rf":4.889413},"gisd":75.432155,"corr":75.521927}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":2.67166,"ext":0.520077,"sal":2.100767,"amb":46.070676,"sac":0.364529},"2000_2010":{"inf":4.222545,"ext":0.811479,"sal":4.253423,"amb":50.851588,"sac":0.511591},"2010_2020":{"inf":6.992404,"ext":4.058017,"sal":4.546847,"amb":59.723626,"sac":0.415408},"1990_2020":{"inf":8.337764,"ext":9.976347,"sal":10.93132,"amb":46.075463,"sac":0.359742}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

