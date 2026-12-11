---
title: "Rawson - Trelew"
parent: "Agglomerations"
permalink: /reglas/rawson/
---


# Rawson - Trelew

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
| GISD30 | 104.6 | 115.3 | 140.2 | 167.7 |
| corrected | 39.0 | 45.6 | 53.2 | 64.8 |
| difference | −65.6 | −69.7 | −87.0 | −102.9 |
| urban extent of the corrected layer | 32.1 | 37.5 | 46.0 | 62.6 |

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
| start (GISD30) | 104.6 | 115.2 | 140.1 | 167.7 |
| after rule 0 | 40.7 <small>(+0.9 / −64.8)</small> | 46.0 <small>(+0.1 / −69.3)</small> | 56.4 <small>(+0.0 / −83.8)</small> | 69.7 <small>(+1.4 / −99.4)</small> |
| after rule 1 | 40.7 <small>(+0.0 / −0.0)</small> | 46.0 <small>(+0.0 / −0.0)</small> | 56.4 <small>(+0.0 / −0.0)</small> | 69.7 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 44.9 <small>(+4.2 / −0.0)</small> | 50.0 <small>(+4.0 / −0.0)</small> | 59.7 <small>(+3.3 / −0.0)</small> | 71.8 <small>(+2.2 / −0.0)</small> |
| after rule 3 | 39.0 <small>(+0.0 / −6.8)</small> | 45.5 <small>(+0.0 / −8.0)</small> | 53.2 <small>(+0.0 / −11.1)</small> | 64.8 <small>(+0.0 / −12.4)</small> |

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
| 1990–2000 | 1.9 (28 %) | 2.7 (41 %) | 2.0 (31 %) | 6.5 | 0.7 | 0.0 |
| 2000–2010 | 2.4 (32 %) | 1.4 (18 %) | 3.8 (50 %) | 7.6 | 0.8 | 0.0 |
| 2010–2020 | 3.5 (30 %) | 3.0 (25 %) | 5.1 (44 %) | 11.6 | 1.2 | 0.0 |
| 1990–2020 | 4.2 (16 %) | 11.4 (44 %) | 10.2 (40 %) | 25.8 | 0.9 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/rawson/","bounds":[[-43.874256,-66.556483],[-42.742645,-64.258322]],"anios":[1990,2000,2010,2020],"gisd":{"1990":104.630865,"2000":115.259865,"2010":140.180036,"2020":167.71627},"corr":{"1990":39.028549,"2000":45.581003,"2010":53.213784,"2020":64.830441},"flujos":{"1990":{"bb":25.537413,"road":7.486012,"rem":{"oc":30.493192,"on":34.15442,"ow":0.125929,"re":0.002699,"rx":6.831199},"add":{"cd":0.902109,"nc":0.854245,"rf":4.248769},"gisd":104.630865,"corr":39.028549},"2000":{"bb":30.658121,"road":8.516594,"rem":{"oc":32.138448,"on":36.986347,"ow":0.134928,"re":0.0009,"rx":6.824528},"add":{"cd":1.126619,"ma":1.149731,"nc":0.137654,"rf":3.992284},"gisd":115.259865,"corr":45.581003},"2010":{"bb":37.244627,"road":10.982354,"rem":{"oc":38.049168,"on":45.379703,"ow":0.25036,"rx":8.273824},"add":{"cd":0.477149,"ma":1.15613,"nc":0.042288,"rf":3.311235},"gisd":140.180036,"corr":53.213784},"2020":{"bb":44.375332,"road":15.279984,"rem":{"oc":42.67691,"on":55.837041,"ow":0.476269,"re":0.005402,"rx":9.065332},"add":{"cd":0.517236,"ma":1.125631,"nc":0.118018,"of":1.250511,"rf":2.163729},"gisd":167.71627,"corr":64.830441}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":1.852228,"ext":2.653894,"sal":2.043605,"amb":39.012424,"sac":0},"2000_2010":{"inf":2.425877,"ext":1.395198,"sal":3.808562,"amb":45.562152,"sac":0},"2010_2020":{"inf":3.514156,"ext":2.951074,"sal":5.146645,"amb":53.19179,"sac":0},"1990_2020":{"inf":4.222741,"ext":11.356119,"sal":10.212381,"amb":39.012424,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

