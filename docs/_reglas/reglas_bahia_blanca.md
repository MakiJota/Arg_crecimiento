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
| corrected | 77.4 | 87.0 | 100.5 | 126.7 |
| difference | −1.6 | +0.1 | −3.8 | −3.7 |
| urban extent of the corrected layer | 94.0 | 104.6 | 124.5 | 154.3 |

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
| after rule 0 | 73.3 <small>(+0.1 / −5.6)</small> | 81.0 <small>(+1.2 / −6.9)</small> | 95.4 <small>(+1.0 / −9.6)</small> | 119.8 <small>(+3.1 / −13.3)</small> |
| after rule 1 | 73.3 <small>(+0.0 / −0.0)</small> | 80.9 <small>(+0.0 / −0.0)</small> | 95.4 <small>(+0.0 / −0.0)</small> | 119.8 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 78.8 <small>(+5.4 / −0.0)</small> | 87.9 <small>(+6.9 / −0.0)</small> | 101.5 <small>(+6.1 / −0.0)</small> | 129.3 <small>(+9.5 / −0.0)</small> |
| after rule 3 | 77.3 <small>(+0.0 / −2.7)</small> | 86.8 <small>(+0.0 / −2.9)</small> | 100.3 <small>(+0.0 / −4.2)</small> | 126.4 <small>(+0.0 / −5.6)</small> |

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
| 1990–2000 | 5.9 (62 %) | 1.9 (19 %) | 1.8 (19 %) | 9.5 | 1.0 | 0.0 |
| 2000–2010 | 7.3 (54 %) | 2.3 (17 %) | 3.9 (29 %) | 13.5 | 1.3 | 0.0 |
| 2010–2020 | 15.2 (58 %) | 7.6 (29 %) | 3.3 (13 %) | 26.1 | 2.6 | 0.0 |
| 1990–2020 | 17.9 (36 %) | 20.3 (41 %) | 11.0 (22 %) | 49.2 | 1.6 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/bahia_blanca/","bounds":[[-38.958159,-62.643297],[-38.333194,-61.775755]],"anios":[1990,2000,2010,2020],"gisd":{"1990":79.049636,"2000":86.839409,"2010":104.259411,"2020":130.305156},"corr":{"1990":77.407034,"2000":86.962242,"2010":100.471292,"2020":126.65028},"flujos":{"1990":{"bb":59.183168,"road":11.6048,"rem":{"oc":0.249308,"on":5.203182,"ow":0.082717,"re":0.007191,"rx":2.719272},"add":{"cd":1.094673,"nc":0.075582,"rf":5.448812},"gisd":79.049636,"corr":77.407034},"2000":{"bb":65.044193,"road":12.337919,"rem":{"oc":0.304171,"on":6.315442,"ow":0.085396,"re":0.006299,"rx":2.745987},"add":{"cd":1.22267,"ma":0.263515,"nc":1.149342,"rf":6.944603},"gisd":86.839409,"corr":86.962242},"2010":{"bb":76.433094,"road":14.960748,"rem":{"oc":0.439117,"on":8.653161,"ow":0.14293,"rx":3.63036},"add":{"cd":1.094555,"ma":0.8681,"nc":0.971671,"rf":6.143123},"gisd":104.259411,"corr":100.471292},"2020":{"bb":96.681636,"road":15.930651,"rem":{"oc":0.551638,"on":12.167648,"ow":0.178893,"re":0.001801,"rx":4.792888},"add":{"cd":0.430156,"ma":0.983539,"nc":0.0009,"of":3.073401,"rf":9.549997},"gisd":130.305156,"corr":126.65028}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":5.916697,"ext":1.859259,"sal":1.765267,"amb":77.293716,"sac":0},"2000_2010":{"inf":7.304164,"ext":2.284841,"sal":3.900206,"amb":86.83494,"sac":0},"2010_2020":{"inf":15.186027,"ext":7.626118,"sal":3.328368,"amb":100.324151,"sac":0},"1990_2020":{"inf":17.900148,"ext":20.255148,"sal":11.015652,"amb":77.293716,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

