---
title: "Bahía Blanca - Cerri"
parent: "Agglomerations"
permalink: /reglas/bahia_blanca/
---


# Bahía Blanca - Cerri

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
| GISD30 | 79.0 | 86.8 | 104.3 | 130.3 |
| corrected | 86.8 | 95.0 | 108.0 | 134.8 |
| difference | +7.7 | +8.2 | +3.7 | +4.5 |
| urban extent of the corrected layer | 105.0 | 114.0 | 134.7 | 165.1 |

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
| start (GISD30) | 78.9 | 86.7 | 104.0 | 130.1 |
| after rule 0 | 82.1 <small>(+8.9 / −5.6)</small> | 88.7 <small>(+8.9 / −6.9)</small> | 103.2 <small>(+8.8 / −9.6)</small> | 128.6 <small>(+11.9 / −13.3)</small> |
| after rule 1 | 82.1 <small>(+0.0 / −0.0)</small> | 88.6 <small>(+0.0 / −0.0)</small> | 103.2 <small>(+0.0 / −0.0)</small> | 128.6 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 88.3 <small>(+6.2 / −0.0)</small> | 95.7 <small>(+7.0 / −0.0)</small> | 109.5 <small>(+6.2 / −0.0)</small> | 138.5 <small>(+9.9 / −0.0)</small> |
| after rule 3 | 86.6 <small>(+0.0 / −2.7)</small> | 94.8 <small>(+0.0 / −2.9)</small> | 107.7 <small>(+0.0 / −4.2)</small> | 134.6 <small>(+0.0 / −5.3)</small> |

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
| 1990–2000 | 5.4 (65 %) | 1.1 (14 %) | 1.8 (21 %) | 8.2 | 0.8 | 0.0 |
| 2000–2010 | 6.8 (53 %) | 2.2 (17 %) | 3.9 (30 %) | 12.9 | 1.3 | 0.0 |
| 2010–2020 | 15.9 (59 %) | 7.7 (29 %) | 3.3 (12 %) | 26.8 | 2.7 | 0.0 |
| 1990–2020 | 17.5 (37 %) | 19.5 (41 %) | 11.0 (23 %) | 48.0 | 1.6 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/bahia_blanca/","bounds":[[-38.958159,-62.643297],[-38.333194,-61.775755]],"anios":[1990,2000,2010,2020],"gisd":{"1990":79.049636,"2000":86.839409,"2010":104.259411,"2020":130.305156},"corr":{"1990":86.760814,"2000":95.014513,"2010":107.970983,"2020":134.814067},"flujos":{"1990":{"bb":59.054469,"road":11.6048,"rem":{"oc":0.249308,"on":5.203182,"ow":0.192517,"re":0.007191,"rx":2.738171},"add":{"cd":1.01382,"fa":8.893435,"rf":6.19429},"gisd":79.049636,"corr":86.760814},"2000":{"bb":64.94963,"road":12.337919,"rem":{"oc":0.304171,"on":6.301954,"ow":0.205095,"re":0.006299,"rx":2.73434},"add":{"cd":1.03597,"fa":8.875448,"ma":0.778012,"rf":7.037533},"gisd":86.839409,"corr":95.014513},"2010":{"bb":76.294457,"road":14.960748,"rem":{"oc":0.439117,"on":8.654049,"ow":0.272528,"rx":3.638512},"add":{"cd":0.758803,"fa":8.84756,"ma":0.876187,"rf":6.233227},"gisd":104.259411,"corr":107.970983},"2020":{"bb":96.594485,"road":15.930651,"rem":{"oc":0.554338,"on":12.181998,"ow":0.312088,"re":0.001801,"rx":4.729796},"add":{"fa":8.819674,"ma":0.470668,"of":3.072502,"rf":9.926087},"gisd":130.305156,"corr":134.814067}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":5.362671,"ext":1.118189,"sal":1.760736,"amb":86.633748,"sac":0},"2000_2010":{"inf":6.810764,"ext":2.241778,"sal":3.884903,"amb":94.875344,"sac":0},"2010_2020":{"inf":15.884534,"ext":7.660803,"sal":3.258301,"amb":107.812789,"sac":0},"1990_2020":{"inf":17.519666,"ext":19.459884,"sal":11.00313,"amb":86.633748,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

