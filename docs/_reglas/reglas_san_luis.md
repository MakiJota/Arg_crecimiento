---
title: "San Luis - El Chorrillo"
parent: "Agglomerations"
permalink: /reglas/san_luis/
---


# San Luis - El Chorrillo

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
| GISD30 | 14.4 | 20.7 | 36.4 | 49.3 |
| corrected | 21.6 | 32.0 | 42.1 | 56.1 |
| difference | +7.3 | +11.3 | +5.8 | +6.8 |
| urban extent of the corrected layer | 24.6 | 31.8 | 49.3 | 68.7 |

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
| start (GISD30) | 14.3 | 20.6 | 36.3 | 49.1 |
| after rule 0 | 15.9 <small>(+1.7 / −0.1)</small> | 22.1 <small>(+1.7 / −0.3)</small> | 36.8 <small>(+1.7 / −1.2)</small> | 51.7 <small>(+4.2 / −1.6)</small> |
| after rule 1 | 15.9 <small>(+0.0 / −0.0)</small> | 22.1 <small>(+0.0 / −0.0)</small> | 36.8 <small>(+0.0 / −0.0)</small> | 51.7 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 20.9 <small>(+5.0 / −0.0)</small> | 26.3 <small>(+4.2 / −0.0)</small> | 41.2 <small>(+4.4 / −0.0)</small> | 56.1 <small>(+4.5 / −0.0)</small> |
| after rule 3 | 21.6 <small>(+0.0 / −0.4)</small> | 31.9 <small>(+0.0 / −0.6)</small> | 42.1 <small>(+0.0 / −0.9)</small> | 56.0 <small>(+0.0 / −0.8)</small> |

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
| 1990–2000 | 1.2 (12 %) | 7.6 (74 %) | 1.5 (15 %) | 10.3 | 1.0 | 0.0 |
| 2000–2010 | 1.8 (18 %) | 1.0 (9 %) | 7.4 (73 %) | 10.1 | 1.0 | 0.0 |
| 2010–2020 | 3.7 (27 %) | 4.7 (34 %) | 5.5 (39 %) | 13.9 | 1.4 | 0.0 |
| 1990–2020 | 3.2 (9 %) | 14.3 (42 %) | 16.8 (49 %) | 34.3 | 1.1 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/san_luis/","bounds":[[-33.597639,-66.676998],[-33.008954,-65.918751]],"anios":[1990,2000,2010,2020],"gisd":{"1990":14.352065,"2000":20.677184,"2010":36.380564,"2020":49.250533},"corr":{"1990":21.643002,"2000":32.003529,"2010":42.142048,"2020":56.082866},"flujos":{"1990":{"bb":12.998751,"road":0.848786,"rem":{"on":0.129767,"ow":0.003607,"re":0.001803,"rx":0.369351},"add":{"cd":1.032803,"fa":1.707033,"rf":5.055629},"gisd":14.352065,"corr":21.643002},"2000":{"bb":18.483947,"road":1.418401,"rem":{"on":0.23702,"ow":0.009016,"rx":0.5288},"add":{"cd":5.85038,"fa":1.707033,"ma":0.289336,"rf":4.254431},"gisd":20.677184,"corr":32.003529},"2010":{"bb":31.359862,"road":3.171729,"rem":{"oc":0.018959,"on":0.989414,"ow":0.088299,"rx":0.7523},"add":{"cd":1.3491,"fa":1.681788,"ma":0.203714,"rf":4.375855},"gisd":36.380564,"corr":42.142048},"2020":{"bb":42.614714,"road":4.418115,"rem":{"oc":0.027994,"on":1.395929,"ow":0.11624,"re":0.001804,"rx":0.675737},"add":{"fa":1.674575,"ma":0.386808,"of":2.525568,"rf":4.463086},"gisd":49.250533,"corr":56.082866}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":1.217104,"ext":7.600232,"sal":1.515468,"amb":21.585117,"sac":0},"2000_2010":{"inf":1.793004,"ext":0.953992,"sal":7.36432,"amb":31.917921,"sac":0},"2010_2020":{"inf":3.703167,"ext":4.718048,"sal":5.482269,"amb":42.029237,"sac":0},"1990_2020":{"inf":3.238369,"ext":14.347296,"sal":16.761939,"amb":21.585117,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

