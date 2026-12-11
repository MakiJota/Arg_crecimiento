---
title: "Gran La Plata"
parent: "Agglomerations"
permalink: /reglas/la_plata/
---


# Gran La Plata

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
| GISD30 | 136.9 | 157.4 | 209.7 | 277.6 |
| corrected | 149.3 | 173.7 | 222.3 | 291.1 |
| difference | +12.4 | +16.3 | +12.6 | +13.5 |
| urban extent of the corrected layer | 173.2 | 194.7 | 269.2 | 365.0 |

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
| start (GISD30) | 136.5 | 157.0 | 209.1 | 276.8 |
| after rule 0 | 133.5 <small>(+0.1 / −3.1)</small> | 152.8 <small>(+0.1 / −4.2)</small> | 202.4 <small>(+0.1 / −6.9)</small> | 270.7 <small>(+5.3 / −11.4)</small> |
| after rule 1 | 133.5 <small>(+0.0 / −0.0)</small> | 152.8 <small>(+0.0 / −0.0)</small> | 202.4 <small>(+0.0 / −0.0)</small> | 270.7 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 146.5 <small>(+13.1 / −0.0)</small> | 169.2 <small>(+16.4 / −0.0)</small> | 222.8 <small>(+20.4 / −0.0)</small> | 294.7 <small>(+23.9 / −0.0)</small> |
| after rule 3 | 148.9 <small>(+0.0 / −1.6)</small> | 173.2 <small>(+0.0 / −3.4)</small> | 221.7 <small>(+0.0 / −6.6)</small> | 290.3 <small>(+0.0 / −10.8)</small> |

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
| 1990–2000 | 11.0 (45 %) | 3.4 (14 %) | 10.0 (41 %) | 24.4 | 2.4 | 0.0 |
| 2000–2010 | 17.3 (36 %) | 8.5 (18 %) | 22.7 (47 %) | 48.5 | 4.8 | 0.0 |
| 2010–2020 | 27.7 (40 %) | 18.7 (27 %) | 22.2 (32 %) | 68.6 | 6.9 | 0.0 |
| 1990–2020 | 31.7 (22 %) | 54.9 (39 %) | 54.8 (39 %) | 141.4 | 4.7 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/la_plata/","bounds":[[-35.316497,-58.254536],[-34.754832,-57.571202]],"anios":[1990,2000,2010,2020],"gisd":{"1990":136.917726,"2000":157.412255,"2010":209.689225,"2020":277.56039},"corr":{"1990":149.339449,"2000":173.747483,"2010":222.335968,"2020":291.060001},"flujos":{"1990":{"bb":117.367587,"road":14.846667,"rem":{"oc":0.144551,"on":2.872497,"ow":0.086139,"re":0.011772,"rx":1.588513},"add":{"cd":3.930812,"nc":0.074251,"rf":13.120132},"gisd":136.917726,"corr":149.339449},"2000":{"bb":133.786759,"road":16.928177,"rem":{"oc":0.375772,"on":3.719339,"ow":0.088858,"re":0.00906,"rx":2.504289},"add":{"cd":5.581819,"ma":0.9385,"nc":0.072457,"rf":16.43977},"gisd":157.412255,"corr":173.747483},"2010":{"bb":175.357465,"road":22.405937,"rem":{"oc":0.851042,"on":5.799267,"ow":0.139609,"re":0.012672,"rx":5.123233},"add":{"cd":2.280299,"ma":1.68825,"nc":0.126779,"rf":20.477238},"gisd":209.689225,"corr":222.335968},"2020":{"bb":229.610337,"road":27.869374,"rem":{"oc":1.792907,"on":9.205543,"ow":0.227565,"re":0.008143,"rx":8.846521},"add":{"cd":2.43133,"ma":1.811105,"nc":0.032601,"of":5.291646,"rf":24.013607},"gisd":277.56039,"corr":291.060001}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":10.95303,"ext":3.432977,"sal":9.965481,"amb":148.992602,"sac":0},"2000_2010":{"inf":17.29382,"ext":8.513669,"sal":22.668491,"amb":173.34409,"sac":0},"2010_2020":{"inf":27.659322,"ext":18.678728,"sal":22.227075,"amb":221.82007,"sac":0},"1990_2020":{"inf":31.734072,"ext":54.854635,"sal":54.803886,"amb":148.992602,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

