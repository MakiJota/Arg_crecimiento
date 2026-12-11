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
| corrected | 51.1 | 55.6 | 64.2 | 78.4 |
| difference | +8.3 | +7.3 | +4.4 | +3.0 |
| urban extent of the corrected layer | 52.3 | 59.9 | 70.0 | 90.1 |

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
| after rule 0 | 42.2 <small>(+0.8 / −1.3)</small> | 47.1 <small>(+0.7 / −1.8)</small> | 57.3 <small>(+0.9 / −3.2)</small> | 73.3 <small>(+4.0 / −5.9)</small> |
| after rule 1 | 42.1 <small>(+0.0 / −0.0)</small> | 47.1 <small>(+0.0 / −0.0)</small> | 57.3 <small>(+0.0 / −0.0)</small> | 73.3 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 46.4 <small>(+4.2 / −0.0)</small> | 51.4 <small>(+4.3 / −0.0)</small> | 61.2 <small>(+3.9 / −0.0)</small> | 78.3 <small>(+4.9 / −0.0)</small> |
| after rule 3 | 51.0 <small>(+0.0 / −0.6)</small> | 55.5 <small>(+0.0 / −0.8)</small> | 64.0 <small>(+0.0 / −1.7)</small> | 78.2 <small>(+0.0 / −2.7)</small> |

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
| 1990–2000 | 1.8 (40 %) | 0.6 (14 %) | 2.1 (46 %) | 4.5 | 0.5 | 0.0 |
| 2000–2010 | 3.0 (36 %) | 1.2 (14 %) | 4.2 (50 %) | 8.5 | 0.8 | 0.0 |
| 2010–2020 | 5.4 (38 %) | 3.6 (25 %) | 5.2 (37 %) | 14.2 | 1.4 | 0.0 |
| 1990–2020 | 6.1 (23 %) | 9.7 (36 %) | 11.4 (42 %) | 27.2 | 0.9 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/san_nicolas/","bounds":[[-33.722895,-60.561337],[-33.102722,-59.759571]],"anios":[1990,2000,2010,2020],"gisd":{"1990":42.785217,"2000":48.369677,"2010":59.75706,"2020":75.432155},"corr":{"1990":51.088743,"2000":55.640049,"2010":64.158665,"2020":78.384823},"flujos":{"1990":{"bb":35.319541,"road":5.535647,"rem":{"oc":0.128107,"on":1.162243,"ow":0.022532,"re":0.009925,"rx":0.607221},"add":{"cd":5.207473,"nc":0.783758,"rf":4.242324},"gisd":42.785217,"corr":51.088743},"2000":{"bb":39.678722,"road":6.144669,"rem":{"oc":0.201257,"on":1.565518,"ow":0.030642,"re":0.002705,"rx":0.746164},"add":{"cd":4.709517,"ma":0.188586,"nc":0.657371,"rf":4.261184},"gisd":48.369677,"corr":55.640049},"2010":{"bb":46.960383,"road":8.312734,"rem":{"oc":0.479467,"on":2.63702,"ow":0.048684,"re":0.002708,"rx":1.316065},"add":{"cd":3.509607,"ma":0.60912,"nc":0.901325,"rf":3.865496},"gisd":59.75706,"corr":64.158665},"2020":{"bb":55.947068,"road":11.426869,"rem":{"oc":1.228594,"on":4.514485,"ow":0.087493,"re":0.000904,"rx":2.226743},"add":{"cd":1.674424,"ma":0.407686,"nc":1.207828,"of":2.769318,"rf":4.951631},"gisd":75.432155,"corr":78.384823}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":1.818016,"ext":0.648897,"sal":2.072271,"amb":50.952703,"sac":0},"2000_2010":{"inf":3.035032,"ext":1.21371,"sal":4.247232,"amb":55.491888,"sac":0},"2010_2020":{"inf":5.404391,"ext":3.586134,"sal":5.19778,"amb":63.987863,"sac":0},"1990_2020":{"inf":6.130535,"ext":9.710672,"sal":11.382257,"amb":50.952703,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

