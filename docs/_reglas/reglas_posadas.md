---
title: "Posadas"
parent: "Agglomerations"
permalink: /reglas/posadas/
---


# Posadas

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
| GISD30 | 27.6 | 37.1 | 57.2 | 87.5 |
| corrected | 42.5 | 55.3 | 75.3 | 96.2 |
| difference | +14.9 | +18.2 | +18.1 | +8.7 |
| urban extent of the corrected layer | 44.0 | 56.9 | 83.2 | 108.8 |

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
| start (GISD30) | 27.5 | 36.9 | 57.0 | 87.1 |
| after rule 0 | 27.2 <small>(+0.6 / −0.9)</small> | 36.3 <small>(+0.5 / −1.1)</small> | 55.1 <small>(+0.1 / −2.0)</small> | 84.1 <small>(+3.4 / −6.5)</small> |
| after rule 1 | 27.2 <small>(+0.0 / −0.0)</small> | 36.3 <small>(+0.0 / −0.0)</small> | 55.1 <small>(+0.0 / −0.0)</small> | 84.1 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 36.2 <small>(+9.0 / −0.0)</small> | 47.9 <small>(+11.7 / −0.0)</small> | 68.4 <small>(+13.4 / −0.0)</small> | 91.6 <small>(+7.5 / −0.0)</small> |
| after rule 3 | 42.3 <small>(+0.0 / −0.0)</small> | 55.1 <small>(+0.0 / −0.0)</small> | 75.0 <small>(+0.0 / −0.1)</small> | 95.8 <small>(+0.0 / −0.5)</small> |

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
| 1990–2000 | 3.9 (31 %) | 5.5 (43 %) | 3.3 (26 %) | 12.8 | 1.3 | 0.0 |
| 2000–2010 | 3.2 (16 %) | 14.5 (72 %) | 2.3 (12 %) | 19.9 | 2.0 | 0.0 |
| 2010–2020 | 7.4 (35 %) | 3.1 (15 %) | 10.3 (50 %) | 20.8 | 2.1 | 0.0 |
| 1990–2020 | 6.6 (12 %) | 33.8 (63 %) | 13.2 (25 %) | 53.5 | 1.8 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/posadas/","bounds":[[-27.76143,-56.084269],[-27.261872,-55.499701]],"anios":[1990,2000,2010,2020],"gisd":{"1990":27.588551,"2000":37.056271,"2010":57.214658,"2020":87.499641},"corr":{"1990":42.482055,"2000":55.290858,"2010":75.309115,"2020":96.19321},"flujos":{"1990":{"bb":23.868475,"road":2.867442,"rem":{"oc":0.079594,"on":0.744995,"ow":0.009055,"re":0.000905,"rx":0.018085},"add":{"cd":6.129638,"nc":0.60058,"rf":9.01592},"gisd":27.588551,"corr":42.482055},"2000":{"bb":32.571764,"road":3.424596,"rem":{"oc":0.09045,"on":0.954971,"ow":0.014489},"add":{"cd":6.630975,"ma":0.453308,"nc":0.509962,"rf":11.700252},"gisd":37.056271,"corr":55.290858},"2010":{"bb":50.663765,"road":4.587919,"rem":{"oc":0.14744,"on":1.704173,"ow":0.040753,"re":0.001809,"rx":0.068799},"add":{"cd":5.939007,"ma":0.616159,"nc":0.095114,"rf":13.407151},"gisd":57.214658,"corr":75.309115},"2020":{"bb":72.341789,"road":8.565921,"rem":{"oc":0.502779,"on":5.542343,"ow":0.190135,"re":0.004525,"rx":0.352149},"add":{"cd":3.776126,"ma":0.535599,"nc":0.016307,"of":3.401512,"rf":7.555956},"gisd":87.499641,"corr":96.19321}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":3.926551,"ext":5.488652,"sal":3.344068,"amb":42.31755,"sac":0},"2000_2010":{"inf":3.153784,"ext":14.455105,"sal":2.331984,"amb":55.07682,"sac":0},"2010_2020":{"inf":7.371768,"ext":3.118767,"sal":10.312848,"amb":75.017693,"sac":0},"1990_2020":{"inf":6.552884,"ext":33.764747,"sal":13.185895,"amb":42.31755,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

