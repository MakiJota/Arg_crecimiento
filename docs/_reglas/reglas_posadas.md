---
title: "Posadas"
parent: "Agglomerations"
permalink: /reglas/posadas/
---


# Posadas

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
| GISD30 | 27.6 | 37.1 | 57.2 | 87.5 |
| corrected | 44.6 | 57.3 | 76.3 | 95.1 |
| difference | +17.1 | +20.3 | +19.1 | +7.6 |
| urban extent of the corrected layer | 47.7 | 60.5 | 87.7 | 113.2 |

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
| start (GISD30) | 27.5 | 36.9 | 57.0 | 87.1 |
| after rule 0 | 28.9 <small>(+2.3 / −0.9)</small> | 38.1 <small>(+2.3 / −1.1)</small> | 57.2 <small>(+2.2 / −2.0)</small> | 86.2 <small>(+5.5 / −6.5)</small> |
| after rule 1 | 28.9 <small>(+0.0 / −0.0)</small> | 38.1 <small>(+0.0 / −0.0)</small> | 57.2 <small>(+0.0 / −0.0)</small> | 86.2 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 38.1 <small>(+9.2 / −0.0)</small> | 50.0 <small>(+11.9 / −0.0)</small> | 71.1 <small>(+13.9 / −0.0)</small> | 93.7 <small>(+7.5 / −0.0)</small> |
| after rule 3 | 44.5 <small>(+0.0 / −0.0)</small> | 57.1 <small>(+0.0 / −0.0)</small> | 76.0 <small>(+0.0 / −0.1)</small> | 94.7 <small>(+0.0 / −0.5)</small> |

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
| 1990–2000 | 3.9 (31 %) | 5.4 (43 %) | 3.3 (26 %) | 12.6 | 1.3 | 0.0 |
| 2000–2010 | 3.2 (17 %) | 13.6 (72 %) | 2.2 (12 %) | 18.9 | 1.9 | 0.0 |
| 2010–2020 | 6.4 (34 %) | 2.6 (14 %) | 9.7 (52 %) | 18.7 | 1.9 | 0.0 |
| 1990–2020 | 6.4 (13 %) | 31.3 (62 %) | 12.6 (25 %) | 50.3 | 1.7 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/posadas/","bounds":[[-27.76143,-56.084269],[-27.261872,-55.499701]],"anios":[1990,2000,2010,2020],"gisd":{"1990":27.588551,"2000":37.056271,"2010":57.214658,"2020":87.499641},"corr":{"1990":44.646769,"2000":57.342433,"2010":76.344347,"2020":95.144898},"flujos":{"1990":{"bb":23.835871,"road":2.867442,"rem":{"oc":0.079594,"on":0.744995,"ow":0.027171,"re":0.000905,"rx":0.032573},"add":{"cd":6.381567,"fa":2.343985,"rf":9.217903},"gisd":27.588551,"corr":44.646769},"2000":{"bb":32.568144,"road":3.424596,"rem":{"oc":0.09045,"on":0.916931,"ow":0.03804,"rx":0.018109},"add":{"cd":6.647437,"fa":2.304133,"ma":0.453305,"rf":11.944817},"gisd":37.056271,"corr":57.342433},"2010":{"bb":50.678261,"road":4.587919,"rem":{"oc":0.14744,"on":1.648015,"ow":0.068833,"re":0.002715,"rx":0.081474},"add":{"cd":4.282785,"fa":2.256136,"ma":0.609816,"rf":13.92943},"gisd":57.214658,"corr":76.344347},"2020":{"bb":72.314664,"road":8.565921,"rem":{"oc":0.502779,"on":5.513332,"ow":0.245384,"re":0.006336,"rx":0.351225},"add":{"fa":2.165578,"ma":1.127678,"of":3.401512,"rf":7.569545},"gisd":87.499641,"corr":95.144898}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":3.937375,"ext":5.427335,"sal":3.281859,"amb":44.473875,"sac":0},"2000_2010":{"inf":3.160992,"ext":13.578017,"sal":2.18945,"amb":57.120444,"sac":0},"2010_2020":{"inf":6.374062,"ext":2.646101,"sal":9.707726,"amb":76.048904,"sac":0},"1990_2020":{"inf":6.394269,"ext":31.308837,"sal":12.599812,"amb":44.473875,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

