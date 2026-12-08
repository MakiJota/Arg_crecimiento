---
title: "Gran Tucumán - Tafí Viejo"
parent: "Agglomerations"
permalink: /reglas/tucuman/
---


# Gran Tucumán - Tafí Viejo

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
| GISD30 | 102.5 | 123.6 | 167.4 | 230.1 |
| corrected | 118.9 | 140.6 | 179.9 | 241.6 |
| difference | +16.3 | +16.9 | +12.5 | +11.5 |
| urban extent of the corrected layer | 136.8 | 160.2 | 205.9 | 270.7 |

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
| start (GISD30) | 102.2 | 123.2 | 166.9 | 229.3 |
| after rule 0 | 102.2 <small>(+2.0 / −2.0)</small> | 122.4 <small>(+2.0 / −2.8)</small> | 163.6 <small>(+1.9 / −5.3)</small> | 229.9 <small>(+9.9 / −9.3)</small> |
| after rule 1 | 102.2 <small>(+0.0 / −0.0)</small> | 122.4 <small>(+0.0 / −0.0)</small> | 163.6 <small>(+0.0 / −0.0)</small> | 229.9 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 118.9 <small>(+16.7 / −0.0)</small> | 140.5 <small>(+18.1 / −0.0)</small> | 181.1 <small>(+17.6 / −0.0)</small> | 244.1 <small>(+14.2 / −0.0)</small> |
| after rule 3 | 118.5 <small>(+0.0 / −0.4)</small> | 140.1 <small>(+0.0 / −0.4)</small> | 179.3 <small>(+0.0 / −1.8)</small> | 240.7 <small>(+0.0 / −3.4)</small> |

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
| 1990–2000 | 11.4 (50 %) | 5.6 (24 %) | 6.0 (26 %) | 23.0 | 2.3 | 1.4 |
| 2000–2010 | 15.8 (39 %) | 8.0 (20 %) | 16.6 (41 %) | 40.5 | 4.0 | 1.3 |
| 2010–2020 | 27.4 (43 %) | 16.3 (26 %) | 20.1 (31 %) | 63.8 | 6.4 | 2.4 |
| 1990–2020 | 28.9 (24 %) | 52.4 (43 %) | 41.5 (34 %) | 122.8 | 4.1 | 0.6 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/tucuman/","bounds":[[-27.409687,-65.823477],[-26.477155,-64.777078]],"anios":[1990,2000,2010,2020],"gisd":{"1990":102.535606,"2000":123.626899,"2010":167.432588,"2020":230.120258},"corr":{"1990":118.853456,"2000":140.558584,"2010":179.933825,"2020":241.575152},"flujos":{"1990":{"bb":88.921415,"road":11.14185,"rem":{"oc":0.067761,"on":1.846733,"ow":0.122945,"re":0.009952,"rx":0.42495},"add":{"fa":1.994754,"rf":16.795436},"gisd":102.535606,"corr":118.853456},"2000":{"bb":108.752003,"road":11.61257,"rem":{"oc":0.1058,"on":2.549059,"ow":0.158181,"re":0.009943,"rx":0.439342},"add":{"fa":1.986609,"rf":18.207403},"gisd":123.626899,"corr":140.558584},"2010":{"bb":143.913179,"road":16.457303,"rem":{"oc":0.290289,"on":4.69035,"ow":0.289225,"re":0.007219,"rx":1.785024},"add":{"fa":1.945921,"rf":17.617421},"gisd":167.432588,"corr":179.933825},"2020":{"bb":193.484376,"road":23.852658,"rem":{"oc":0.586971,"on":8.307096,"ow":0.423045,"re":0.014448,"rx":3.451664},"add":{"fa":1.792968,"of":8.171261,"rf":14.273889},"gisd":230.120258,"corr":241.575152}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":11.39188,"ext":5.602581,"sal":6.008647,"amb":116.996868,"sac":1.384264},"2000_2010":{"inf":15.831601,"ext":7.995643,"sal":16.645553,"amb":138.746234,"sac":1.253742},"2010_2020":{"inf":27.422929,"ext":16.307744,"sal":20.082815,"amb":176.802142,"sac":2.41689},"1990_2020":{"inf":28.901608,"ext":52.433225,"sal":41.511087,"amb":117.76971,"sac":0.611422}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

