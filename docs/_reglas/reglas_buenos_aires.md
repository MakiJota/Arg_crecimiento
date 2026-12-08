---
title: "Gran Buenos Aires"
parent: "Agglomerations"
permalink: /reglas/buenos_aires/
---


# Gran Buenos Aires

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
| GISD30 | 1,414.1 | 1,571.8 | 1,854.6 | 2,176.2 |
| corrected | 1,495.1 | 1,651.9 | 1,889.2 | 2,213.6 |
| difference | +81.0 | +80.1 | +34.6 | +37.4 |
| urban extent of the corrected layer | 1,775.4 | 1,951.0 | 2,227.7 | 2,617.4 |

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
| start (GISD30) | 1,410.3 | 1,567.4 | 1,849.6 | 2,170.3 |
| after rule 0 | 1,408.7 <small>(+19.1 / −20.7)</small> | 1,560.6 <small>(+21.6 / −28.4)</small> | 1,825.0 <small>(+20.9 / −45.4)</small> | 2,175.2 <small>(+83.8 / −78.9)</small> |
| after rule 1 | 1,408.7 <small>(+0.0 / −0.0)</small> | 1,560.5 <small>(+0.0 / −0.1)</small> | 1,824.9 <small>(+0.0 / −0.1)</small> | 2,175.1 <small>(+0.0 / −0.1)</small> |
| after rule 2 | 1,499.2 <small>(+90.5 / −0.0)</small> | 1,659.6 <small>(+99.1 / −0.0)</small> | 1,907.6 <small>(+82.6 / −0.0)</small> | 2,243.7 <small>(+68.6 / −0.0)</small> |
| after rule 3 | 1,491.1 <small>(+0.0 / −8.0)</small> | 1,647.4 <small>(+0.0 / −12.2)</small> | 1,884.2 <small>(+0.0 / −23.3)</small> | 2,207.7 <small>(+0.0 / −36.1)</small> |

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
| 1990–2000 | 103.4 (62 %) | 20.1 (12 %) | 43.2 (26 %) | 166.7 | 16.7 | 10.4 |
| 2000–2010 | 128.7 (52 %) | 38.6 (16 %) | 79.3 (32 %) | 246.6 | 24.7 | 9.8 |
| 2010–2020 | 171.5 (51 %) | 76.3 (23 %) | 86.7 (26 %) | 334.5 | 33.5 | 11.0 |
| 1990–2020 | 252.3 (35 %) | 284.9 (39 %) | 185.7 (26 %) | 722.9 | 24.1 | 6.2 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/buenos_aires/","bounds":[[-35.253937,-59.42713],[-33.856362,-57.968738]],"anios":[1990,2000,2010,2020],"gisd":{"1990":1414.148198,"2000":1571.767827,"2010":1854.61397,"2020":2176.206161},"corr":{"1990":1495.124753,"2000":1651.879023,"2010":1889.240029,"2020":2213.568582},"flujos":{"1990":{"bb":1268.097521,"road":117.197841,"rem":{"oc":0.981527,"on":17.280063,"ow":2.467778,"re":0.041477,"rx":8.081992},"add":{"fa":19.089261,"rf":90.74013},"gisd":1414.148198,"corr":1495.124753},"2000":{"bb":1398.325499,"road":132.555611,"rem":{"oc":1.32768,"on":23.604088,"ow":3.592263,"re":0.063923,"rx":12.298763},"add":{"fa":21.629075,"rf":99.368838},"gisd":1571.767827,"corr":1651.879023},"2010":{"bb":1609.257798,"road":176.247363,"rem":{"oc":2.472511,"on":37.772837,"ow":5.334946,"re":0.091092,"rx":23.437422},"add":{"fa":20.923823,"rf":82.811044},"gisd":1854.61397,"corr":1889.240029},"2020":{"bb":1835.73443,"road":225.064316,"rem":{"oc":3.845312,"on":66.982365,"ow":8.304929,"re":0.087247,"rx":36.187561},"add":{"fa":20.488139,"of":63.562796,"rf":68.7189},"gisd":2176.206161,"corr":2213.568582}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":103.414026,"ext":20.076026,"sal":43.242662,"amb":1481.209506,"sac":10.352455},"2000_2010":{"inf":128.711329,"ext":38.575012,"sal":79.33287,"amb":1638.117807,"sac":9.824413},"2010_2020":{"inf":171.546469,"ext":76.318686,"sal":86.68307,"amb":1873.743361,"sac":10.993658},"1990_2020":{"inf":252.332193,"ext":284.919277,"sal":185.655122,"amb":1485.384993,"sac":6.176967}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

