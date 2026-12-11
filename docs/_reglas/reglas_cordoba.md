---
title: "Gran Córdoba"
parent: "Agglomerations"
permalink: /reglas/cordoba/
---


# Gran Córdoba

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
| GISD30 | 198.3 | 224.5 | 315.4 | 438.0 |
| corrected | 242.3 | 280.8 | 348.9 | 464.7 |
| difference | +44.0 | +56.4 | +33.5 | +26.7 |
| urban extent of the corrected layer | 255.1 | 281.1 | 384.9 | 539.9 |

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
| start (GISD30) | 197.5 | 223.6 | 314.2 | 436.3 |
| after rule 0 | 192.9 <small>(+0.3 / −4.9)</small> | 217.7 <small>(+0.2 / −6.0)</small> | 304.3 <small>(+0.1 / −10.0)</small> | 427.8 <small>(+13.2 / −21.7)</small> |
| after rule 1 | 192.9 <small>(+0.0 / −0.0)</small> | 217.7 <small>(+0.0 / −0.0)</small> | 304.2 <small>(+0.0 / −0.0)</small> | 427.8 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 214.6 <small>(+21.7 / −0.0)</small> | 242.4 <small>(+24.7 / −0.0)</small> | 332.3 <small>(+28.0 / −0.0)</small> | 459.4 <small>(+31.6 / −0.0)</small> |
| after rule 3 | 241.3 <small>(+0.0 / −1.4)</small> | 279.7 <small>(+0.0 / −1.7)</small> | 347.5 <small>(+0.0 / −5.9)</small> | 462.8 <small>(+0.0 / −10.8)</small> |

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
| 1990–2000 | 14.5 (38 %) | 10.2 (27 %) | 13.6 (35 %) | 38.4 | 3.8 | 0.0 |
| 2000–2010 | 14.7 (22 %) | 13.2 (19 %) | 40.0 (59 %) | 67.9 | 6.8 | 0.0 |
| 2010–2020 | 37.1 (32 %) | 27.5 (24 %) | 50.8 (44 %) | 115.4 | 11.5 | 0.0 |
| 1990–2020 | 34.4 (16 %) | 91.4 (41 %) | 95.8 (43 %) | 221.7 | 7.4 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/cordoba/","bounds":[[-32.033469,-64.824981],[-30.738277,-63.683724]],"anios":[1990,2000,2010,2020],"gisd":{"1990":198.288306,"2000":224.461553,"2010":315.445632,"2020":438.008176},"corr":{"1990":242.323435,"2000":280.846956,"2010":348.908886,"2020":464.66876},"flujos":{"1990":{"bb":175.326561,"road":16.75633,"rem":{"oc":0.058695,"on":4.448999,"ow":0.260528,"re":0.017219,"rx":1.419975},"add":{"cd":28.184048,"nc":0.288304,"rf":21.768191},"gisd":198.288306,"corr":242.323435},"2000":{"bb":196.832106,"road":20.248404,"rem":{"oc":0.080404,"on":5.347441,"ow":0.287655,"re":0.010867,"rx":1.654677},"add":{"cd":37.746713,"ma":1.050158,"nc":0.161785,"rf":24.80779},"gisd":224.461553,"corr":280.846956},"2010":{"bb":268.906568,"road":32.309955,"rem":{"oc":0.13115,"on":9.085576,"ow":0.388119,"re":0.024465,"rx":4.5998},"add":{"cd":18.084269,"ma":1.35336,"nc":0.079536,"rf":28.175199},"gisd":315.445632,"corr":348.908886},"2020":{"bb":358.395063,"road":49.720149,"rem":{"oc":0.547388,"on":20.072066,"ow":0.578465,"re":0.026239,"rx":8.668806},"add":{"cd":8.923795,"ma":2.591414,"nc":0.010846,"of":13.214345,"rf":31.813148},"gisd":438.008176,"corr":464.66876}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":14.544164,"ext":10.246005,"sal":13.614664,"amb":241.577867,"sac":0},"2000_2010":{"inf":14.673517,"ext":13.173558,"sal":40.005047,"amb":279.982699,"sac":0},"2010_2020":{"inf":37.144175,"ext":27.505952,"sal":50.753179,"amb":347.834821,"sac":0},"1990_2020":{"inf":34.415604,"ext":91.437119,"sal":95.807538,"amb":241.577867,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

