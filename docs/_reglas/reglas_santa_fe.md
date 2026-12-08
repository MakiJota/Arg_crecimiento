---
title: "Gran Santa Fe"
parent: "Agglomerations"
permalink: /reglas/santa_fe/
---


# Gran Santa Fe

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
| GISD30 | 78.9 | 94.4 | 132.7 | 182.1 |
| corrected | 87.5 | 102.8 | 137.3 | 180.8 |
| difference | +8.7 | +8.4 | +4.5 | −1.2 |
| urban extent of the corrected layer | 96.2 | 112.4 | 155.4 | 215.0 |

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
| start (GISD30) | 78.7 | 94.2 | 132.4 | 181.6 |
| after rule 0 | 78.8 <small>(+2.5 / −2.3)</small> | 93.0 <small>(+2.5 / −3.6)</small> | 128.7 <small>(+3.4 / −7.2)</small> | 173.8 <small>(+7.7 / −15.5)</small> |
| after rule 1 | 78.8 <small>(+0.0 / −0.0)</small> | 93.0 <small>(+0.0 / −0.0)</small> | 128.6 <small>(+0.0 / −0.0)</small> | 173.8 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 87.6 <small>(+8.8 / −0.0)</small> | 102.9 <small>(+9.9 / −0.0)</small> | 139.8 <small>(+11.2 / −0.0)</small> | 187.2 <small>(+13.4 / −0.0)</small> |
| after rule 3 | 87.3 <small>(+0.0 / −0.2)</small> | 102.5 <small>(+0.0 / −0.3)</small> | 136.9 <small>(+0.0 / −2.9)</small> | 180.3 <small>(+0.0 / −6.9)</small> |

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
| 1990–2000 | 7.2 (46 %) | 2.7 (17 %) | 5.8 (37 %) | 15.7 | 1.6 | 0.5 |
| 2000–2010 | 11.6 (32 %) | 7.9 (22 %) | 17.0 (47 %) | 36.5 | 3.6 | 2.1 |
| 2010–2020 | 18.6 (41 %) | 8.2 (18 %) | 19.0 (41 %) | 45.8 | 4.6 | 2.4 |
| 1990–2020 | 17.0 (18 %) | 40.3 (43 %) | 36.7 (39 %) | 93.9 | 3.1 | 0.9 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/santa_fe/","bounds":[[-32.129907,-61.297614],[-31.10854,-60.239856]],"anios":[1990,2000,2010,2020],"gisd":{"1990":78.852029,"2000":94.407553,"2010":132.747501,"2020":182.050655},"corr":{"1990":87.548894,"2000":102.79501,"2010":137.266746,"2020":180.822557},"flujos":{"1990":{"bb":68.283674,"road":7.977742,"rem":{"oc":0.059657,"on":1.94601,"ow":0.331376,"re":0.009034,"rx":0.244536},"add":{"fa":2.468252,"rf":8.819225},"gisd":78.852029,"corr":87.548894},"2000":{"bb":80.690331,"road":9.739125,"rem":{"oc":0.100285,"on":3.131363,"ow":0.423388,"re":0.01354,"rx":0.309521},"add":{"fa":2.45744,"rf":9.908113},"gisd":94.407553,"corr":102.79501},"2010":{"bb":106.1599,"road":16.478387,"rem":{"oc":0.166191,"on":6.349155,"ow":0.681228,"re":0.014437,"rx":2.898203},"add":{"fa":3.432021,"rf":11.196438},"gisd":132.747501,"corr":137.266746},"2020":{"bb":135.972567,"road":23.672976,"rem":{"oc":0.508663,"on":13.854739,"ow":1.134415,"re":0.01174,"rx":6.895556},"add":{"fa":3.38695,"of":4.328676,"rf":13.461389},"gisd":182.050655,"corr":180.822557}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":7.230048,"ext":2.725198,"sal":5.784744,"amb":86.743547,"sac":0.540091},"2000_2010":{"inf":11.573602,"ext":7.874244,"sal":17.038334,"amb":100.364536,"sac":2.119001},"2010_2020":{"inf":18.595164,"ext":8.243095,"sal":18.952302,"amb":134.48397,"sac":2.366746},"1990_2020":{"inf":16.957291,"ext":40.278151,"sal":36.697633,"amb":86.341457,"sac":0.942181}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

