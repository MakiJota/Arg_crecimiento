---
title: "Gran Paraná"
parent: "Agglomerations"
permalink: /reglas/parana/
---


# Gran Paraná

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
| GISD30 | 35.2 | 43.1 | 56.0 | 74.7 |
| corrected | 39.5 | 49.1 | 60.5 | 80.8 |
| difference | +4.3 | +6.1 | +4.5 | +6.1 |
| urban extent of the corrected layer | 41.0 | 49.7 | 66.4 | 92.5 |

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
| start (GISD30) | 35.1 | 43.0 | 55.9 | 74.6 |
| after rule 0 | 35.0 <small>(+1.0 / −1.0)</small> | 42.1 <small>(+0.7 / −1.6)</small> | 54.1 <small>(+0.7 / −2.5)</small> | 72.2 <small>(+2.1 / −4.4)</small> |
| after rule 1 | 35.0 <small>(+0.0 / −0.0)</small> | 42.1 <small>(+0.0 / −0.0)</small> | 54.1 <small>(+0.0 / −0.0)</small> | 72.2 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 38.1 <small>(+3.1 / −0.0)</small> | 46.0 <small>(+3.9 / −0.0)</small> | 59.8 <small>(+5.7 / −0.0)</small> | 80.6 <small>(+8.3 / −0.0)</small> |
| after rule 3 | 39.4 <small>(+0.0 / −0.3)</small> | 49.0 <small>(+0.0 / −0.3)</small> | 60.4 <small>(+0.0 / −1.0)</small> | 80.6 <small>(+0.0 / −1.7)</small> |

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
| 1990–2000 | 4.2 (44 %) | 2.6 (27 %) | 2.8 (29 %) | 9.7 | 1.0 | 0.0 |
| 2000–2010 | 3.3 (29 %) | 3.1 (27 %) | 4.9 (43 %) | 11.3 | 1.1 | 0.0 |
| 2010–2020 | 7.4 (36 %) | 7.1 (35 %) | 5.7 (28 %) | 20.2 | 2.0 | 0.0 |
| 1990–2020 | 6.5 (16 %) | 25.0 (61 %) | 9.8 (24 %) | 41.2 | 1.4 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/parana/","bounds":[[-31.969008,-60.724829],[-31.261671,-60.010831]],"anios":[1990,2000,2010,2020],"gisd":{"1990":35.197746,"2000":43.08852,"2010":55.979286,"2020":74.719819},"corr":{"1990":39.459486,"2000":49.148279,"2010":60.495639,"2020":80.790514},"flujos":{"1990":{"bb":30.141141,"road":3.762893,"rem":{"oc":0.001802,"on":0.99768,"ow":0.008103,"rx":0.286127},"add":{"cd":1.471483,"nc":0.964028,"rf":3.119941},"gisd":35.197746,"corr":39.459486},"2000":{"bb":36.631642,"road":4.692921,"rem":{"oc":0.008086,"on":1.456267,"ow":0.009003,"re":0.0045,"rx":0.2861},"add":{"cd":3.076113,"ma":0.118837,"nc":0.748153,"rf":3.880612},"gisd":43.08852,"corr":49.148279},"2010":{"bb":46.768675,"road":6.112797,"rem":{"oc":0.019792,"on":2.365638,"ow":0.018907,"re":0.0009,"rx":0.692577},"add":{"cd":0.910479,"ma":0.256498,"nc":0.710311,"rf":5.736878},"gisd":55.979286,"corr":60.495639},"2020":{"bb":60.782705,"road":8.314664,"rem":{"oc":0.048604,"on":4.26668,"ow":0.045021,"rx":1.262144},"add":{"cd":0.920269,"ma":0.363579,"nc":0.196261,"of":1.870039,"rf":8.342996},"gisd":74.719819,"corr":80.790514}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":4.217983,"ext":2.601802,"sal":2.83996,"amb":39.341037,"sac":0},"2000_2010":{"inf":3.313552,"ext":3.084401,"sal":4.915398,"amb":49.000782,"sac":0},"2010_2020":{"inf":7.354592,"ext":7.141293,"sal":5.738165,"amb":60.314134,"sac":0},"1990_2020":{"inf":6.454881,"ext":24.967829,"sal":9.784437,"amb":39.341037,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

