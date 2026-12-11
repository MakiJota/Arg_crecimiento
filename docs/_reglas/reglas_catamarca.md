---
title: "Gran Catamarca"
parent: "Agglomerations"
permalink: /reglas/catamarca/
---


# Gran Catamarca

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
| GISD30 | 21.8 | 29.1 | 42.6 | 61.3 |
| corrected | 26.9 | 36.6 | 50.1 | 67.9 |
| difference | +5.2 | +7.5 | +7.5 | +6.6 |
| urban extent of the corrected layer | 28.8 | 37.9 | 55.4 | 76.3 |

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
| start (GISD30) | 21.7 | 29.1 | 42.5 | 61.2 |
| after rule 0 | 21.9 <small>(+1.0 / −0.7)</small> | 28.9 <small>(+1.0 / −1.2)</small> | 40.5 <small>(+0.5 / −2.5)</small> | 58.4 <small>(+1.7 / −4.5)</small> |
| after rule 1 | 21.9 <small>(+0.0 / −0.0)</small> | 28.9 <small>(+0.0 / −0.0)</small> | 40.5 <small>(+0.0 / −0.0)</small> | 58.4 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 25.6 <small>(+3.7 / −0.0)</small> | 33.9 <small>(+5.1 / −0.0)</small> | 46.7 <small>(+6.2 / −0.0)</small> | 64.1 <small>(+5.7 / −0.0)</small> |
| after rule 3 | 26.8 <small>(+0.0 / −0.2)</small> | 36.6 <small>(+0.0 / −0.3)</small> | 49.9 <small>(+0.0 / −0.5)</small> | 67.7 <small>(+0.0 / −0.9)</small> |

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
| 1990–2000 | 4.1 (43 %) | 3.5 (36 %) | 2.0 (21 %) | 9.7 | 1.0 | 0.0 |
| 2000–2010 | 4.0 (30 %) | 4.5 (33 %) | 4.9 (37 %) | 13.4 | 1.3 | 0.0 |
| 2010–2020 | 5.4 (30 %) | 8.5 (48 %) | 3.8 (22 %) | 17.8 | 1.8 | 0.0 |
| 1990–2020 | 6.6 (16 %) | 25.8 (63 %) | 8.4 (21 %) | 40.8 | 1.4 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/catamarca/","bounds":[[-28.73749,-66.108047],[-28.049086,-65.50878]],"anios":[1990,2000,2010,2020],"gisd":{"1990":21.75481,"2000":29.127635,"2010":42.616428,"2020":61.32961},"corr":{"1990":26.92155,"2000":36.640119,"2010":50.071416,"2020":67.896228},"flujos":{"1990":{"bb":18.941637,"road":1.866743,"rem":{"oc":0.021651,"on":0.55669,"ow":0.134432,"re":0.001805,"rx":0.231851},"add":{"cd":1.432774,"nc":0.968049,"rf":3.712347},"gisd":21.75481,"corr":26.92155},"2000":{"bb":25.318307,"road":2.416326,"rem":{"oc":0.020748,"on":0.906743,"ow":0.203021,"re":0.000903,"rx":0.261586},"add":{"cd":2.466121,"ma":0.3584,"nc":0.994395,"rf":5.086569},"gisd":29.127635,"corr":36.640119},"2010":{"bb":36.189773,"road":3.583573,"rem":{"oc":0.1002,"on":1.899349,"ow":0.390802,"re":0.002708,"rx":0.450023},"add":{"cd":2.704392,"ma":0.84131,"nc":0.550455,"rf":6.201912},"gisd":42.616428,"corr":50.071416},"2020":{"bb":50.594156,"road":5.922337,"rem":{"oc":0.251838,"on":3.269239,"ow":0.515356,"re":0.003612,"rx":0.773072},"add":{"cd":3.091195,"ma":0.866698,"nc":0.112831,"of":1.548299,"rf":5.760714},"gisd":61.32961,"corr":67.896228}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":4.116461,"ext":3.523493,"sal":2.042974,"amb":26.822849,"sac":0},"2000_2010":{"inf":3.978042,"ext":4.464171,"sal":4.939802,"amb":36.505777,"sac":0},"2010_2020":{"inf":5.400611,"ext":8.531736,"sal":3.827107,"amb":49.887791,"sac":0},"1990_2020":{"inf":6.609464,"ext":25.785399,"sal":8.429533,"amb":26.822849,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

