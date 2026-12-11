---
title: "Ushuaia - Río Grande"
parent: "Agglomerations"
permalink: /reglas/ushuaia/
---


# Ushuaia - Río Grande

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
| GISD30 | 14.2 | 14.8 | 18.9 | 27.4 |
| corrected | 20.0 | 22.0 | 26.2 | 34.0 |
| difference | +5.8 | +7.2 | +7.3 | +6.6 |
| urban extent of the corrected layer | 25.2 | 25.7 | 30.4 | 42.9 |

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
| start (GISD30) | 14.2 | 14.8 | 18.9 | 27.5 |
| after rule 0 | 16.9 <small>(+3.6 / −0.8)</small> | 17.5 <small>(+3.6 / −0.9)</small> | 21.2 <small>(+3.5 / −1.2)</small> | 30.7 <small>(+5.1 / −1.9)</small> |
| after rule 1 | 16.9 <small>(+0.0 / −0.0)</small> | 17.5 <small>(+0.0 / −0.0)</small> | 21.2 <small>(+0.0 / −0.0)</small> | 30.7 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 20.1 <small>(+3.1 / −0.0)</small> | 20.7 <small>(+3.2 / −0.0)</small> | 24.4 <small>(+3.2 / −0.0)</small> | 33.9 <small>(+3.2 / −0.0)</small> |
| after rule 3 | 20.1 <small>(+0.0 / −0.2)</small> | 22.1 <small>(+0.0 / −0.2)</small> | 26.4 <small>(+0.0 / −0.2)</small> | 34.2 <small>(+0.0 / −0.3)</small> |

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
| 1990–2000 | 1.3 (63 %) | 0.6 (30 %) | 0.1 (7 %) | 2.0 | 0.2 | 0.0 |
| 2000–2010 | 1.8 (44 %) | 0.9 (21 %) | 1.5 (35 %) | 4.2 | 0.4 | 0.0 |
| 2010–2020 | 1.9 (25 %) | 3.2 (41 %) | 2.7 (34 %) | 7.8 | 0.8 | 0.0 |
| 1990–2020 | 3.6 (26 %) | 7.2 (51 %) | 3.2 (23 %) | 14.1 | 0.5 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/ushuaia/","bounds":[[-54.930743,-68.665821],[-53.42326,-66.804708]],"anios":[1990,2000,2010,2020],"gisd":{"1990":14.159779,"2000":14.810987,"2010":18.893575,"2020":27.447457},"corr":{"1990":20.008089,"2000":22.036626,"2010":26.216142,"2020":34.041448},"flujos":{"1990":{"bb":11.476771,"road":1.668861,"rem":{"on":0.788821,"ow":0.030252,"re":0.000872,"rx":0.194201},"add":{"cd":0.195945,"fa":3.58152,"rf":3.084992},"gisd":14.159779,"corr":20.008089},"2000":{"bb":12.180207,"road":1.62366,"rem":{"on":0.829261,"ow":0.030252,"re":0.000872,"rx":0.146735},"add":{"cd":1.275729,"fa":3.556765,"ma":0.218692,"rf":3.181572},"gisd":14.810987,"corr":22.036626},"2010":{"bb":15.483622,"road":2.116348,"rem":{"on":1.079504,"ow":0.03577,"re":0.001743,"rx":0.176587},"add":{"cd":1.785334,"fa":3.44198,"ma":0.224278,"rf":3.16458},"gisd":18.893575,"corr":26.216142},"2020":{"bb":22.282522,"road":3.222884,"rem":{"on":1.648771,"ow":0.063651,"re":0.000872,"rx":0.228756},"add":{"fa":3.309136,"ma":0.350728,"of":1.764446,"rf":3.111732},"gisd":27.447457,"corr":34.041448}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":1.273397,"ext":0.614749,"sal":0.144762,"amb":20.050606,"sac":0},"2000_2010":{"inf":1.838981,"ext":0.898226,"sal":1.451169,"amb":22.083513,"sac":0},"2010_2020":{"inf":1.9489,"ext":3.232994,"sal":2.659576,"amb":26.271889,"sac":0},"1990_2020":{"inf":3.627384,"ext":7.198393,"sal":3.236977,"amb":20.050606,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

