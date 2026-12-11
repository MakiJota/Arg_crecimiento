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
| corrected | 44.7 | 51.7 | 60.7 | 72.0 |
| difference | −59.9 | −63.6 | −79.5 | −95.7 |
| urban extent of the corrected layer | 39.7 | 46.1 | 56.9 | 73.1 |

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
| after rule 0 | 46.1 <small>(+6.3 / −64.8)</small> | 52.2 <small>(+6.3 / −69.3)</small> | 63.8 <small>(+7.5 / −83.8)</small> | 77.0 <small>(+8.7 / −99.4)</small> |
| after rule 1 | 46.1 <small>(+0.0 / −0.0)</small> | 52.2 <small>(+0.0 / −0.0)</small> | 63.8 <small>(+0.0 / −0.0)</small> | 77.0 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 50.7 <small>(+4.6 / −0.0)</small> | 56.6 <small>(+4.4 / −0.0)</small> | 67.8 <small>(+4.0 / −0.0)</small> | 79.6 <small>(+2.7 / −0.0)</small> |
| after rule 3 | 44.7 <small>(+0.0 / −6.9)</small> | 51.6 <small>(+0.0 / −7.8)</small> | 60.7 <small>(+0.0 / −11.9)</small> | 71.9 <small>(+0.0 / −12.2)</small> |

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
| 1990–2000 | 2.3 (33 %) | 2.7 (38 %) | 2.0 (29 %) | 7.0 | 0.7 | 0.0 |
| 2000–2010 | 2.6 (29 %) | 2.7 (30 %) | 3.8 (42 %) | 9.0 | 0.9 | 0.0 |
| 2010–2020 | 3.7 (33 %) | 2.6 (23 %) | 5.0 (44 %) | 11.3 | 1.1 | 0.0 |
| 1990–2020 | 4.8 (17 %) | 12.5 (46 %) | 10.0 (37 %) | 27.3 | 0.9 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/rawson/","bounds":[[-43.874256,-66.556483],[-42.742645,-64.258322]],"anios":[1990,2000,2010,2020],"gisd":{"1990":104.630865,"2000":115.259865,"2010":140.180036,"2020":167.71627},"corr":{"1990":44.729751,"2000":51.706586,"2010":60.725656,"2020":72.023272},"flujos":{"1990":{"bb":25.475368,"road":7.486012,"rem":{"oc":30.493192,"on":34.157118,"ow":0.125929,"re":0.002699,"rx":6.890546},"add":{"cd":0.848987,"fa":6.323768,"rf":4.595616},"gisd":104.630865,"corr":44.729751},"2000":{"bb":30.645445,"road":8.516594,"rem":{"oc":32.138448,"on":36.987242,"ow":0.134928,"re":0.001799,"rx":6.835409},"add":{"cd":0.831115,"fa":6.318355,"ma":0.962558,"rf":4.432518},"gisd":115.259865,"corr":51.706586},"2010":{"bb":37.178808,"road":10.982354,"rem":{"oc":38.049168,"on":45.377895,"ow":0.25036,"re":0.000899,"rx":8.340552},"add":{"cd":0.20872,"fa":7.493174,"ma":0.897848,"rf":3.964752},"gisd":140.180036,"corr":60.725656},"2020":{"bb":44.466117,"road":15.279984,"rem":{"oc":42.67691,"on":55.787538,"ow":0.477168,"re":0.001799,"rx":9.026753},"add":{"fa":7.435556,"ma":0.927622,"of":1.250511,"rf":2.663482},"gisd":167.71627,"corr":72.023272}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":2.292902,"ext":2.683421,"sal":1.997613,"amb":44.711181,"sac":0},"2000_2010":{"inf":2.579728,"ext":2.67212,"sal":3.763509,"amb":51.685117,"sac":0},"2010_2020":{"inf":3.676042,"ext":2.640328,"sal":4.976593,"amb":60.700474,"sac":0},"1990_2020":{"inf":4.759727,"ext":12.515428,"sal":10.007102,"amb":44.711181,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

