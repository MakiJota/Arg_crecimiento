---
title: "Río Cuarto"
parent: "Agglomerations"
permalink: /reglas/rio_cuarto/
---


# Río Cuarto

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
| GISD30 | 16.3 | 18.7 | 30.2 | 42.2 |
| corrected | 33.5 | 36.9 | 44.5 | 54.8 |
| difference | +17.3 | +18.2 | +14.3 | +12.6 |
| urban extent of the corrected layer | 30.1 | 33.4 | 45.8 | 59.6 |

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
| start (GISD30) | 16.2 | 18.6 | 30.1 | 42.1 |
| after rule 0 | 17.6 <small>(+1.8 / −0.4)</small> | 20.0 <small>(+1.9 / −0.6)</small> | 30.6 <small>(+1.8 / −1.3)</small> | 45.7 <small>(+6.5 / −3.0)</small> |
| after rule 1 | 17.6 <small>(+0.0 / −0.0)</small> | 20.0 <small>(+0.0 / −0.0)</small> | 30.6 <small>(+0.0 / −0.0)</small> | 45.7 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 23.5 <small>(+5.9 / −0.0)</small> | 26.1 <small>(+6.1 / −0.0)</small> | 38.3 <small>(+7.7 / −0.0)</small> | 50.9 <small>(+5.2 / −0.0)</small> |
| after rule 3 | 33.4 <small>(+0.0 / −0.1)</small> | 36.7 <small>(+0.0 / −0.2)</small> | 44.4 <small>(+0.0 / −0.7)</small> | 54.7 <small>(+0.0 / −2.0)</small> |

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
| 1990–2000 | 1.3 (40 %) | 1.2 (37 %) | 0.8 (23 %) | 3.3 | 0.3 | 0.0 |
| 2000–2010 | 2.7 (36 %) | 2.0 (26 %) | 2.9 (38 %) | 7.7 | 0.8 | 0.0 |
| 2010–2020 | 4.0 (39 %) | 3.3 (32 %) | 3.0 (29 %) | 10.3 | 1.0 | 0.0 |
| 1990–2020 | 4.2 (20 %) | 11.7 (55 %) | 5.3 (25 %) | 21.2 | 0.7 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/rio_cuarto/","bounds":[[-33.42475,-64.663351],[-32.778368,-63.96812]],"anios":[1990,2000,2010,2020],"gisd":{"1990":16.27101,"2000":18.707276,"2010":30.220113,"2020":42.239806},"corr":{"1990":33.530806,"2000":36.87313,"2010":44.547104,"2020":54.832597},"flujos":{"1990":{"bb":14.008389,"road":1.749697,"rem":{"oc":0.003611,"on":0.395613,"ow":0.005418,"re":0.001807,"rx":0.106474},"add":{"cd":10.031797,"nc":1.845166,"rf":5.895757},"gisd":16.27101,"corr":33.530806},"2000":{"bb":16.03197,"road":1.996244,"rem":{"oc":0.003611,"on":0.517534,"ow":0.009933,"rx":0.147984},"add":{"cd":10.713035,"ma":0.079461,"nc":1.89096,"rf":6.161459},"gisd":18.707276,"corr":36.87313},"2010":{"bb":25.478291,"road":2.995279,"rem":{"oc":0.01264,"on":1.152486,"ow":0.057795,"re":0.000904,"rx":0.522718},"add":{"cd":6.484752,"ma":0.099326,"nc":1.771214,"rf":7.71824},"gisd":30.220113,"corr":44.547104},"2020":{"bb":33.140834,"road":4.843765,"rem":{"oc":0.111148,"on":2.479232,"ow":0.197784,"re":0.000903,"rx":1.466139},"add":{"cd":4.526055,"ma":0.573463,"nc":1.003158,"of":5.535904,"rf":5.209418},"gisd":42.239806,"corr":54.832597}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":1.34819,"ext":1.218604,"sal":0.766463,"amb":33.439914,"sac":0},"2000_2010":{"inf":2.734768,"ext":1.989182,"sal":2.929211,"amb":36.773172,"sac":0},"2010_2020":{"inf":3.990751,"ext":3.308103,"sal":2.958736,"amb":44.426332,"sac":0},"1990_2020":{"inf":4.244981,"ext":11.731854,"sal":5.267172,"amb":33.439914,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

