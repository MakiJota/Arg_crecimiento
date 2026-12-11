---
title: "Jujuy - Palpalá"
parent: "Agglomerations"
permalink: /reglas/jujuy/
---


# Jujuy - Palpalá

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
| GISD30 | 22.5 | 30.5 | 46.4 | 97.8 |
| corrected | 37.7 | 47.1 | 59.8 | 89.6 |
| difference | +15.2 | +16.6 | +13.4 | −8.2 |
| urban extent of the corrected layer | 32.6 | 40.5 | 54.6 | 97.9 |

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
| start (GISD30) | 22.4 | 30.3 | 46.2 | 97.5 |
| after rule 0 | 22.2 <small>(+1.4 / −1.6)</small> | 27.6 <small>(+0.5 / −3.2)</small> | 40.0 <small>(+0.5 / −6.7)</small> | 80.4 <small>(+3.8 / −20.9)</small> |
| after rule 1 | 22.2 <small>(+0.0 / −0.0)</small> | 27.6 <small>(+0.0 / −0.0)</small> | 40.0 <small>(+0.0 / −0.0)</small> | 80.4 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 28.3 <small>(+6.1 / −0.0)</small> | 34.5 <small>(+6.9 / −0.0)</small> | 47.2 <small>(+7.2 / −0.0)</small> | 86.3 <small>(+6.0 / −0.0)</small> |
| after rule 3 | 37.6 <small>(+0.0 / −0.0)</small> | 46.9 <small>(+0.0 / −0.0)</small> | 59.6 <small>(+0.0 / −0.2)</small> | 89.3 <small>(+0.0 / −2.4)</small> |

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
| 1990–2000 | 1.6 (17 %) | 1.5 (16 %) | 6.2 (67 %) | 9.3 | 0.9 | 0.0 |
| 2000–2010 | 1.7 (14 %) | 6.6 (52 %) | 4.4 (35 %) | 12.7 | 1.3 | 0.0 |
| 2010–2020 | 5.4 (18 %) | 11.3 (38 %) | 13.0 (44 %) | 29.7 | 3.0 | 0.0 |
| 1990–2020 | 3.7 (7 %) | 30.1 (58 %) | 17.9 (35 %) | 51.7 | 1.7 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/jujuy/","bounds":[[-24.562309,-65.796542],[-23.881073,-64.910732]],"anios":[1990,2000,2010,2020],"gisd":{"1990":22.528082,"2000":30.451098,"2010":46.360404,"2020":97.833958},"corr":{"1990":37.72208,"2000":47.053259,"2010":59.796621,"2020":89.62145},"flujos":{"1990":{"bb":18.959002,"road":1.931636,"rem":{"oc":0.176567,"on":1.285904,"ow":0.140649,"re":0.000903,"rx":0.033421},"add":{"cd":9.326143,"nc":1.39236,"rf":6.112939},"gisd":22.528082,"corr":37.72208},"2000":{"bb":24.841409,"road":2.423479,"rem":{"oc":0.2135,"on":2.632844,"ow":0.317317,"re":0.000902,"rx":0.021645},"add":{"cd":12.197588,"ma":0.231978,"nc":0.469603,"rf":6.889202},"gisd":30.451098,"corr":47.053259},"2010":{"bb":35.963916,"road":3.680163,"rem":{"oc":0.346833,"on":5.440329,"ow":0.793083,"re":0.006316,"rx":0.129764},"add":{"cd":12.233437,"ma":0.239166,"nc":0.49393,"rf":7.186009},"gisd":46.360404,"corr":59.796621},"2020":{"bb":65.589133,"road":9.760309,"rem":{"oc":1.071471,"on":17.712986,"ow":2.040812,"rx":1.659248},"add":{"cd":4.345084,"ma":0.149632,"nc":0.117376,"of":3.662353,"rf":5.997563},"gisd":97.833958,"corr":89.62145}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":1.562354,"ext":1.521619,"sal":6.205689,"amb":37.554359,"sac":0},"2000_2010":{"inf":1.740957,"ext":6.55943,"sal":4.386367,"amb":46.844021,"sac":0},"2010_2020":{"inf":5.384017,"ext":11.298484,"sal":13.009876,"amb":59.530776,"sac":0},"1990_2020":{"inf":3.673893,"ext":30.082743,"sal":17.912158,"amb":37.554359,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

