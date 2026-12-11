---
title: "Río Gallegos"
parent: "Agglomerations"
permalink: /reglas/rio_gallegos/
---


# Río Gallegos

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
| GISD30 | 13.6 | 16.1 | 20.2 | 28.0 |
| corrected | 16.8 | 19.2 | 22.4 | 31.1 |
| difference | +3.2 | +3.2 | +2.1 | +3.1 |
| urban extent of the corrected layer | 19.8 | 21.5 | 24.6 | 36.2 |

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
| start (GISD30) | 13.7 | 16.2 | 20.3 | 28.1 |
| after rule 0 | 15.6 <small>(+3.2 / −1.3)</small> | 17.5 <small>(+3.2 / −1.8)</small> | 21.1 <small>(+3.1 / −2.3)</small> | 29.2 <small>(+3.9 / −2.8)</small> |
| after rule 1 | 15.6 <small>(+0.0 / −0.0)</small> | 17.5 <small>(+0.0 / −0.0)</small> | 21.1 <small>(+0.0 / −0.0)</small> | 29.2 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 16.8 <small>(+1.2 / −0.0)</small> | 18.7 <small>(+1.2 / −0.0)</small> | 22.4 <small>(+1.2 / −0.0)</small> | 31.6 <small>(+2.4 / −0.0)</small> |
| after rule 3 | 16.9 <small>(+0.0 / −0.3)</small> | 19.3 <small>(+0.0 / −0.2)</small> | 22.4 <small>(+0.0 / −0.4)</small> | 31.2 <small>(+0.0 / −0.7)</small> |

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
| 1990–2000 | 1.0 (40 %) | 0.8 (33 %) | 0.6 (27 %) | 2.4 | 0.2 | 0.0 |
| 2000–2010 | 1.5 (49 %) | 0.8 (26 %) | 0.8 (25 %) | 3.1 | 0.3 | 0.0 |
| 2010–2020 | 1.5 (17 %) | 1.4 (16 %) | 5.9 (67 %) | 8.8 | 0.9 | 0.0 |
| 1990–2020 | 2.4 (17 %) | 4.8 (34 %) | 7.1 (50 %) | 14.4 | 0.5 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/rio_gallegos/","bounds":[[-52.419726,-70.025885],[-51.559539,-68.30796]],"anios":[1990,2000,2010,2020],"gisd":{"1990":13.561424,"2000":16.061864,"2010":20.221341,"2020":27.989411},"corr":{"1990":16.790289,"2000":19.213309,"2010":22.356943,"2020":31.12732},"flujos":{"1990":{"bb":10.779137,"road":1.241278,"rem":{"oc":0.015526,"on":1.166779,"ow":0.051127,"re":0.001827,"rx":0.305749},"add":{"cd":0.421029,"fa":3.186916,"rf":1.161928},"gisd":13.561424,"corr":16.790289},"2000":{"bb":12.520358,"road":1.614688,"rem":{"oc":0.015526,"on":1.660712,"ow":0.054777,"rx":0.195803},"add":{"cd":0.660169,"fa":3.153093,"ma":0.076768,"rf":1.188233},"gisd":16.061864,"corr":19.213309},"2010":{"bb":15.837784,"road":1.90652,"rem":{"oc":0.031052,"on":2.049989,"ow":0.121414,"re":0.001828,"rx":0.272755},"add":{"cd":0.247481,"fa":3.126583,"ma":0.018265,"rf":1.22031},"gisd":20.221341,"corr":22.356943},"2020":{"bb":21.618868,"road":3.225585,"rem":{"oc":0.039272,"on":2.463068,"ow":0.178931,"re":0.000913,"rx":0.462773},"add":{"fa":3.101948,"ma":0.006366,"of":0.777171,"rf":2.397381},"gisd":27.989411,"corr":31.12732}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":0.975104,"ext":0.803666,"sal":0.647993,"amb":16.815993,"sac":0},"2000_2010":{"inf":1.541363,"ext":0.81775,"sal":0.789338,"amb":19.242755,"sac":0},"2010_2020":{"inf":1.477433,"ext":1.429861,"sal":5.876541,"amb":22.391207,"sac":0},"1990_2020":{"inf":2.370937,"ext":4.844822,"sal":7.14329,"amb":16.815993,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

