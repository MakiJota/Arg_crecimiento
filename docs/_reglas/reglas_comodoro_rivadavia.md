---
title: "Comodoro Rivadavia - Rada Tilly"
parent: "Agglomerations"
permalink: /reglas/comodoro_rivadavia/
---


# Comodoro Rivadavia - Rada Tilly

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
| GISD30 | 31.1 | 40.6 | 50.3 | 66.0 |
| corrected | 32.0 | 40.8 | 48.4 | 63.6 |
| difference | +0.9 | +0.2 | −1.9 | −2.4 |
| urban extent of the corrected layer | 37.2 | 48.5 | 57.1 | 77.3 |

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
| start (GISD30) | 31.0 | 40.6 | 50.3 | 66.0 |
| after rule 0 | 28.4 <small>(+0.9 / −3.5)</small> | 36.3 <small>(+0.9 / −5.2)</small> | 43.9 <small>(+0.2 / −6.6)</small> | 58.3 <small>(+1.2 / −8.9)</small> |
| after rule 1 | 28.4 <small>(+0.0 / −0.0)</small> | 36.3 <small>(+0.0 / −0.0)</small> | 43.9 <small>(+0.0 / −0.0)</small> | 58.3 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 31.0 <small>(+2.6 / −0.0)</small> | 40.8 <small>(+4.5 / −0.0)</small> | 48.0 <small>(+4.1 / −0.0)</small> | 63.5 <small>(+5.2 / −0.0)</small> |
| after rule 3 | 32.0 <small>(+0.0 / −1.1)</small> | 40.8 <small>(+0.0 / −1.7)</small> | 48.4 <small>(+0.0 / −2.6)</small> | 63.6 <small>(+0.0 / −2.4)</small> |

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
| 1990–2000 | 3.7 (42 %) | 2.4 (27 %) | 2.8 (31 %) | 8.8 | 0.9 | 0.0 |
| 2000–2010 | 3.6 (47 %) | 1.6 (21 %) | 2.4 (32 %) | 7.6 | 0.8 | 0.0 |
| 2010–2020 | 5.8 (38 %) | 5.0 (33 %) | 4.3 (28 %) | 15.2 | 1.5 | 0.0 |
| 1990–2020 | 7.1 (22 %) | 18.2 (58 %) | 6.3 (20 %) | 31.6 | 1.1 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/comodoro_rivadavia/","bounds":[[-46.032717,-68.051629],[-45.414652,-67.200264]],"anios":[1990,2000,2010,2020],"gisd":{"1990":31.06403,"2000":40.628302,"2010":50.349151,"2020":66.032157},"corr":{"1990":32.010164,"2000":40.810475,"2010":48.442247,"2020":63.608727},"flujos":{"1990":{"bb":22.659599,"road":3.71349,"rem":{"oc":0.342937,"on":3.19219,"ow":0.014346,"re":0.002687,"rx":1.13878},"add":{"cd":2.101064,"nc":0.929141,"rf":2.606869},"gisd":31.06403,"corr":32.010164},"2000":{"bb":28.456248,"road":5.45189,"rem":{"oc":0.375401,"on":4.707348,"ow":0.018824,"rx":1.618592},"add":{"cd":1.122482,"ma":0.374628,"nc":0.922834,"rf":4.482392},"gisd":40.628302,"corr":40.810475},"2010":{"bb":34.977809,"road":6.706944,"rem":{"oc":0.413233,"on":5.972063,"ow":0.025101,"re":0.002692,"rx":2.251309},"add":{"cd":1.402899,"ma":1.12702,"nc":0.167473,"rf":4.060102},"gisd":50.349151,"corr":48.442247},"2020":{"bb":47.4518,"road":7.738972,"rem":{"oc":0.46111,"on":8.230985,"ow":0.064578,"rx":2.084712},"add":{"cd":1.209827,"ma":0.813255,"nc":0.041193,"of":1.186615,"rf":5.167065},"gisd":66.032157,"corr":63.608727}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":3.655858,"ext":2.376323,"sal":2.769792,"amb":32.016175,"sac":0},"2000_2010":{"inf":3.566136,"ext":1.629747,"sal":2.437289,"amb":40.818148,"sac":0},"2010_2020":{"inf":5.836055,"ext":5.019442,"sal":4.313791,"amb":48.451321,"sac":0},"1990_2020":{"inf":7.08565,"ext":18.203993,"sal":6.31479,"amb":32.016175,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

