---
title: "Mar del Plata - Batán"
parent: "Agglomerations"
permalink: /reglas/mar_del_plata/
---


# Mar del Plata - Batán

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
| GISD30 | 114.5 | 131.1 | 152.4 | 178.1 |
| corrected | 120.3 | 135.1 | 154.6 | 181.0 |
| difference | +5.8 | +4.0 | +2.3 | +2.9 |
| urban extent of the corrected layer | 130.3 | 148.1 | 170.9 | 200.5 |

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
| start (GISD30) | 114.2 | 130.9 | 152.1 | 177.8 |
| after rule 0 | 108.5 <small>(+0.0 / −5.7)</small> | 123.6 <small>(+0.0 / −7.2)</small> | 143.3 <small>(+0.0 / −8.8)</small> | 169.7 <small>(+3.3 / −11.3)</small> |
| after rule 1 | 108.5 <small>(+0.0 / −0.0)</small> | 123.6 <small>(+0.0 / −0.0)</small> | 143.2 <small>(+0.0 / −0.0)</small> | 169.7 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 119.6 <small>(+11.1 / −0.0)</small> | 132.3 <small>(+8.6 / −0.0)</small> | 153.5 <small>(+10.3 / −0.0)</small> | 180.7 <small>(+11.0 / −0.0)</small> |
| after rule 3 | 120.0 <small>(+0.0 / −1.3)</small> | 134.9 <small>(+0.0 / −2.1)</small> | 154.3 <small>(+0.0 / −3.0)</small> | 180.7 <small>(+0.0 / −3.6)</small> |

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
| 1990–2000 | 6.5 (44 %) | 3.0 (20 %) | 5.4 (36 %) | 14.9 | 1.5 | 0.0 |
| 2000–2010 | 9.2 (47 %) | 2.8 (14 %) | 7.5 (39 %) | 19.5 | 1.9 | 0.0 |
| 2010–2020 | 11.6 (44 %) | 4.5 (17 %) | 10.2 (39 %) | 26.4 | 2.6 | 0.0 |
| 1990–2020 | 15.6 (26 %) | 23.2 (38 %) | 21.9 (36 %) | 60.7 | 2.0 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/mar_del_plata/","bounds":[[-38.341108,-58.08815],[-37.470611,-57.163101]],"anios":[1990,2000,2010,2020],"gisd":{"1990":114.45306,"2000":131.132535,"2010":152.381328,"2020":178.135971},"corr":{"1990":120.263723,"2000":135.149024,"2010":154.648361,"2020":181.048965},"flujos":{"1990":{"bb":96.253893,"road":11.146291,"rem":{"oc":0.545956,"on":5.029571,"ow":0.135915,"re":0.006288,"rx":1.335146},"add":{"cd":1.694346,"nc":0.014408,"rf":11.154784},"gisd":114.45306,"corr":120.263723},"2000":{"bb":108.693623,"road":13.62834,"rem":{"oc":0.60708,"on":6.26161,"ow":0.216972,"re":0.003602,"rx":1.721307},"add":{"cd":2.063084,"ma":2.12685,"nc":0.002701,"rf":8.634426},"gisd":131.132535,"corr":135.149024},"2010":{"bb":126.212445,"road":15.149803,"rem":{"oc":0.840073,"on":7.644024,"ow":0.22778,"re":0.00899,"rx":2.298213},"add":{"cd":1.821717,"ma":1.148336,"nc":0.006303,"rf":10.309758},"gisd":152.381328,"corr":154.648361},"2020":{"bb":146.946196,"road":17.28626,"rem":{"oc":1.151915,"on":9.721863,"ow":0.245783,"re":0.003602,"rx":2.780351},"add":{"cd":1.337383,"ma":1.1905,"of":3.265959,"rf":11.022666},"gisd":178.135971,"corr":181.048965}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":6.539189,"ext":2.952353,"sal":5.369458,"amb":120.067663,"sac":0},"2000_2010":{"inf":9.182191,"ext":2.765873,"sal":7.51948,"amb":134.928662,"sac":0},"2010_2020":{"inf":11.625697,"ext":4.532738,"sal":10.199028,"amb":154.396206,"sac":0},"1990_2020":{"inf":15.638748,"ext":23.191762,"sal":21.855497,"amb":120.067663,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

