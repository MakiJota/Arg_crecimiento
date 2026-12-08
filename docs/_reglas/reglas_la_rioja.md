---
title: "La Rioja"
parent: "Agglomerations"
permalink: /reglas/la_rioja/
---


# La Rioja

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
| GISD30 | 21.9 | 28.9 | 42.3 | 62.6 |
| corrected | 25.0 | 34.7 | 46.5 | 65.7 |
| difference | +3.1 | +5.8 | +4.2 | +3.1 |
| urban extent of the corrected layer | 30.2 | 42.3 | 55.8 | 78.7 |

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
| start (GISD30) | 21.9 | 28.8 | 42.1 | 62.3 |
| after rule 0 | 21.0 <small>(+0.0 / −0.9)</small> | 29.3 <small>(+1.8 / −1.3)</small> | 41.6 <small>(+1.7 / −2.2)</small> | 61.5 <small>(+3.4 / −4.3)</small> |
| after rule 1 | 21.0 <small>(+0.0 / −0.0)</small> | 29.3 <small>(+0.0 / −0.0)</small> | 41.6 <small>(+0.0 / −0.0)</small> | 61.5 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 25.8 <small>(+4.7 / −0.0)</small> | 35.0 <small>(+5.7 / −0.0)</small> | 47.5 <small>(+5.8 / −0.0)</small> | 67.1 <small>(+5.6 / −0.0)</small> |
| after rule 3 | 24.9 <small>(+0.0 / −0.8)</small> | 34.6 <small>(+0.0 / −0.4)</small> | 46.3 <small>(+0.0 / −1.2)</small> | 65.5 <small>(+0.0 / −1.7)</small> |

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
| 1990–2000 | 4.0 (39 %) | 2.7 (27 %) | 3.6 (35 %) | 10.3 | 1.0 | 0.6 |
| 2000–2010 | 4.6 (38 %) | 4.7 (39 %) | 2.9 (24 %) | 12.3 | 1.2 | 0.6 |
| 2010–2020 | 6.0 (30 %) | 11.0 (54 %) | 3.2 (16 %) | 20.2 | 2.0 | 1.0 |
| 1990–2020 | 6.6 (16 %) | 27.9 (68 %) | 6.5 (16 %) | 41.0 | 1.4 | 0.4 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/la_rioja/","bounds":[[-30.579753,-67.28375],[-28.681256,-65.853779]],"anios":[1990,2000,2010,2020],"gisd":{"1990":21.932038,"2000":28.930707,"2010":42.283872,"2020":62.600703},"corr":{"1990":24.990014,"2000":34.734868,"2010":46.472893,"2020":65.737552},"flujos":{"1990":{"bb":18.394294,"road":1.838265,"rem":{"oc":0.009989,"on":0.666286,"ow":0.188139,"re":0.000908,"rx":0.834157},"add":{"rf":4.757455},"gisd":21.932038,"corr":24.990014},"2000":{"bb":25.077963,"road":2.136352,"rem":{"oc":0.029055,"on":1.054961,"ow":0.213582,"re":0.002725,"rx":0.416069},"add":{"fa":1.76048,"rf":5.760073},"gisd":28.930707,"corr":34.734868},"2010":{"bb":35.541647,"road":3.314757,"rem":{"oc":0.063557,"on":1.876041,"ow":0.299033,"re":0.001817,"rx":1.187021},"add":{"fa":1.755027,"rf":5.861462},"gisd":42.283872,"corr":46.472893},"2020":{"bb":50.856171,"road":5.767493,"rem":{"oc":0.153494,"on":3.782433,"ow":0.377142,"re":0.005449,"rx":1.658522},"add":{"fa":1.726855,"of":1.714972,"rf":5.672061},"gisd":62.600703,"corr":65.737552}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":3.984085,"ext":2.732431,"sal":3.570269,"amb":24.327203,"sac":0.575831},"2000_2010":{"inf":4.649536,"ext":4.738784,"sal":2.919328,"amb":34.003573,"sac":0.610415},"2010_2020":{"inf":6.035001,"ext":10.980059,"sal":3.150313,"amb":45.343605,"sac":0.967615},"1990_2020":{"inf":6.554005,"ext":27.89893,"sal":6.530718,"amb":24.525326,"sac":0.377709}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

