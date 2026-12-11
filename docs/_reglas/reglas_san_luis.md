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
| corrected | 20.0 | 31.1 | 41.3 | 57.6 |
| difference | +5.7 | +10.4 | +5.0 | +8.4 |
| urban extent of the corrected layer | 22.3 | 30.4 | 47.2 | 66.4 |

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
| after rule 0 | 14.3 <small>(+0.1 / −0.1)</small> | 21.4 <small>(+1.0 / −0.3)</small> | 35.5 <small>(+0.3 / −1.2)</small> | 50.6 <small>(+3.1 / −1.6)</small> |
| after rule 1 | 14.3 <small>(+0.0 / −0.0)</small> | 21.4 <small>(+0.0 / −0.0)</small> | 35.5 <small>(+0.0 / −0.0)</small> | 50.6 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 19.2 <small>(+4.9 / −0.0)</small> | 25.6 <small>(+4.2 / −0.0)</small> | 39.7 <small>(+4.2 / −0.0)</small> | 54.8 <small>(+4.2 / −0.0)</small> |
| after rule 3 | 20.0 <small>(+0.0 / −0.4)</small> | 31.0 <small>(+0.0 / −0.6)</small> | 41.3 <small>(+0.0 / −0.9)</small> | 57.5 <small>(+0.0 / −0.8)</small> |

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
| 1990–2000 | 1.3 (12 %) | 7.9 (72 %) | 1.8 (17 %) | 11.1 | 1.1 | 0.0 |
| 2000–2010 | 1.7 (17 %) | 1.0 (10 %) | 7.5 (73 %) | 10.2 | 1.0 | 0.0 |
| 2010–2020 | 3.9 (24 %) | 7.0 (43 %) | 5.4 (33 %) | 16.2 | 1.6 | 0.0 |
| 1990–2020 | 3.3 (9 %) | 15.5 (41 %) | 18.7 (50 %) | 37.5 | 1.2 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/san_luis/","bounds":[[-33.597639,-66.676998],[-33.008954,-65.918751]],"anios":[1990,2000,2010,2020],"gisd":{"1990":14.352065,"2000":20.677184,"2010":36.380564,"2020":49.250533},"corr":{"1990":20.024266,"2000":31.104805,"2010":41.339159,"2020":57.60838},"flujos":{"1990":{"bb":12.982536,"road":0.848786,"rem":{"on":0.129767,"ow":0.003607,"re":0.001803,"rx":0.385566},"add":{"cd":1.135514,"nc":0.142443,"rf":4.914986},"gisd":14.352065,"corr":20.024266},"2000":{"bb":18.469534,"road":1.418401,"rem":{"on":0.235217,"ow":0.007214,"rx":0.546817},"add":{"cd":5.647791,"ma":0.289336,"nc":1.028841,"rf":4.250902},"gisd":20.677184,"corr":31.104805},"2010":{"bb":31.362551,"road":3.171729,"rem":{"oc":0.018959,"on":1.010152,"ow":0.049559,"rx":0.767613},"add":{"cd":2.063046,"ma":0.210922,"nc":0.330836,"rf":4.200074},"gisd":36.380564,"corr":41.339159},"2020":{"bb":42.629118,"road":4.418115,"rem":{"oc":0.027994,"on":1.412161,"ow":0.071192,"re":0.001804,"rx":0.690149},"add":{"cd":2.889888,"ma":0.378689,"nc":0.588744,"of":2.525568,"rf":4.178258},"gisd":49.250533,"corr":57.60838}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":1.281826,"ext":7.933706,"sal":1.835361,"amb":19.970718,"sac":0},"2000_2010":{"inf":1.712025,"ext":1.036652,"sal":7.458214,"amb":31.02161,"sac":0},"2010_2020":{"inf":3.865105,"ext":6.991057,"sal":5.369487,"amb":41.228502,"sac":0},"1990_2020":{"inf":3.267117,"ext":15.515753,"sal":18.700564,"amb":19.970718,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

