---
title: "Salta"
parent: "Agglomerations"
permalink: /reglas/salta/
---


# Salta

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
| GISD30 | 49.8 | 65.8 | 110.5 | 197.3 |
| corrected | 60.6 | 77.0 | 102.5 | 155.3 |
| difference | +10.8 | +11.2 | −8.0 | −42.0 |
| urban extent of the corrected layer | 71.7 | 93.1 | 112.8 | 182.8 |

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
| start (GISD30) | 49.6 | 65.6 | 110.2 | 196.7 |
| after rule 0 | 49.7 <small>(+4.6 / −4.5)</small> | 62.6 <small>(+4.5 / −7.5)</small> | 90.0 <small>(+4.5 / −24.6)</small> | 150.6 <small>(+9.9 / −56.0)</small> |
| after rule 1 | 49.7 <small>(+0.0 / −0.0)</small> | 62.6 <small>(+0.0 / −0.0)</small> | 90.0 <small>(+0.0 / −0.0)</small> | 150.6 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 60.9 <small>(+11.2 / −0.0)</small> | 77.3 <small>(+14.7 / −0.0)</small> | 103.9 <small>(+13.9 / −0.0)</small> | 161.2 <small>(+10.6 / −0.0)</small> |
| after rule 3 | 60.4 <small>(+0.0 / −0.5)</small> | 76.7 <small>(+0.0 / −0.5)</small> | 102.2 <small>(+0.0 / −1.7)</small> | 154.7 <small>(+0.0 / −6.5)</small> |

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
| 1990–2000 | 7.0 (40 %) | 6.7 (38 %) | 4.0 (22 %) | 17.7 | 1.8 | 1.4 |
| 2000–2010 | 10.7 (40 %) | 3.7 (14 %) | 12.0 (45 %) | 26.5 | 2.6 | 1.0 |
| 2010–2020 | 15.0 (27 %) | 18.2 (33 %) | 21.7 (39 %) | 55.0 | 5.5 | 2.4 |
| 1990–2020 | 15.1 (16 %) | 45.9 (48 %) | 34.1 (36 %) | 95.1 | 3.2 | 0.9 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/salta/","bounds":[[-25.288761,-65.78945],[-24.499299,-64.994743]],"anios":[1990,2000,2010,2020],"gisd":{"1990":49.784451,"2000":65.793151,"2010":110.507308,"2020":197.342879},"corr":{"1990":60.615536,"2000":77.002012,"2010":102.545818,"2020":155.299319},"flujos":{"1990":{"bb":40.021409,"road":4.728151,"rem":{"oc":0.386119,"on":3.967964,"ow":0.151911,"re":0.003616,"rx":0.52528},"add":{"fa":4.584903,"rf":11.281073},"gisd":49.784451,"corr":60.615536},"2000":{"bb":51.856162,"road":5.873985,"rem":{"oc":0.551566,"on":6.685769,"ow":0.280426,"re":0.002717,"rx":0.542525},"add":{"fa":4.543289,"rf":14.728575},"gisd":65.793151,"corr":77.002012},"2010":{"bb":72.641559,"road":11.439806,"rem":{"oc":2.40352,"on":21.682279,"ow":0.619863,"re":0.011768,"rx":1.708512},"add":{"fa":4.498054,"rf":13.9664},"gisd":110.507308,"corr":102.545818},"2020":{"bb":113.440469,"road":21.320286,"rem":{"oc":6.098645,"on":48.577601,"ow":1.427648,"re":0.007228,"rx":6.471001},"add":{"fa":4.416602,"of":5.53057,"rf":10.591391},"gisd":197.342879,"corr":155.299319}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":7.029779,"ext":6.719253,"sal":3.984867,"amb":58.933581,"sac":1.418597},"2000_2010":{"inf":10.70485,"ext":3.72678,"sal":12.039262,"amb":75.629545,"sac":1.037935},"2010_2020":{"inf":15.025878,"ext":18.248526,"sal":21.693763,"amb":99.656634,"sac":2.443803},"1990_2020":{"inf":15.137266,"ext":45.896365,"sal":34.097447,"amb":59.493723,"sac":0.858455}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

